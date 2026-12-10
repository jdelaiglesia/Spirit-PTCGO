from spirit.game.card_effects.base_set import item_finder, requires_hand
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="614c8467-8be1-5f23-bb8b-989ddf3bf261",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.ItemFinder.Name",
    display_name="Item Finder",
    searchable_by=["Item Finder"],
    subtypes=[],
    collector_number=74,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=item_finder,
    condition=requires_hand(n=3)
)
