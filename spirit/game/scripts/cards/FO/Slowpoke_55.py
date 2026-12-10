from spirit.game.data_utils import PokemonCardDef, Attack, Ability
from spirit.game.attributes import PokemonTypes, PokemonStage, Rarities

from spirit.game.card_effects.attacks_common import self_energy_discard_attack, sequence, flip_heal_self, requires_self_damaged
from spirit.game.card_effects.support_common import recover_from_discard
from spirit.game.session.effects import is_trainer_card

card = PokemonCardDef(
    guid="2ed3486f-46bb-5f11-a1b4-d319b8e07550",
    key="FO",
    name="com.direwolfdigital.cake.data.archetypes.pokemon.Slowpoke.Name",
    display_name="Slowpoke",
    searchable_by=["Slowpoke", "Basic", "Slowpoke"],
    subtypes=["Basic"],
    collector_number=55,
    set_code="FO",
    rarity=Rarities.Common,
    hp=50,
    elements=[PokemonTypes.PSYCHIC],
    stage=PokemonStage.BASIC,
    retreat_cost=1,
    weakness_type=PokemonTypes.PSYCHIC,
    family_id=79,
    abilities=[
        Attack(
            title="Spacing Out",
            game_text="Flip a coin. If heads, remove a damage counter from Slowpoke. This attack can't be used if Slowpoke has no damage counters on it.",
            cost={PokemonTypes.COLORLESS: 1},
            effect=flip_heal_self,
            condition=requires_self_damaged,
        ),
        Attack(
            title="Scavenge",
            game_text="Discard 1 Psychic Energy card attached to Slowpoke in order to use this attack. Put a Trainer card from your discard pile into your hand.",
            cost={PokemonTypes.PSYCHIC: 2},
            effect=sequence(self_energy_discard_attack(count=1, energy_type=PokemonTypes.PSYCHIC), recover_from_discard(is_trainer_card, count=1)),
        ),
    ],
)