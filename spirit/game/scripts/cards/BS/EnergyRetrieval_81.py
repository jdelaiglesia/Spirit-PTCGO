from spirit.game.card_effects.base_set import energy_retrieval, requires_hand
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="0b0dab82-1de7-59c4-8e6e-4b2aa650f8ac",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.EnergyRetrieval.Name",
    display_name="Energy Retrieval",
    searchable_by=["Energy Retrieval"],
    subtypes=[],
    collector_number=81,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=energy_retrieval,
    condition=requires_hand(n=2)
)
