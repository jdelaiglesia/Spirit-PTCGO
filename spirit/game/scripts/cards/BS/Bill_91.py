from spirit.game.card_effects.base_set import bill
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="4a4961ac-af79-5067-b52d-be88935b48b8",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Bill.Name",
    display_name="Bill",
    searchable_by=["Bill"],
    subtypes=[],
    collector_number=91,
    set_code="BS",
    rarity=Rarities.Common,
    effect=bill
)
