from spirit.game.card_effects.base_set import gambler
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="f7849688-e0a5-50cb-bbaf-58f734588de4",
    key="FO",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Gambler.Name",
    display_name="Gambler",
    searchable_by=["Gambler"],
    subtypes=[],
    collector_number=60,
    set_code="FO",
    rarity=Rarities.Common,
    effect=gambler
)
