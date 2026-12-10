from spirit.game.data_utils import DeckEntry, ThemeDeckDef


product = ThemeDeckDef(
    guid="c937da62-e5df-4dda-b469-474ff72b77f6",
    key="NoSet",
    name="Base Fire",
    description="Base Set Fire deck: burn, discard, switch and heal effects.",
    image_name="swsh1inteleonpcd",
    deck_box="82d49cb9-05e3-448a-817c-e7cb649bfca0",
    theme_legal=True,
    contents=[
        DeckEntry("BS/46", 4),  # Charmander
        DeckEntry("BS/24", 3),  # Charmeleon
        DeckEntry("BS/4", 2),  # Charizard
        DeckEntry("BS/28", 3),  # Growlithe
        DeckEntry("BS/23", 2),  # Arcanine
        DeckEntry("BS/68", 3),  # Vulpix
        DeckEntry("BS/12", 2),  # Ninetales
        DeckEntry("BS/36", 2),  # Magmar
        DeckEntry("BS/60", 2),  # Ponyta
        DeckEntry("BS/91", 3),  # Bill
        DeckEntry("BS/88", 2),  # Professor Oak
        DeckEntry("BS/95", 2),  # Switch
        DeckEntry("BS/94", 2),  # Potion
        DeckEntry("BS/84", 2),  # PlusPower
        DeckEntry("BS/92", 2),  # Energy Removal
        DeckEntry("BS/93", 2),  # Gust of Wind
        DeckEntry("BS/85", 1),  # Pokemon Center
        DeckEntry("BS/90", 1),  # Super Potion
        DeckEntry("Free_Energy/2", 20),  # Fire Energy
    ],
)
