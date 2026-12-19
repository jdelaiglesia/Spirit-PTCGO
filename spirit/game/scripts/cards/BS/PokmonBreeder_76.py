from spirit.game.card_effects.base_set import pokemon_breeder, pokemon_breeder_condition
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="29584248-5400-52cf-a06d-6585ea159f1b",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.PokmonBreeder.Name",
    display_name="Pokémon Breeder",
    searchable_by=["Pok\u00e9mon Breeder"],
    subtypes=[],
    collector_number=76,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=pokemon_breeder,
    condition=pokemon_breeder_condition
)
