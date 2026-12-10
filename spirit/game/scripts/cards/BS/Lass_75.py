from spirit.game.card_effects.base_set import lass
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="da0753bd-4246-5ff7-b80b-1581a9594eeb",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Lass.Name",
    display_name="Lass",
    searchable_by=["Lass"],
    subtypes=[],
    collector_number=75,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=lass
)
