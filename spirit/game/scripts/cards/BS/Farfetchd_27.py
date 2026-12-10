from spirit.game.data_utils import PokemonCardDef, Attack, Ability
from spirit.game.attributes import PokemonTypes, PokemonStage, Rarities


from spirit.game.card_effects.attacks_common import lock_self_while_in_play, flip_or_nothing

card = PokemonCardDef(
    guid="071b14f6-d26d-5e68-9ef7-5ef04ef34261",
    key="BS",
    name="com.direwolfdigital.cake.data.archetypes.pokemon.Farfetchd.Name",
    display_name="Farfetch'd",
    searchable_by=["Farfetch'd", "Basic", "Farfetchd"],
    subtypes=["Basic"],
    collector_number=27,
    set_code="BS",
    rarity=Rarities.Uncommon,
    hp=50,
    elements=[PokemonTypes.COLORLESS],
    stage=PokemonStage.BASIC,
    retreat_cost=1,
    weakness_type=PokemonTypes.LIGHTNING,
    resistance_type=PokemonTypes.FIGHTING,
    family_id=83,
    abilities=[
        Attack(
            title="Leek Slap",
            game_text="Flip a coin. If tails, this attack does nothing. Either way, you can't use this attack again as long as Farfetch'd stays in play (even putting Farfetch'd on the Bench won't let you use it again).",
            cost={PokemonTypes.COLORLESS: 1},
            damage=30,
            effect=lock_self_while_in_play(flip_or_nothing()),
        ),
        Attack(
            title="Pot Smash",
            cost={PokemonTypes.COLORLESS: 3},
            damage=30,
        ),
    ],
)