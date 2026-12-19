from spirit.game.card_effects.base_set import recycle
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="dc249005-d213-5514-864f-90704c0ca770",
    key="FO",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Recycle.Name",
    display_name="Recycle",
    searchable_by=["Recycle"],
    subtypes=[],
    collector_number=61,
    set_code="FO",
    rarity=Rarities.Common,
    effect=recycle
)
