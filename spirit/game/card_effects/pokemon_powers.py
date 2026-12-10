"""Reusable Pokemon Power building blocks (Base Set era text).

Each factory returns an `effect(ctx)` and, where the Power must not be offered
as a no-op, a matching `condition(board, player_id, pokemon)`.
All Powers go through `power_usable`: a Pokemon that is Asleep, Confused or
Paralyzed can't use its Power.
"""

import random

from spirit.game.attributes import (
    AttrID, CLIENT_SPECIAL_CONDITION_NAMES, PokemonTypes, SpecialConditions,
)
from spirit.game.card_effects.passives_common import FlipPreventDamagePassive
from spirit.game.card_effects.pokemon import energy_provides_type
from spirit.game.card_effects.trainers import is_basic_energy_card
from spirit.game.data_utils import def_for
from spirit.game.session.effects import full_stack
from spirit.game.session.passives import Passive, effective_max_hp, energy_provided_options

_IMPAIRING = [CLIENT_SPECIAL_CONDITION_NAMES[c] for c in
              (SpecialConditions.ASLEEP, SpecialConditions.CONFUSED, SpecialConditions.PARALYZED)]


def is_impaired(pokemon) -> bool:
    current = pokemon.get_attribute(AttrID.SPECIAL_CONDITIONS) or []
    return any(name in current for name in _IMPAIRING)


def power_usable(extra=None):
    """Ability.condition: the Pokemon isn't impaired and `extra(board, pid, pokemon)` holds."""
    def check(board, player_id, pokemon):
        return not is_impaired(pokemon) and (extra is None or extra(board, player_id, pokemon))
    return check


def _has_type(pokemon, pokemon_type) -> bool:
    return pokemon_type.value in (pokemon.get_attribute(AttrID.POKEMON_TYPES) or [])


# --- Move 1 damage counter between your Pokemon (Damage Swap) -----------------

def _swap_pairs(board, player_id):
    mine = board.pokemon_in_play(player_id)
    damaged = [p for p in mine if p.get_attribute(AttrID.HP, 0) < effective_max_hp(board, p)]
    return [(s, d) for s in damaged for d in mine
            if d is not s and d.get_attribute(AttrID.HP, 0) > 10]


def damage_swap_condition(board, player_id, pokemon):
    return bool(_swap_pairs(board, player_id))


async def damage_swap(ctx):
    """Move 1 damage counter between your Pokemon, without Knocking Out the receiver."""
    pairs = _swap_pairs(ctx.board, ctx.player_id)
    sources = list({id(s): s for s, _ in pairs}.values())
    source = await ctx.choose_pokemon(sources, "Choose a Pokémon to move a damage counter from")
    if source is None:
        return
    dest = await ctx.choose_pokemon([d for s, d in pairs if s is source],
                                    "Choose a Pokémon to move the damage counter to")
    if dest is not None:
        await ctx.move_damage_counters(source, dest, max_count=1)


# --- Attach an Energy from hand without using the turn's attachment (Rain Dance) --

def attach_from_hand_power(energy_type: PokemonTypes, pokemon_type: PokemonTypes):
    """Returns (effect, condition)."""
    def usable_cards(hand):
        return [c for c in hand
                if is_basic_energy_card(c) and energy_provides_type(c, energy_type.value)]

    def condition(board, player_id, pokemon):
        hand = board.find_player_area(player_id, "hand")
        return bool(usable_cards(hand.children if hand else [])) and any(
            _has_type(p, pokemon_type) for p in board.pokemon_in_play(player_id))

    async def effect(ctx):
        picks = await ctx.choose_cards(usable_cards(ctx.hand()), 1, minimum=1,
                                       prompt="Choose an Energy card to attach")
        targets = [p for p in ctx.my_pokemon_in_play() if _has_type(p, pokemon_type)]
        target = await ctx.choose_pokemon(targets, "Choose a Pokémon to attach it to")
        if picks and target is not None:
            await ctx.attach_energy(picks[0], target)
    return effect, condition


# --- Move one Energy of a type between your Pokemon (Energy Trans) -----------------

def move_energy_power(energy_type: PokemonTypes):
    """Returns (effect, condition)."""
    def pred(card):
        return is_basic_energy_card(card) and energy_provides_type(card, energy_type.value)

    def condition(board, player_id, pokemon):
        mine = board.pokemon_in_play(player_id)
        return len(mine) > 1 and any(pred(c) for p in mine for c in p.children)

    async def effect(ctx):
        mine = ctx.my_pokemon_in_play()
        await ctx.move_energy_freely(mine, mine, predicate=pred, max_count=1)
    return effect, condition


# --- Reflect damage to the attacker (Strikes Back) ---------------------------------

def reflect_damage(amount: int):
    """ON_DAMAGED_BY_ATTACK effect: the attacker takes `amount` (no Weakness/Resistance)."""
    async def effect(ctx):
        if is_impaired(ctx.source) or ctx.damaged_by is None:
            return
        await ctx.deal_damage(amount, target=ctx.damaged_by, apply_modifiers=False)
    return effect


# --- Turn attached Energy into one type for the turn (Energy Burn) -----------------

class EnergyAsTypePassive(Passive):
    """Every Energy attached to `pokemon` provides only `energy_type` (per unit provided)."""

    def __init__(self, pokemon, energy_type: PokemonTypes):
        self.pokemon_id, self.energy_type = pokemon.entity_id, energy_type

    def modify_energy_provided(self, options, energy, holder, board):
        if holder is None or holder.entity_id != self.pokemon_id:
            return options
        return [[self.energy_type.value] * len(option) for option in options]


def energy_as_type_power(energy_type: PokemonTypes):
    """Returns (effect, condition); the condition hides the Power once nothing would change."""
    def condition(board, player_id, pokemon):
        return any(t != energy_type.value for energy in pokemon.children
                   if energy.get_attribute(AttrID.ENERGY_INFO)
                   for option in energy_provided_options(board, energy) for t in option)

    async def effect(ctx):
        ctx.add_temporary_passive(ctx.source, EnergyAsTypePassive(ctx.source, energy_type),
                                  expires_after_turn=ctx.session.turn_state.turn_number)
    return effect, condition


# --- Continuous Powers --------------------------------------------------------

class ConditionImmunePassive(Passive):
    """Can't become Asleep, Confused, Paralyzed or Poisoned (off while already impaired)."""

    def blocks_special_conditions(self, target, condition, carrier):
        return target is carrier and not is_impaired(carrier)


class BigHitWallPassive(Passive):
    """Prevents any attack hit of `threshold` or more, after Weakness/Resistance."""

    def __init__(self, threshold: int):
        self.threshold = threshold

    def modify_damage_taken(self, calc, carrier):
        if calc.is_attack and calc.target is carrier and not is_impaired(carrier) \
                and calc.amount >= self.threshold:
            calc.amount = 0


class BenchRetreatAidPassive(Passive):
    """While the carrier is Benched, its owner's Active retreats for `amount` less."""

    def __init__(self, amount: int = 1):
        self.amount = amount

    def modify_retreat_cost(self, cost, pokemon, carrier, board):
        active = board.active_pokemon(carrier.owning_player_id)
        if pokemon is active and carrier is not active:
            return cost - self.amount
        return cost


# --- Once-per-turn Powers -------------------------------------------------------

def _damaged(board, player_id):
    return [p for p in board.pokemon_in_play(player_id)
            if p.get_attribute(AttrID.HP, 0) < effective_max_hp(board, p)]


def flip_heal_condition(board, player_id, pokemon):
    return bool(_damaged(board, player_id))


async def flip_heal(ctx):
    """Flip a coin; heads removes 1 damage counter from 1 of your Pokemon."""
    results = await ctx.flip_coins(1, "Heal")
    if results and results[0]:
        target = await ctx.choose_pokemon(_damaged(ctx.board, ctx.player_id),
                                          "Choose a Pokémon to heal")
        if target is not None:
            await ctx.heal(10, target)


async def peek(ctx):
    """Look at a deck's top card, a random card in the opponent's hand, or a Prize."""
    def prizes(pid):
        area = ctx.board.find_player_area(pid, "prizePile")
        return list(area.children) if area else []

    options = [
        ("Top card of your deck", ctx.deck_top(1)),
        ("Top card of opponent's deck", ctx.deck_top(1, ctx.opponent_id)),
        ("Card in opponent's hand", ctx.hand(ctx.opponent_id)),
        ("One of your Prizes", prizes(ctx.player_id)),
        ("One of opponent's Prizes", prizes(ctx.opponent_id)),
    ]
    options = [(label, cards) for label, cards in options if cards]
    if not options:
        return
    idx = await ctx.choose("Look at:", [label for label, _ in options])
    if idx is not None:
        await ctx.reveal_cards([random.choice(options[idx][1])], to_player=ctx.player_id)


class _OwnTypePassive(Passive):
    def __init__(self, entity_id, types):
        self.entity_id, self.types = entity_id, types

    def modify_pokemon_types(self, types, pokemon, carrier):
        return list(self.types) if pokemon.entity_id == self.entity_id else types


def _shift_candidates(board, player_ids, pokemon):
    colorless = PokemonTypes.COLORLESS.value
    return [p for pid in player_ids for p in board.pokemon_in_play(pid)
            if p is not pokemon
            and any(t != colorless for t in p.get_attribute(AttrID.POKEMON_TYPES) or [])]


def shift_condition(board, player_id, pokemon):
    return bool(_shift_candidates(board, board.player_ids, pokemon))


async def shift_type(ctx):
    """Change this Pokemon's type to that of another Pokemon in play (not Colorless)."""
    target = await ctx.choose_pokemon(
        _shift_candidates(ctx.board, ctx.board.player_ids, ctx.source),
        "Choose a Pokémon whose type to copy")
    if target is not None:
        types = [t for t in target.get_attribute(AttrID.POKEMON_TYPES)
                 if t != PokemonTypes.COLORLESS.value]
        ctx.add_temporary_passive(ctx.source, _OwnTypePassive(ctx.source.entity_id, types))


# --- Fossil era Powers --------------------------------------------------------

class NoEvolutionPassive(Passive):
    """Nobody can play Evolution cards (Prehistoric Power)."""

    def blocks_evolution(self, player_id, target, carrier):
        return not is_impaired(carrier)


class PowerLockPassive(Passive):
    """Turns off every other Pokemon Power (Toxic Gas); same-named holders keep theirs."""

    def __init__(self, own_name: str):
        self.own_name = own_name

    def blocks_abilities(self, pokemon, carrier):
        return not is_impaired(carrier) \
            and pokemon.get_attribute(AttrID.EVOLUTION_LOGIC_NAME) != self.own_name \
            and not getattr(def_for(pokemon.archetype_id), "plays_as_pokemon", False)


class FlipTransparencyPassive(FlipPreventDamagePassive):
    """Opposing attack damage: flip, heads prevents it (off while impaired)."""

    async def damage_interceptor(self, ctx, calc, target, carrier):
        if is_impaired(carrier):
            return None
        return await super().damage_interceptor(ctx, calc, target, carrier)


class HalveDamagePassive(Passive):
    """Attack damage to the carrier is halved, rounded down to 10 (Kabuto Armor)."""

    def modify_damage_taken(self, calc, carrier):
        if calc.is_attack and calc.target is carrier and not is_impaired(carrier):
            calc.amount = calc.amount // 20 * 10


async def switch_from_bench(ctx):
    """Switch this Benched Pokemon with your Active Pokemon (Step In)."""
    await ctx.switch_active(ctx.player_id, ctx.source)


def on_bench_condition(board, player_id, pokemon):
    return pokemon is not board.active_pokemon(player_id)


def opponent_swap_condition(board, player_id, pokemon):
    foe = next((p for p in board.player_ids if p != player_id), None)
    mons = board.pokemon_in_play(foe) if foe else []
    return len(mons) > 1 and any(p.get_attribute(AttrID.HP, 0) < effective_max_hp(board, p)
                                 for p in mons)


async def curse(ctx):
    """Move 1 damage counter between the opponent's Pokemon (may Knock Out)."""
    foes = ctx.opponent_pokemon_in_play()
    source = await ctx.choose_pokemon(
        [p for p in foes if p.get_attribute(AttrID.HP, 0) < ctx.max_hp(p)],
        "Choose a Pokémon to move a damage counter from")
    if source is None:
        return
    dest = await ctx.choose_pokemon([p for p in foes if p is not source],
                                    "Choose a Pokémon to move the damage counter to")
    if dest is not None:
        await ctx.move_damage_counters(source, dest, max_count=1)


def pull_damage_condition(board, player_id, pokemon):
    return pokemon.get_attribute(AttrID.HP, 0) > 10 and any(
        p is not pokemon and p.get_attribute(AttrID.HP, 0) < effective_max_hp(board, p)
        for p in board.pokemon_in_play(player_id))


async def pull_damage(ctx):
    """Move 1 damage counter from one of your Pokemon to this one, without
    Knocking it Out (Strange Behavior)."""
    damaged = [p for p in ctx.my_pokemon_in_play()
               if p is not ctx.source and p.get_attribute(AttrID.HP, 0) < ctx.max_hp(p)]
    source = await ctx.choose_pokemon(damaged, "Choose a Pokémon to move a damage counter from")
    if source is not None:
        await ctx.move_damage_counters(source, ctx.source, max_count=1)


async def look_at_opponent_hand(ctx):
    """Clairvoyance, approximated: look at the opponent's hand on demand."""
    await ctx.reveal_hand(ctx.opponent_id, ctx.player_id)


def return_self_condition(board, player_id, pokemon):
    turn_state = getattr(board, "turn_state", None)
    if turn_state is None \
            or turn_state.entered_play_turn.get(pokemon.entity_id, 0) >= turn_state.turn_number:
        return False
    # Leaving the Active spot needs a Benched Pokemon to take its place.
    return len(board.pokemon_in_play(player_id)) > 1


async def return_self_to_hand(ctx):
    """Return this Pokemon to your hand, discarding everything attached (Cowardice)."""
    me = ctx.source
    was_active = me is ctx.my_active()
    await ctx.discard_cards([c for c in full_stack(me) if c is not me])
    await ctx.put_in_hand([me], reveal=False)
    if was_active:
        async def _promote():
            await ctx.session._promote_new_active(ctx.player_id)
        ctx.deferred_actions.append(_promote)
