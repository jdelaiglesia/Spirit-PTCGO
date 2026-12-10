from spirit.game.card_effects.base_set import mr_fuji, player_has_bench
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="adf5c669-018e-5a78-82f9-21f3013e9322",
    key="FO",
    name="com.direwolfdigital.cake.data.archetypes.trainer.MrFuji.Name",
    display_name="Mr. Fuji",
    searchable_by=["Mr. Fuji"],
    subtypes=[],
    collector_number=58,
    set_code="FO",
    rarity=Rarities.Uncommon,
    effect=mr_fuji,
    condition=player_has_bench
)
