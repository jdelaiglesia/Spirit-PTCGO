from spirit.game.card_effects.base_set import professors_research
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="ae3252b8-e1cc-5290-9385-a1d6b276ac79",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.ProfessorOak.Name",
    display_name="Professor Oak",
    searchable_by=["Professor Oak"],
    subtypes=[],
    collector_number=88,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=professors_research
)
