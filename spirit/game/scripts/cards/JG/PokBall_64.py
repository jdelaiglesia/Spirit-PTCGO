from spirit.game.card_effects.base_set import poke_ball
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="4b0489f7-d7e0-5b1c-a27b-a73dc98e6867",
    key="JG",
    name="com.direwolfdigital.cake.data.archetypes.trainer.PokBall.Name",
    display_name="Poké Ball",
    searchable_by=["Pok\u00e9 Ball"],
    subtypes=[],
    collector_number=64,
    set_code="JG",
    rarity=Rarities.Common,
    effect=poke_ball
)
