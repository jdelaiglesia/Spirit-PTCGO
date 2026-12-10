from spirit.game.card_effects.base_set import computer_search, requires_hand
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="cbeac06c-8bf8-5c29-a596-955ff0f2445c",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.ComputerSearch.Name",
    display_name="Computer Search",
    searchable_by=["Computer Search"],
    subtypes=[],
    collector_number=71,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=computer_search,
    condition=requires_hand(n=3)
)
