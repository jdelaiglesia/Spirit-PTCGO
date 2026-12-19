from spirit.game.data_utils import PokemonCardDef, Attack, Ability
from spirit.game.attributes import PokemonTypes, PokemonStage, Rarities, SpecialConditions

from spirit.game.card_effects.attacks_common import condition_attack, damage_self, sequence
from spirit.game.card_effects.support_common import recover_from_discard
from spirit.game.card_effects.trainers import is_energy_card

card = PokemonCardDef(
    guid="bc590c2d-8e7f-5bc6-a1fd-81a3869f4821",
    key="FO",
    name="com.direwolfdigital.cake.data.archetypes.pokemon.Gastly.Name",
    display_name="Gastly",
    searchable_by=["Gastly", "Basic", "Gastly"],
    subtypes=["Basic"],
    collector_number=33,
    set_code="FO",
    rarity=Rarities.Uncommon,
    hp=50,
    elements=[PokemonTypes.PSYCHIC],
    stage=PokemonStage.BASIC,
    retreat_cost=0,
    resistance_type=PokemonTypes.FIGHTING,
    family_id=92,
    abilities=[
        Attack(
            title="Lick",
            game_text="Flip a coin. If heads, the Defending Pok\u00e9mon is now Paralyzed.",
            cost={PokemonTypes.PSYCHIC: 1},
            damage=10,
            effect=condition_attack(SpecialConditions.PARALYZED, flip=True),
        ),
        Attack(
            title="Energy Conversion",
            game_text="Put up to 2 Energy cards from your discard pile into your hand. Gastly does 10 damage to itself.",
            cost={PokemonTypes.PSYCHIC: 2},
            effect=sequence(recover_from_discard(is_energy_card, count=2, minimum=0), damage_self(10)),
        ),
    ],
)