from spirit.game.card_effects.base_set import pokedex
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="32acf046-cf2f-527e-9d42-a512df600cee",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Pokdex.Name",
    display_name="Pokédex",
    searchable_by=["Pok\u00e9dex"],
    subtypes=[],
    collector_number=87,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=pokedex
)
