from spirit.game.card_effects.base_set import defender
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="4fb149ab-c3e1-5859-9cc9-62e89c0bafd3",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Defender.Name",
    display_name="Defender",
    searchable_by=["Defender"],
    subtypes=[],
    collector_number=80,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=defender
)
