from spirit.game.card_effects.base_set import requires_damaged_pokemon, super_potion
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="aee1a71a-3df8-5067-b0cb-195ae1ab3724",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.SuperPotion.Name",
    display_name="Super Potion",
    searchable_by=["Super Potion"],
    subtypes=[],
    collector_number=90,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=super_potion,
    condition=requires_damaged_pokemon()
)
