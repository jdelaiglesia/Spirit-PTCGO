from spirit.game.card_effects.base_set import pokemon_trader
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="b3553020-045b-563b-b097-f23232244309",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.PokmonTrader.Name",
    display_name="Pokémon Trader",
    searchable_by=["Pok\u00e9mon Trader"],
    subtypes=[],
    collector_number=77,
    set_code="BS",
    rarity=Rarities.Rare,
    effect=pokemon_trader
)
