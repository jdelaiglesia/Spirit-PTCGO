from spirit.game.card_effects.base_set import pokemon_center, requires_damaged_pokemon
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="e9728209-ae39-5204-ae97-b70869663e0e",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.PokmonCenter.Name",
    display_name="Pokémon Center",
    searchable_by=["Pok\u00e9mon Center"],
    subtypes=[],
    collector_number=85,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=pokemon_center,
    condition=requires_damaged_pokemon()
)
