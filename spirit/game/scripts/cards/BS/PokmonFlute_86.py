from spirit.game.card_effects.base_set import pokemon_flute, pokemon_flute_condition
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="c0600115-ca94-5116-8c10-f7105ac806f4",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.PokmonFlute.Name",
    display_name="Pokémon Flute",
    searchable_by=["Pok\u00e9mon Flute"],
    subtypes=[],
    collector_number=86,
    set_code="BS",
    rarity=Rarities.Uncommon,
    effect=pokemon_flute,
    condition=pokemon_flute_condition
)
