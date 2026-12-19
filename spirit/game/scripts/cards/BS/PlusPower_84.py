from spirit.game.card_effects.base_set import plus_power
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="48e34518-e255-5c0b-8a5e-88139b2db800",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.PlusPower.Name",
    display_name="PlusPower",
    searchable_by=["PlusPower"],
    subtypes=[],
    collector_number=84,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=plus_power
)
