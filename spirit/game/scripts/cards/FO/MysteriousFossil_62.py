from spirit.game.card_effects.trainers import FossilBodyPassive, fossil_discard_ability
from spirit.game.data_utils import FossilItemCardDef
from spirit.game.attributes import Rarities

card = FossilItemCardDef(
    guid="9ec980d4-54cf-533d-8c98-426aa73fff4c",
    key="FO",
    name="com.direwolfdigital.cake.data.archetypes.trainer.MysteriousFossil.Name",
    display_name="Mysterious Fossil",
    searchable_by=["Mysterious Fossil"],
    subtypes=[],
    collector_number=62,
    set_code="FO",
    rarity=Rarities.Common,
    hp=10,
    passive=FossilBodyPassive(blocks_conditions=True),
    abilities=[fossil_discard_ability()],
)
