from spirit.game.data_utils import PokemonCardDef, Attack, Ability, Activations, Triggers
from spirit.game.attributes import PokemonTypes, PokemonStage, Rarities, AbilityTypes

from spirit.game.card_effects.attacks_common import damage_per, count_energy_beyond_cost

from spirit.game.card_effects.pokemon_powers import power_usable, attach_from_hand_power

_rain_dance, _rain_dance_condition = attach_from_hand_power(PokemonTypes.WATER, PokemonTypes.WATER)

card = PokemonCardDef(
    guid="4e52b95c-0803-5fb1-88bb-d1d9b5cfad66",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.pokemon.Blastoise.Name",
    display_name="Blastoise",
    searchable_by=["Blastoise", "Stage 2", "Blastoise"],
    subtypes=["Stage 2"],
    collector_number=2,
    set_code="BS",
    rarity=Rarities.RareHolo,
    hp=100,
    elements=[PokemonTypes.WATER],
    stage=PokemonStage.STAGE2,
    retreat_cost=3,
    weakness_type=PokemonTypes.LIGHTNING,
    evolves_from="com.direwolfdigital.cake.data.archetypes.pokemon.Wartortle.Name",
    family_id=7,
    abilities=[
        Ability(
            title="Rain Dance",
            game_text="As often as you like during your turn (before your attack), you may attach 1 Water Energy card to 1 of your Water Pok\u00e9mon. (This doesn't use up your 1 Energy card attachment for the turn.) This power can't be used if Blastoise is Asleep, Confused, or Paralyzed.",
            ability_type=AbilityTypes.POKE_POWER,
            activation=Activations.UNLIMITED,
            condition=power_usable(_rain_dance_condition),
            effect=_rain_dance,
        ),
        Attack(
            title="Hydro Pump",
            game_text="Does 40 damage plus 10 more damage for each Water Energy attached to Blastoise but not used to pay for this attack's Energy cost. Extra Water Energy after the 2nd doesn't count.",
            cost={PokemonTypes.WATER: 3},
            damage=40,
            damage_operator="+",
            effect=damage_per(count_energy_beyond_cost(PokemonTypes.WATER, cap=2), 10, base=40),
        ),
    ],
)