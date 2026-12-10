from spirit.game.data_utils import PokemonCardDef, Attack, Ability, Activations
from spirit.game.attributes import PokemonTypes, PokemonStage, Rarities, SpecialConditions, AbilityTypes

from spirit.game.card_effects.attacks_common import flip_damage, condition_self
from spirit.game.card_effects.pokemon_powers import power_usable, flip_heal_condition, flip_heal

card = PokemonCardDef(
    guid="1ea202dd-8a99-589e-ba48-c6856c4ee186",
    key="JG",
    name="com.direwolfdigital.cake.data.archetypes.pokemon.Vileplume.Name",
    display_name="Vileplume",
    searchable_by=["Vileplume", "Stage 2", "Vileplume"],
    subtypes=["Stage 2"],
    collector_number=15,
    set_code="JG",
    rarity=Rarities.RareHolo,
    hp=80,
    elements=[PokemonTypes.GRASS],
    stage=PokemonStage.STAGE2,
    retreat_cost=2,
    weakness_type=PokemonTypes.FIRE,
    evolves_from="com.direwolfdigital.cake.data.archetypes.pokemon.Gloom.Name",
    family_id=43,
    abilities=[
        Ability(
            title="Heal",
            game_text="Once during your turn (before your attack), you may flip a coin. If heads, remove 1 damage counter from 1 of your Pok\u00e9mon. This power can't be used if Vileplume is Asleep, Confused, or Paralyzed.",
            ability_type=AbilityTypes.POKE_POWER,
            activation=Activations.ONCE_PER_TURN,
            condition=power_usable(flip_heal_condition),
            effect=flip_heal,
        ),
        Attack(
            title="Petal Dance",
            game_text="Flip 3 coins. This attack does 40 damage times the number of heads. Vileplume is now Confused (after doing damage).",
            cost={PokemonTypes.GRASS: 3},
            damage=40,
            damage_operator="x",
            effect=flip_damage(coins=3, per_heads=40, also=condition_self(SpecialConditions.CONFUSED)),
        ),
    ],
)