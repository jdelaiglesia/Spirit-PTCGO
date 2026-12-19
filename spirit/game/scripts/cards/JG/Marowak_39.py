from spirit.game.data_utils import PokemonCardDef, Attack, Ability
from spirit.game.attributes import PokemonTypes, PokemonStage, Rarities, AttrID

from spirit.game.card_effects.attacks_common import flip_damage
from spirit.game.card_effects.support_common import search_to_bench, requires_bench_space
from spirit.game.session.effects import is_basic_pokemon

def is_basic_fighting(card):
    return is_basic_pokemon(card) and PokemonTypes.FIGHTING.value in (
        card.get_attribute(AttrID.POKEMON_TYPES) or [])


card = PokemonCardDef(
    guid="af948cf3-f867-5ab5-a7ef-538bab04b973",
    key="JG",
    name="com.direwolfdigital.cake.data.archetypes.pokemon.Marowak.Name",
    display_name="Marowak",
    searchable_by=["Marowak", "Stage 1", "Marowak"],
    subtypes=["Stage 1"],
    collector_number=39,
    set_code="JG",
    rarity=Rarities.Uncommon,
    hp=60,
    elements=[PokemonTypes.FIGHTING],
    stage=PokemonStage.STAGE1,
    retreat_cost=1,
    weakness_type=PokemonTypes.GRASS,
    resistance_type=PokemonTypes.LIGHTNING,
    evolves_from="com.direwolfdigital.cake.data.archetypes.pokemon.Cubone.Name",
    family_id=104,
    abilities=[
        Attack(
            title="Bonemerang",
            game_text="Flip 2 coins. This attack does 30 damage times the number of heads.",
            cost={PokemonTypes.FIGHTING: 2},
            damage=30,
            damage_operator="x",
            effect=flip_damage(coins=2, per_heads=30),
        ),
        Attack(
            title="Call for Friend",
            game_text="Search your deck for a Fighting Basic Pok\u00e9mon card and put it onto your Bench. Shuffle your deck afterward. (You can't use this attack if your Bench is full.)",
            cost={PokemonTypes.FIGHTING: 2, PokemonTypes.COLORLESS: 1},
            effect=search_to_bench(is_basic_fighting),
            condition=requires_bench_space(),
        ),
    ],
)