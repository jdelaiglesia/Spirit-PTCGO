from spirit.game.card_effects.base_set import energy_search
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="2931b336-c870-5403-b178-933d0e7905d4",
    key="FO",
    name="com.direwolfdigital.cake.data.archetypes.trainer.EnergySearch.Name",
    display_name="Energy Search",
    searchable_by=["Energy Search"],
    subtypes=[],
    collector_number=59,
    set_code="FO",
    rarity=Rarities.Common,
    effect=energy_search
)
