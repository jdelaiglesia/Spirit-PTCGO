from spirit.game.card_effects.base_set import play_targets, player_has_bench, switch
from spirit.game.data_utils import ItemCardDef
from spirit.game.attributes import Rarities

card = ItemCardDef(
    guid="bc14dcbb-a491-5309-8c29-31cddb6a371b",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.trainer.Switch.Name",
    display_name="Switch",
    searchable_by=["Switch"],
    subtypes=[],
    collector_number=95,
    set_code="BS",
    rarity=Rarities.Common,
    effect=switch,
    condition=player_has_bench,
    play_targets=play_targets(opponent=False, bench_only=True)
)
