from spirit.game.card_effects.base_set import devolution_spray, devolution_spray_condition
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="52c43ad2-d597-56ab-8dfc-b616de0256c9",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.DevolutionSpray.Name",
    display_name="Devolution Spray",
    searchable_by=["Devolution Spray"],
    subtypes=[],
    collector_number=72,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=devolution_spray,
    condition=devolution_spray_condition
)
