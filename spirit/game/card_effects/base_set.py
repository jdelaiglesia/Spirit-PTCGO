"""Trainer behaviors for the Base Set (BS). All Base Trainers are plain Items."""

from spirit.game.attributes import AttrID, PokemonStage
from spirit.game.models.board import PokemonEntity
from spirit.game.session.effects import full_stack, is_basic_pokemon, is_trainer_card
from spirit.game.card_effects.trainers import (
    bosss_orders, is_basic_energy_card, opponent_has_bench,
    opponent_play_targets, professors_research, switch, player_has_bench, play_targets,
)
from spirit.game.card_effects.support_common import (
    cure_conditions_effect, heal_item, requires_damaged_pokemon, requires_discard,
    requires_hand,
)

# Re-exported so card scripts import everything from one place.
__all__ = [
    "bosss_orders", "opponent_has_bench", "opponent_play_targets", "professors_research",
    "switch", "player_has_bench", "play_targets", "cure_conditions_effect", "heal_item",
    "requires_damaged_pokemon", "requires_discard", "requires_hand", "is_basic_energy_card",
]


async def bill(ctx):
    await ctx.draw_cards(2)


async def impostor_professor_oak(ctx):
    """Opponent shuffles their hand into their deck, then draws 7 cards."""
    await ctx.shuffle_into_deck(ctx.hand(ctx.opponent_id), ctx.opponent_id)
    await ctx.draw_cards(7, ctx.opponent_id)


async def lass(ctx):
    """Both players reveal their hands and shuffle all Trainer cards into their decks."""
    for pid in (ctx.player_id, ctx.opponent_id):
        await ctx.reveal_hand(pid, ctx.player_id)
    for pid in (ctx.player_id, ctx.opponent_id):
        trainers = [c for c in ctx.hand(pid) if is_trainer_card(c) and c is not ctx.source]
        if trainers:
            await ctx.shuffle_into_deck(trainers, pid)


async def computer_search(ctx):
    """Discard 2 other cards from your hand; search your deck for any card."""
    if len(await ctx.discard_from_hand(
            2, minimum=2, prompt="Discard 2 cards", exclude=[ctx.source])) < 2:
        return
    picks = await ctx.search_deck(None, count=1, minimum=0, prompt="Choose a card")
    await ctx.put_in_hand(picks, reveal=True)
    await ctx.shuffle_deck()


async def item_finder(ctx):
    """Discard 2 other cards from your hand; take a Trainer card from your discard pile."""
    if len(await ctx.discard_from_hand(
            2, minimum=2, prompt="Discard 2 cards", exclude=[ctx.source])) < 2:
        return
    picks = await ctx.choose_cards(
        [c for c in ctx.discard_pile() if is_trainer_card(c)], 1, minimum=1,
        prompt="Choose a Trainer card to put into your hand",
    )
    await ctx.put_in_hand(picks, reveal=True)


async def maintenance(ctx):
    """Shuffle 2 other cards from your hand into your deck, then draw a card."""
    picks = await ctx.choose_cards(
        [c for c in ctx.hand() if c is not ctx.source], 2, minimum=2,
        prompt="Choose 2 cards to shuffle into your deck",
    )
    if len(picks) < 2:
        return
    await ctx.shuffle_into_deck(picks)
    await ctx.draw_cards(1)


async def pokedex(ctx):
    """Look at the top 5 cards of your deck and rearrange them."""
    await ctx.reorder_deck_top(5)


async def pokemon_trader(ctx):
    """Trade a Pokémon in your hand for a Pokémon from your deck."""
    from spirit.game.session.effects import is_pokemon_card
    mine = await ctx.choose_cards(
        [c for c in ctx.hand() if is_pokemon_card(c)], 1, minimum=1,
        prompt="Choose a Pokémon to put into your deck",
    )
    if not mine:
        return
    theirs = await ctx.search_deck(is_pokemon_card, count=1, minimum=1,
                                   prompt="Choose a Pokémon to put into your hand")
    await ctx.put_in_hand(theirs, reveal=True)
    await ctx.shuffle_into_deck(mine)


async def super_energy_removal(ctx):
    """Discard 1 Energy from your Pokémon, then up to 2 Energy from an opponent's Pokémon."""
    own = [p for p in ctx.my_pokemon_in_play() if ctx.attached_energies(p)]
    mine = await ctx.choose_pokemon(own, "Choose your Pokémon to discard an Energy from")
    if mine is None or not await ctx.discard_energy_from(mine, 1):
        return
    foes = [p for p in ctx.opponent_pokemon_in_play() if ctx.attached_energies(p)]
    target = await ctx.choose_pokemon(foes, "Choose the opponent's Pokémon")
    if target is not None:
        await ctx.discard_energy_from(target, 2, minimum=0)


async def energy_removal(ctx):
    foes = [p for p in ctx.opponent_pokemon_in_play() if ctx.attached_energies(p)]
    target = await ctx.choose_pokemon(foes, "Choose the opponent's Pokémon")
    if target is not None:
        await ctx.discard_energy_from(target, 1)


async def energy_retrieval(ctx):
    """Discard 1 other card from your hand; take up to 2 basic Energy from your discard pile."""
    if not await ctx.discard_from_hand(
            1, minimum=1, prompt="Discard a card", exclude=[ctx.source]):
        return
    picks = await ctx.choose_cards(
        [c for c in ctx.discard_pile() if is_basic_energy_card(c)], 2, minimum=1,
        prompt="Choose up to 2 basic Energy cards",
    )
    await ctx.put_in_hand(picks, reveal=True)


async def pokemon_center(ctx):
    """Remove all damage from your Pokémon, and discard all Energy attached to them."""
    for pokemon in ctx.my_pokemon_in_play():
        if await ctx.heal(9999, pokemon):
            await ctx.discard_cards(list(ctx.attached_energies(pokemon)))


async def super_potion(ctx):
    """Discard 1 Energy from a damaged Pokémon, then heal 40 from it."""
    damaged = [p for p in ctx.my_pokemon_in_play()
               if ctx.attached_energies(p) and p.get_attribute(AttrID.HP, 0) < ctx.max_hp(p)]
    target = await ctx.choose_pokemon(damaged, "Choose a damaged Pokémon")
    if target is not None and await ctx.discard_energy_from(target, 1):
        await ctx.heal(40, target)


async def revive(ctx):
    """Put a Basic Pokémon from your discard pile onto your Bench with half its HP in damage."""
    picks = await ctx.choose_cards(
        [c for c in ctx.discard_pile() if is_basic_pokemon(c)], 1, minimum=1,
        prompt="Choose a Basic Pokémon",
    )
    if picks and await ctx.bench_pokemon(picks[0]):
        hp = picks[0].get_attribute(AttrID.HP, 0)
        await ctx.set_damage_counters(picks[0], hp // 20)


async def scoop_up(ctx):
    """Return a Pokémon's Basic card to your hand; discard everything else attached."""
    bench = ctx.my_bench()
    candidates = ctx.my_pokemon_in_play() if bench else bench
    target = await ctx.choose_pokemon(candidates, "Choose a Pokémon to return to your hand")
    if target is None:
        return
    stack = full_stack(target)
    basic = next((c for c in stack if is_basic_pokemon(c)), target)
    was_active = target is ctx.my_active()
    await ctx.discard_cards([c for c in stack if c is not basic])
    await ctx.put_in_hand([basic], reveal=False)
    if was_active:
        async def _promote():
            await ctx.session._promote_new_active(ctx.player_id)
        ctx.deferred_actions.append(_promote)


# --- Cards that interact with attacks / evolution -----------------------------

from spirit.game.data_utils import evolves_from
from spirit.game.attributes import PokemonStage
from spirit.game.session.effects import is_pokemon_card
from spirit.game.session.passives import Passive, TurnDamageModifier, carrier_pokemon


async def plus_power(ctx):
    """This turn, your Active's attack does 10 more damage to the Defending Pokémon."""
    active = ctx.my_active()
    if active is not None:
        ctx.add_turn_damage_modifier(TurnDamageModifier(
            amount=10, player_id=ctx.player_id, source_entity_id=active.entity_id))


class DefenderPassive(Passive):
    """Damage done to the carrier by attacks is reduced by 20 (after W/R)."""

    def modify_damage_taken(self, calc, carrier):
        if calc.is_attack and calc.is_opposing and carrier_pokemon(carrier) is calc.target:
            calc.amount = max(0, calc.amount - 20)


async def defender(ctx):
    target = await ctx.choose_pokemon(ctx.my_pokemon_in_play(), "Choose a Pokémon to attach Defender to")
    if target is not None:
        ctx.add_passive_through_opponents_turn(target, DefenderPassive())


def pokemon_flute_condition(board, player_id, pokemon=None):
    opponent = next((p for p in board.player_ids if p != player_id), None)
    discard = board.find_player_area(opponent, "discard") if opponent else None
    bench = board.find_player_area(opponent, "bench") if opponent else None
    return (discard is not None and bench is not None and len(bench.children) < 5
            and any(is_basic_pokemon(c) for c in discard.children))


async def pokemon_flute(ctx):
    picks = await ctx.choose_cards(
        [c for c in ctx.discard_pile(ctx.opponent_id) if is_basic_pokemon(c)], 1, minimum=1,
        prompt="Choose a Basic Pokémon from your opponent's discard pile",
    )
    if picks:
        await ctx.bench_pokemon(picks[0])


def _breeder_targets(board, player_id):
    turn_state = getattr(board, "turn_state", None)
    if turn_state is None:
        return []
    return [p for p in board.pokemon_in_play(player_id)
            if is_basic_pokemon(p) and turn_state.may_evolve_target(p.entity_id)]


def pokemon_breeder_condition(board, player_id, pokemon=None):
    return bool(_breeder_targets(board, player_id))


async def pokemon_breeder(ctx):
    """Evolve a Basic Pokémon straight into a Stage 2 from your hand."""
    target = await ctx.choose_pokemon(_breeder_targets(ctx.board, ctx.player_id),
                                      "Choose a Basic Pokémon in play")
    logic_name = target.get_attribute(AttrID.EVOLUTION_LOGIC_NAME) if target else None
    stage2 = [c for c in ctx.hand() if is_pokemon_card(c)
              and c.get_attribute(AttrID.STAGE) == PokemonStage.STAGE2.value
              and logic_name and evolves_from(c.archetype_id, logic_name)]
    picks = await ctx.choose_cards(stage2, 1, prompt="Choose a Stage 2 Pokémon") if stage2 else []
    if picks:
        await ctx.evolve_pokemon(target, picks[0])


def devolution_spray_condition(board, player_id, pokemon=None):
    return any(p.get_attribute(AttrID.STAGE) != PokemonStage.BASIC.value
               for p in board.pokemon_in_play(player_id))


async def devolution_spray(ctx):
    """Discard all Evolution cards of a chosen Stage or higher from one of your Pokémon."""
    evolved = [p for p in ctx.my_pokemon_in_play()
               if p.get_attribute(AttrID.STAGE) != PokemonStage.BASIC.value]
    target = await ctx.choose_pokemon(evolved, "Choose a Pokémon to devolve")
    if target is None:
        return
    steps = 1
    if target.get_attribute(AttrID.STAGE) == PokemonStage.STAGE2.value:
        steps = 2 if await ctx.choose("Discard Evolution cards of which Stage or higher?",
                                      ["Stage 2", "Stage 1"]) == 1 else 1
    await ctx.devolve_pokemon(target, steps, destination="discard")
    await ctx.cure_all_conditions(target)


async def poke_ball(ctx):
    """Flip a coin; heads searches your deck for any Pokémon."""
    results = await ctx.flip_coins(1, "Poké Ball")
    if not (results and results[0]):
        return
    picks = await ctx.search_deck(is_pokemon_card, count=1, minimum=0, prompt="Choose a Pokémon")
    await ctx.put_in_hand(picks, reveal=True)
    await ctx.shuffle_deck()


# --- Fossil ---------------------------------------------------------------------

async def mr_fuji(ctx):
    """Shuffle a Benched Pokémon and everything attached into your deck."""
    target = await ctx.choose_pokemon(ctx.my_bench(), "Choose a Benched Pokémon")
    if target is not None:
        stack = [c for c in full_stack(target) if c is not target] + [target]
        await ctx.shuffle_into_deck(stack)


async def energy_search(ctx):
    picks = await ctx.search_deck(is_basic_energy_card, count=1, minimum=0,
                                  prompt="Choose a basic Energy card")
    await ctx.put_in_hand(picks, reveal=True)
    await ctx.shuffle_deck()


async def gambler(ctx):
    """Shuffle your hand into your deck; draw 8 on heads, 1 on tails."""
    await ctx.shuffle_into_deck([c for c in ctx.hand() if c is not ctx.source])
    results = await ctx.flip_coins(1, "Gambler")
    await ctx.draw_cards(8 if results and results[0] else 1)


async def recycle(ctx):
    """Flip; heads puts a card from your discard pile on top of your deck."""
    results = await ctx.flip_coins(1, "Recycle")
    if not (results and results[0]):
        return
    picks = await ctx.choose_cards(ctx.discard_pile(), 1, minimum=1, prompt="Choose a card")
    for card in picks:
        await ctx.put_on_top_of_deck(card)
