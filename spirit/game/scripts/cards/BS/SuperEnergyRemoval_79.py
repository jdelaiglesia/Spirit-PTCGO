from spirit.game.card_effects.base_set import requires_hand, super_energy_removal
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="d6fb7dd9-912b-5b19-b73e-7cd907c300ac",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.SuperEnergyRemoval.Name",
    display_name="Super Energy Removal",
    searchable_by=["Super Energy Removal"],
    subtypes=[],
    collector_number=79,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=super_energy_removal,
    condition=requires_hand(n=2,exclude_self=False)
)
