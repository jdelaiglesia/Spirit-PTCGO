from spirit.game.card_effects.base_set import energy_removal
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="ba29102d-bffa-50fc-9029-2423e5d1772b",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.EnergyRemoval.Name",
    display_name="Energy Removal",
    searchable_by=["Energy Removal"],
    subtypes=[],
    collector_number=92,
    set_code="BS",
    rarity=Rarities.Common,
    effect=energy_removal
)
