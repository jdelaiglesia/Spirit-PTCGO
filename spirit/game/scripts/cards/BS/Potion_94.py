from spirit.game.card_effects.base_set import heal_item, requires_damaged_pokemon
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="d54dd009-991e-554a-a43e-cbc6b410056e",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Potion.Name",
    display_name="Potion",
    searchable_by=["Potion"],
    subtypes=[],
    collector_number=94,
    set_code="BS",
    rarity=Rarities.Common,
    effect=heal_item(20),
    condition=requires_damaged_pokemon()
)
