from spirit.game.card_effects.base_set import impostor_professor_oak
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="e16799ba-3669-5cd4-85d3-19b374cb8623",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.ImpostorProfessorOak.Name",
    display_name="Impostor Professor Oak",
    searchable_by=["Impostor Professor Oak"],
    subtypes=[],
    collector_number=73,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=impostor_professor_oak
)
