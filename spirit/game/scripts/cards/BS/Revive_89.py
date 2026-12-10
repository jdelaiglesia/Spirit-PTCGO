from spirit.game.card_effects.base_set import revive
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="b45cab76-43ab-53db-87d5-790f3ac63c9a",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Revive.Name",
    display_name="Revive",
    searchable_by=["Revive"],
    subtypes=[],
    collector_number=89,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=revive
)
