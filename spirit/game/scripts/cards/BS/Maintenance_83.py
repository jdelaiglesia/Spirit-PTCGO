from spirit.game.card_effects.base_set import maintenance, requires_hand
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="637b0637-f28f-5e86-879f-a65742999194",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Maintenance.Name",
    display_name="Maintenance",
    searchable_by=["Maintenance"],
    subtypes=[],
    collector_number=83,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=maintenance,
    condition=requires_hand(n=3)
)
