from spirit.game.data_utils import PokemonCardDef, Attack, Ability, Triggers
from spirit.game.attributes import PokemonTypes, PokemonStage, Rarities, SpecialConditions

from spirit.game.card_effects.attacks_common import condition_attack

from spirit.game.card_effects.attacks_common import self_energy_discard_attack, mark_destiny_bond, destiny_bond_on_ko

card = PokemonCardDef(
    guid="bb745b7b-c59b-504d-9cd7-db4402d60c15",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.pokemon.Gastly.Name",
    display_name="Gastly",
    searchable_by=["Gastly", "Basic", "Gastly"],
    subtypes=["Basic"],
    collector_number=50,
    set_code="BS",
    rarity=Rarities.Common,
    hp=30,
    elements=[PokemonTypes.PSYCHIC],
    stage=PokemonStage.BASIC,
    retreat_cost=0,
    resistance_type=PokemonTypes.FIGHTING,
    family_id=92,
    abilities=[
        Attack(
            title="Sleeping Gas",
            game_text="Flip a coin. If heads, the Defending Pok\u00e9mon is now Asleep.",
            cost={PokemonTypes.PSYCHIC: 1},
            effect=condition_attack(SpecialConditions.ASLEEP, flip=True),
        ),
        Attack(
            title="Destiny Bond",
            game_text="Discard 1 Psychic Energy card attached to Gastly in order to use this attack. If a Pok\u00e9mon Knocks Out Gastly during your opponent's next turn, Knock Out that Pok\u00e9mon.",
            cost={PokemonTypes.PSYCHIC: 1, PokemonTypes.COLORLESS: 1},
            effect=self_energy_discard_attack(count=1, energy_type=PokemonTypes.PSYCHIC, also=mark_destiny_bond),
        ),
        Ability(
            title="Destiny Bond (Knock Out)",
            game_text="If a Pokémon Knocks Out Gastly during your opponent's next turn after Destiny Bond, Knock Out that Pokémon.",
            trigger=Triggers.ON_KNOCKED_OUT,
            effect=destiny_bond_on_ko,
        ),
    ],
)