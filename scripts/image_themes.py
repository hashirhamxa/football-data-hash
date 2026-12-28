"""
image_themes.py
Dedicated theme configuration model and registry for football fixture event banners.
Defines competition-specific color palettes, procedural patterns, typography choices,
and center divider styles.
"""

from dataclasses import dataclass
from typing import Dict, Tuple, Optional


@dataclass(frozen=True)
class CompetitionTheme:
    """
    Encapsulates all visual styling tokens for a specific competition.
    """
    competition_id: str
    name: str
    background_top: Tuple[int, int, int]
    background_bottom: Tuple[int, int, int]
    primary: Tuple[int, int, int]              # Main brand color
    secondary: Tuple[int, int, int]            # Complementary brand color
    highlight: Tuple[int, int, int]            # Bright accent / glow
    text_primary: Tuple[int, int, int]         # Main title & team text
    text_secondary: Tuple[int, int, int]       # Sub-label & meta text
    panel_color: Tuple[int, int, int, int]     # RGBA card fill
    panel_border: Tuple[int, int, int, int]    # RGBA card border
    pattern: str                               # Background procedural pattern ID
    center_style: str                          # Central divider style ID
    font_family: str = "inter"                 # "inter", "montserrat", or "archivo"
    crest_container_style: str = "glass_plate" # "glass_plate", "halo", "pedestal", "metallic", "modern_frame"


# Registry of all competition-specific themes
THEMES_REGISTRY: Dict[str, CompetitionTheme] = {
    # 1. UEFA Champions League: Prestigious deep midnight blue/indigo, constellation geometry, silver-white highlights
    "champions-league": CompetitionTheme(
        competition_id="champions-league",
        name="UEFA Champions League",
        background_top=(6, 12, 34),
        background_bottom=(12, 18, 48),
        primary=(45, 95, 235),
        secondary=(90, 50, 190),
        highlight=(215, 235, 255),
        text_primary=(255, 255, 255),
        text_secondary=(170, 195, 240),
        panel_color=(16, 26, 62, 210),
        panel_border=(75, 120, 230, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # 2. UEFA Europa League: Charcoal-black, energetic warm orange/amber, angular energy ribbons
    "europa-league": CompetitionTheme(
        competition_id="europa-league",
        name="UEFA Europa League",
        background_top=(14, 14, 18),
        background_bottom=(26, 18, 12),
        primary=(255, 102, 0),
        secondary=(230, 60, 20),
        highlight=(255, 185, 30),
        text_primary=(255, 255, 255),
        text_secondary=(245, 190, 140),
        panel_color=(28, 22, 18, 225),
        panel_border=(255, 120, 20, 190),
        pattern="europa_energy_ribbons",
        center_style="europa_energy_divider",
        font_family="archivo",
        crest_container_style="metallic"
    ),

    # 3. UEFA Conference League: Deep black/dark-green, electric neon-green & turquoise, curved shapes
    "conference-league": CompetitionTheme(
        competition_id="conference-league",
        name="UEFA Conference League",
        background_top=(8, 18, 14),
        background_bottom=(12, 28, 20),
        primary=(0, 230, 130),
        secondary=(0, 190, 200),
        highlight=(160, 255, 210),
        text_primary=(255, 255, 255),
        text_secondary=(160, 230, 200),
        panel_color=(14, 30, 22, 220),
        panel_border=(0, 220, 140, 180),
        pattern="conference_curved_geometry",
        center_style="conference_minimal_v",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 4. English Premier League: Deep purple/navy base, electric cyan & neon magenta, bold editorial
    "premier-league": CompetitionTheme(
        competition_id="premier-league",
        name="English Premier League",
        background_top=(24, 6, 38),
        background_bottom=(10, 12, 32),
        primary=(0, 240, 255),
        secondary=(255, 0, 128),
        highlight=(0, 255, 145),
        text_primary=(255, 255, 255),
        text_secondary=(210, 200, 240),
        panel_color=(25, 18, 45, 225),
        panel_border=(0, 225, 255, 180),
        pattern="pl_modern_light_trails",
        center_style="pl_matchday_device",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 5. Spanish La Liga: Dark neutral base, vivid multi-color accent spectrum, circular/radial motion
    "la-liga": CompetitionTheme(
        competition_id="la-liga",
        name="Spanish La Liga",
        background_top=(16, 18, 24),
        background_bottom=(10, 12, 16),
        primary=(255, 59, 48),
        secondary=(255, 204, 0),
        highlight=(255, 140, 0),
        text_primary=(255, 255, 255),
        text_secondary=(240, 220, 190),
        panel_color=(24, 26, 34, 225),
        panel_border=(255, 75, 55, 175),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    # 5b. Spanish La Liga 2: Deep slate/charcoal base, coral-red & golden motion spectrum
    "la-liga-2": CompetitionTheme(
        competition_id="la-liga-2",
        name="Spanish La Liga 2",
        background_top=(18, 16, 26),
        background_bottom=(12, 10, 18),
        primary=(255, 75, 55),
        secondary=(255, 190, 30),
        highlight=(255, 150, 50),
        text_primary=(255, 255, 255),
        text_secondary=(240, 215, 195),
        panel_color=(26, 22, 34, 225),
        panel_border=(255, 75, 55, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    # 6. Italian Serie A: Deep sapphire/royal blue, cool metallic lighting, sharp Italian angles
    "serie-a": CompetitionTheme(
        competition_id="serie-a",
        name="Italian Serie A",
        background_top=(8, 20, 48),
        background_bottom=(4, 10, 26),
        primary=(0, 120, 230),
        secondary=(0, 160, 255),
        highlight=(240, 248, 255),
        text_primary=(255, 255, 255),
        text_secondary=(180, 210, 245),
        panel_color=(15, 28, 56, 225),
        panel_border=(0, 140, 245, 185),
        pattern="seriea_metallic_angles",
        center_style="seriea_vertical_beam",
        font_family="archivo",
        crest_container_style="metallic"
    ),

    # 7. German Bundesliga: Deep graphite/black, bold crimson red, high-energy diagonal motion
    "bundesliga": CompetitionTheme(
        competition_id="bundesliga",
        name="German Bundesliga",
        background_top=(14, 14, 16),
        background_bottom=(22, 22, 26),
        primary=(227, 6, 19),
        secondary=(255, 215, 0),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(225, 205, 205),
        panel_color=(28, 24, 26, 230),
        panel_border=(227, 6, 19, 190),
        pattern="bundesliga_diagonal_dynamics",
        center_style="bundesliga_slash_divider",
        font_family="archivo",
        crest_container_style="modern_frame"
    ),

    # 8. French Ligue 1: Dark navy, electric lime/yellow-green highlight, sleek geometric framing
    "ligue-1": CompetitionTheme(
        competition_id="ligue-1",
        name="French Ligue 1",
        background_top=(10, 16, 30),
        background_bottom=(6, 10, 20),
        primary=(198, 242, 27),
        secondary=(0, 215, 185),
        highlight=(230, 255, 100),
        text_primary=(255, 255, 255),
        text_secondary=(200, 235, 190),
        panel_color=(16, 24, 40, 225),
        panel_border=(198, 242, 27, 185),
        pattern="ligue1_geometric_frames",
        center_style="ligue1_minimal_device",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 9. English Championship: Dark navy & steel blue, white & red accents, authentic matchday
    "championship": CompetitionTheme(
        competition_id="championship",
        name="English Championship",
        background_top=(12, 18, 30),
        background_bottom=(20, 28, 44),
        primary=(218, 41, 28),
        secondary=(45, 95, 170),
        highlight=(245, 245, 245),
        text_primary=(255, 255, 255),
        text_secondary=(190, 205, 225),
        panel_color=(20, 28, 45, 225),
        panel_border=(80, 120, 180, 175),
        pattern="championship_stadium_atmosphere",
        center_style="championship_cross_divider",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 10. English Carabao Cup: Deep graphite & navy, dynamic crimson & silver trophy accents
    "carabao-cup": CompetitionTheme(
        competition_id="carabao-cup",
        name="English Carabao Cup",
        background_top=(14, 18, 28),
        background_bottom=(8, 12, 22),
        primary=(235, 30, 45),
        secondary=(0, 166, 81),
        highlight=(230, 240, 255),
        text_primary=(255, 255, 255),
        text_secondary=(195, 210, 230),
        panel_color=(22, 28, 42, 230),
        panel_border=(235, 30, 45, 190),
        pattern="carabao_cup_geometry",
        center_style="carabao_trophy_divider",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 11. FIFA World Cup: Deep royal burgundy & navy, celestial gold, global arcs
    "world-cup": CompetitionTheme(
        competition_id="world-cup",
        name="FIFA World Cup",
        background_top=(42, 10, 24),
        background_bottom=(14, 18, 36),
        primary=(235, 180, 50),
        secondary=(180, 30, 60),
        highlight=(255, 225, 120),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 190),
        panel_color=(38, 16, 28, 225),
        panel_border=(235, 180, 50, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 12. UEFA Women's Champions League: Deep midnight indigo, vibrant magenta & electric cyan
    "womens-champions-league": CompetitionTheme(
        competition_id="womens-champions-league",
        name="UEFA Women's Champions League",
        background_top=(12, 10, 36),
        background_bottom=(24, 12, 44),
        primary=(235, 30, 120),
        secondary=(0, 210, 255),
        highlight=(255, 225, 245),
        text_primary=(255, 255, 255),
        text_secondary=(230, 190, 230),
        panel_color=(24, 18, 48, 225),
        panel_border=(235, 30, 120, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # 13. UEFA Nations League: Deep midnight navy, mosaic geometry, wide flag cards & lightning VS
    "nations-league": CompetitionTheme(
        competition_id="nations-league",
        name="UEFA Nations League",
        background_top=(24, 38, 68),
        background_bottom=(14, 22, 42),
        primary=(0, 180, 255),
        secondary=(235, 30, 60),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(185, 205, 235),
        panel_color=(16, 28, 54, 225),
        panel_border=(0, 180, 255, 180),
        pattern="nations_league_mosaic",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 14. Arabian Gulf Cup: Deep emerald night, warm desert bronze, rich Arabian gold
    "gulf-cup": CompetitionTheme(
        competition_id="gulf-cup",
        name="Arabian Gulf Cup",
        background_top=(14, 28, 20),
        background_bottom=(28, 20, 12),
        primary=(220, 180, 60),
        secondary=(0, 160, 90),
        highlight=(255, 240, 200),
        text_primary=(255, 255, 255),
        text_secondary=(240, 230, 200),
        panel_color=(18, 28, 20, 225),
        panel_border=(220, 180, 60, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 15. Major League Soccer (MLS): Modern crimson red, dynamic navy blue, sleek silver geometry
    "mls": CompetitionTheme(
        competition_id="mls",
        name="Major League Soccer",
        background_top=(10, 14, 28),
        background_bottom=(20, 12, 30),
        primary=(235, 30, 45),
        secondary=(0, 120, 240),
        highlight=(245, 250, 255),
        text_primary=(255, 255, 255),
        text_secondary=(190, 205, 230),
        panel_color=(20, 26, 44, 230),
        panel_border=(235, 30, 45, 185),
        pattern="carabao_cup_geometry",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 16. Africa Cup of Nations (AFCON): Rich Sahara gold, CAF emerald green, bright energetic highlights
    "africa-cup-of-nations": CompetitionTheme(
        competition_id="africa-cup-of-nations",
        name="Africa Cup of Nations",
        background_top=(12, 24, 18),
        background_bottom=(26, 20, 10),
        primary=(245, 166, 35),
        secondary=(0, 135, 81),
        highlight=(255, 235, 180),
        text_primary=(255, 255, 255),
        text_secondary=(240, 230, 200),
        panel_color=(22, 28, 20, 225),
        panel_border=(245, 166, 35, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 17. Africa Cup of Nations Qualifying: Deep pitch green, athletic amber gold, sharp kinetic geometry
    "afcon-qualifying": CompetitionTheme(
        competition_id="afcon-qualifying",
        name="Africa Cup of Nations Qualifying",
        background_top=(10, 22, 16),
        background_bottom=(18, 16, 24),
        primary=(0, 150, 90),
        secondary=(245, 180, 40),
        highlight=(220, 255, 230),
        text_primary=(255, 255, 255),
        text_secondary=(200, 235, 215),
        panel_color=(16, 26, 20, 225),
        panel_border=(0, 150, 90, 180),
        pattern="carabao_cup_geometry",
        center_style="nations_league_vs",
        font_family="archivo",
        crest_container_style="flag_rounded_card"
    ),

    # 18. International Friendlies: Global azure blue, vivid cyan, clean luminous silver
    "international-friendlies": CompetitionTheme(
        competition_id="international-friendlies",
        name="International Friendlies",
        background_top=(10, 18, 32),
        background_bottom=(16, 24, 44),
        primary=(0, 130, 240),
        secondary=(0, 200, 180),
        highlight=(225, 245, 255),
        text_primary=(255, 255, 255),
        text_secondary=(180, 215, 245),
        panel_color=(16, 24, 44, 225),
        panel_border=(0, 130, 240, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="inter",
        crest_container_style="flag_rounded_card"
    ),

    "club-friendlies": CompetitionTheme(
        competition_id="club-friendlies",
        name="Club Friendly Games",
        background_top=(12, 20, 36),
        background_bottom=(18, 28, 48),
        primary=(0, 140, 255),
        secondary=(0, 210, 190),
        highlight=(230, 245, 255),
        text_primary=(255, 255, 255),
        text_secondary=(185, 220, 245),
        panel_color=(18, 28, 48, 225),
        panel_border=(0, 140, 255, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="inter",
        crest_container_style="modern_frame"
    ),

    # 19. UEFA European U-21 Championship Qualifiers: Deep European midnight blue, electric UEFA cyan & radiant gold, energetic national flag cards
    "uefa-u21-qualifying": CompetitionTheme(
        competition_id="uefa-u21-qualifying",
        name="UEFA European U-21 Championship Qualifiers",
        background_top=(16, 28, 64),
        background_bottom=(8, 14, 38),
        primary=(0, 195, 255),
        secondary=(255, 205, 30),
        highlight=(230, 250, 255),
        text_primary=(255, 255, 255),
        text_secondary=(185, 215, 245),
        panel_color=(18, 28, 56, 225),
        panel_border=(0, 195, 255, 180),
        pattern="nations_league_mosaic",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 20. CONCACAF Nations League: Deep midnight navy, radiant CONCACAF amber gold & electric cyan, energetic flag cards
    "concacaf-nations-league": CompetitionTheme(
        competition_id="concacaf-nations-league",
        name="CONCACAF Nations League",
        background_top=(10, 20, 48),
        background_bottom=(18, 12, 38),
        primary=(245, 166, 35),
        secondary=(0, 195, 255),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 195),
        panel_color=(18, 24, 48, 225),
        panel_border=(245, 166, 35, 180),
        pattern="nations_league_mosaic",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 21. CONCACAF Champions Cup: Deep obsidian & sapphire, brilliant trophy gold, modern crest frames
    "concacaf-champions-cup": CompetitionTheme(
        competition_id="concacaf-champions-cup",
        name="CONCACAF Champions Cup",
        background_top=(8, 14, 30),
        background_bottom=(16, 20, 36),
        primary=(235, 180, 50),
        secondary=(0, 110, 220),
        highlight=(230, 240, 255),
        text_primary=(255, 255, 255),
        text_secondary=(220, 210, 190),
        panel_color=(18, 26, 46, 225),
        panel_border=(235, 180, 50, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 22. CONCACAF Gold Cup: Rich Aztec gold & midnight navy, fiery crimson accents, prestige flag cards
    "concacaf-gold-cup": CompetitionTheme(
        competition_id="concacaf-gold-cup",
        name="CONCACAF Gold Cup",
        background_top=(28, 18, 8),
        background_bottom=(12, 16, 34),
        primary=(255, 185, 20),
        secondary=(220, 30, 50),
        highlight=(255, 245, 210),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 190),
        panel_color=(26, 20, 16, 225),
        panel_border=(255, 185, 20, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 23. Spanish Liga F: Deep violet & midnight slate base, Spanish coral-magenta & golden radial spectrum, modern glass crest plates
    "liga-f": CompetitionTheme(
        competition_id="liga-f",
        name="Spanish Liga F",
        background_top=(24, 12, 36),
        background_bottom=(12, 10, 22),
        primary=(255, 45, 85),
        secondary=(255, 195, 30),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 215, 230),
        panel_color=(28, 18, 38, 225),
        panel_border=(255, 45, 85, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    # 24. English Women's Super League: Deep cyan & midnight navy base, electric turquoise & vibrant magenta trails, modern crest frames
    "womens-super-league": CompetitionTheme(
        competition_id="womens-super-league",
        name="English Women's Super League",
        background_top=(12, 24, 44),
        background_bottom=(18, 12, 34),
        primary=(0, 225, 235),
        secondary=(255, 30, 115),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(190, 230, 245),
        panel_color=(18, 26, 48, 225),
        panel_border=(0, 225, 235, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 25. Saudi Pro League: Royal emerald green & gold, midnight dark-forest base
    "saudi-pro-league": CompetitionTheme(
        competition_id="saudi-pro-league",
        name="Saudi Pro League",
        background_top=(6, 26, 16),
        background_bottom=(10, 36, 24),
        primary=(0, 185, 115),
        secondary=(240, 190, 45),
        highlight=(220, 255, 235),
        text_primary=(255, 255, 255),
        text_secondary=(180, 230, 205),
        panel_color=(14, 32, 22, 225),
        panel_border=(0, 185, 115, 180),
        pattern="neutral_sleek_graphite",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 26. Coppa Italia: Italian Azure & vibrant gold/crimson
    "coppa-italia": CompetitionTheme(
        competition_id="coppa-italia",
        name="Coppa Italia",
        background_top=(8, 20, 38),
        background_bottom=(16, 12, 28),
        primary=(0, 130, 235),
        secondary=(225, 35, 55),
        highlight=(245, 200, 50),
        text_primary=(255, 255, 255),
        text_secondary=(200, 220, 245),
        panel_color=(16, 24, 44, 225),
        panel_border=(0, 130, 235, 180),
        pattern="seriea_hex_geometry",
        center_style="seriea_dynamic_center",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 27. Brazilian Série A: Canary yellow & tropical green / deep obsidian
    "brazilian-serie-a": CompetitionTheme(
        competition_id="brazilian-serie-a",
        name="Brazilian Série A",
        background_top=(12, 26, 18),
        background_bottom=(8, 14, 24),
        primary=(255, 215, 0),
        secondary=(0, 170, 90),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 235, 180),
        panel_color=(16, 28, 22, 225),
        panel_border=(255, 215, 0, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 28. 2. Bundesliga: Gunmetal & flame red/silver
    "2-bundesliga": CompetitionTheme(
        competition_id="2-bundesliga",
        name="2. Bundesliga",
        background_top=(18, 18, 24),
        background_bottom=(26, 14, 16),
        primary=(225, 40, 45),
        secondary=(180, 195, 215),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(225, 200, 200),
        panel_color=(26, 22, 24, 225),
        panel_border=(225, 40, 45, 180),
        pattern="bundesliga_diagonal_slashes",
        center_style="bundesliga_diamond_center",
        font_family="archivo",
        crest_container_style="metallic"
    ),

    # 29. English League One: Deep indigo & bright cyan/crimson
    "league-one": CompetitionTheme(
        competition_id="league-one",
        name="English League One",
        background_top=(14, 18, 38),
        background_bottom=(10, 12, 26),
        primary=(0, 195, 245),
        secondary=(235, 40, 75),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(18, 24, 46, 225),
        panel_border=(0, 195, 245, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    "league-two": CompetitionTheme(
        competition_id="league-two",
        name="English League Two",
        background_top=(14, 18, 38),
        background_bottom=(10, 12, 26),
        primary=(235, 40, 75),
        secondary=(0, 195, 245),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(18, 24, 46, 225),
        panel_border=(235, 40, 75, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    # 30. Scottish Championship: Royal navy & thistle silver/gold
    "scottish-championship": CompetitionTheme(
        competition_id="scottish-championship",
        name="Scottish Championship",
        background_top=(10, 18, 40),
        background_bottom=(16, 12, 30),
        primary=(25, 95, 215),
        secondary=(215, 180, 80),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 215, 245),
        panel_color=(16, 24, 48, 225),
        panel_border=(25, 95, 215, 180),
        pattern="neutral_sleek_graphite",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 31. English FA Trophy: Heritage navy & trophy gold
    "fa-trophy": CompetitionTheme(
        competition_id="fa-trophy",
        name="English FA Trophy",
        background_top=(12, 16, 32),
        background_bottom=(24, 18, 10),
        primary=(240, 185, 45),
        secondary=(20, 85, 185),
        highlight=(255, 245, 205),
        text_primary=(255, 255, 255),
        text_secondary=(235, 220, 190),
        panel_color=(20, 22, 34, 225),
        panel_border=(240, 185, 45, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # English EFL Trophy: Vibrant English EFL Trophy colors
    "efl-trophy": CompetitionTheme(
        competition_id="efl-trophy",
        name="English EFL Trophy",
        background_top=(16, 20, 36),
        background_bottom=(10, 14, 26),
        primary=(0, 168, 142),
        secondary=(235, 30, 45),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 220, 240),
        panel_color=(20, 26, 44, 230),
        panel_border=(0, 168, 142, 190),
        pattern="speed_angles",
        center_style="modern_pillar",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 32. AFC Champions League Elite: Imperial gold & deep midnight indigo
    "afc-champions-league-elite": CompetitionTheme(
        competition_id="afc-champions-league-elite",
        name="AFC Champions League Elite",
        background_top=(8, 14, 36),
        background_bottom=(16, 20, 48),
        primary=(245, 190, 35),
        secondary=(0, 145, 235),
        highlight=(255, 245, 215),
        text_primary=(255, 255, 255),
        text_secondary=(230, 220, 200),
        panel_color=(18, 26, 52, 225),
        panel_border=(245, 190, 35, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # 33. AFC Champions League Two: Electric sapphire & gold
    "afc-champions-league-two": CompetitionTheme(
        competition_id="afc-champions-league-two",
        name="AFC Champions League Two",
        background_top=(10, 16, 34),
        background_bottom=(14, 18, 42),
        primary=(0, 160, 240),
        secondary=(240, 185, 40),
        highlight=(215, 240, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(18, 24, 46, 225),
        panel_border=(0, 160, 240, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 34. ASEAN Championship: Vibrant ruby red & ocean cyan
    "asean-cup": CompetitionTheme(
        competition_id="asean-cup",
        name="ASEAN Championship",
        background_top=(28, 12, 18),
        background_bottom=(10, 20, 34),
        primary=(235, 35, 60),
        secondary=(0, 185, 220),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 215, 225),
        panel_color=(28, 18, 26, 225),
        panel_border=(235, 35, 60, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 35. UEFA Youth League: UEFA electric cyan & star navy
    "uefa-youth-league": CompetitionTheme(
        competition_id="uefa-youth-league",
        name="UEFA Youth League",
        background_top=(8, 16, 38),
        background_bottom=(12, 22, 50),
        primary=(0, 210, 255),
        secondary=(65, 105, 235),
        highlight=(215, 245, 255),
        text_primary=(255, 255, 255),
        text_secondary=(190, 225, 250),
        panel_color=(16, 26, 56, 225),
        panel_border=(0, 210, 255, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 36. Asian Games Men U23: Torch gold & jade green
    "asian-games-men-u23": CompetitionTheme(
        competition_id="asian-games-men-u23",
        name="Asian Games Men U23",
        background_top=(14, 24, 28),
        background_bottom=(10, 16, 24),
        primary=(245, 180, 30),
        secondary=(0, 180, 130),
        highlight=(255, 250, 215),
        text_primary=(255, 255, 255),
        text_secondary=(225, 240, 230),
        panel_color=(18, 28, 30, 225),
        panel_border=(245, 180, 30, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 37. Asian Games Women: Torch gold & coral pink
    "asian-games-women": CompetitionTheme(
        competition_id="asian-games-women",
        name="Asian Games Women",
        background_top=(28, 14, 24),
        background_bottom=(12, 12, 26),
        primary=(255, 60, 115),
        secondary=(245, 180, 30),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 215, 230),
        panel_color=(30, 18, 28, 225),
        panel_border=(255, 60, 115, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 38. Liga Profesional de Fútbol (Argentina): Albiceleste sky blue & solar gold, midnight navy base
    "liga-profesional-argentina": CompetitionTheme(
        competition_id="liga-profesional-argentina",
        name="Liga Profesional de Fútbol",
        background_top=(10, 18, 38),
        background_bottom=(16, 28, 54),
        primary=(116, 172, 223),
        secondary=(246, 180, 14),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(16, 26, 52, 225),
        panel_border=(116, 172, 223, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "supercopa-argentina": CompetitionTheme(
        competition_id="supercopa-argentina",
        name="Supercopa Argentina",
        background_top=(10, 18, 38),
        background_bottom=(16, 28, 54),
        primary=(116, 172, 223),
        secondary=(246, 180, 14),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(16, 26, 52, 225),
        panel_border=(116, 172, 223, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "copa-argentina": CompetitionTheme(
        competition_id="copa-argentina",
        name="Copa Argentina",
        background_top=(10, 18, 38),
        background_bottom=(16, 28, 54),
        primary=(116, 172, 223),
        secondary=(246, 180, 14),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(16, 26, 52, 225),
        panel_border=(116, 172, 223, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 39. Portuguese Primeira Liga: Scarlet red & deep emerald / gold, midnight slate base
    "primeira-liga": CompetitionTheme(
        competition_id="primeira-liga",
        name="Portuguese Primeira Liga",
        background_top=(18, 12, 24),
        background_bottom=(10, 22, 18),
        primary=(230, 20, 40),
        secondary=(0, 168, 110),
        highlight=(255, 215, 60),
        text_primary=(255, 255, 255),
        text_secondary=(235, 215, 220),
        panel_color=(24, 18, 26, 225),
        panel_border=(230, 20, 40, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 40. Turkish Super Lig: Passionate crimson red & star gold / white, midnight obsidian base
    "turkish-super-lig": CompetitionTheme(
        competition_id="turkish-super-lig",
        name="Turkish Super Lig",
        background_top=(26, 8, 14),
        background_bottom=(14, 10, 22),
        primary=(227, 10, 23),
        secondary=(255, 185, 30),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 210, 215),
        panel_color=(28, 16, 20, 225),
        panel_border=(227, 10, 23, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 41. Liga MX (Mexican Liga BBVA MX): Vibrant Mexican emerald green & Aztec crimson red over obsidian midnight jade
    "liga-mx": CompetitionTheme(
        competition_id="liga-mx",
        name="Liga MX",
        background_top=(10, 26, 20),
        background_bottom=(6, 14, 28),
        primary=(0, 168, 89),
        secondary=(206, 17, 38),
        highlight=(0, 230, 118),
        text_primary=(255, 255, 255),
        text_secondary=(200, 240, 215),
        panel_color=(12, 28, 22, 225),
        panel_border=(0, 168, 89, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "liga-de-expansion-mx": CompetitionTheme(
        competition_id="liga-de-expansion-mx",
        name="Liga de Expansión MX",
        background_top=(10, 26, 20),
        background_bottom=(6, 14, 28),
        primary=(0, 168, 89),
        secondary=(206, 17, 38),
        highlight=(0, 230, 118),
        text_primary=(255, 255, 255),
        text_secondary=(200, 240, 215),
        panel_color=(12, 28, 22, 225),
        panel_border=(0, 168, 89, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "liga-mx-women": CompetitionTheme(
        competition_id="liga-mx-women",
        name="Liga MX Femenil",
        background_top=(10, 26, 20),
        background_bottom=(6, 14, 28),
        primary=(0, 168, 89),
        secondary=(206, 17, 38),
        highlight=(0, 230, 118),
        text_primary=(255, 255, 255),
        text_secondary=(200, 240, 215),
        panel_color=(12, 28, 22, 225),
        panel_border=(0, 168, 89, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "mexican-liga-bbva-mx": CompetitionTheme(
        competition_id="liga-mx",
        name="Liga MX",
        background_top=(10, 26, 20),
        background_bottom=(6, 14, 28),
        primary=(0, 168, 89),
        secondary=(206, 17, 38),
        highlight=(0, 230, 118),
        text_primary=(255, 255, 255),
        text_secondary=(200, 240, 215),
        panel_color=(12, 28, 22, 225),
        panel_border=(0, 168, 89, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 42. CONMEBOL Sudamericana: Deep midnight navy / electric royal blue & polished platinum silver
    "conmebol-sudamericana": CompetitionTheme(
        competition_id="conmebol-sudamericana",
        name="CONMEBOL Sudamericana",
        background_top=(8, 16, 36),
        background_bottom=(14, 24, 48),
        primary=(25, 115, 230),
        secondary=(220, 225, 235),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(195, 215, 245),
        panel_color=(14, 24, 48, 225),
        panel_border=(25, 115, 230, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "sudamericana": CompetitionTheme(
        competition_id="conmebol-sudamericana",
        name="CONMEBOL Sudamericana",
        background_top=(8, 16, 36),
        background_bottom=(14, 24, 48),
        primary=(25, 115, 230),
        secondary=(220, 225, 235),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(195, 215, 245),
        panel_color=(14, 24, 48, 225),
        panel_border=(25, 115, 230, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "copa-sudamericana": CompetitionTheme(
        competition_id="conmebol-sudamericana",
        name="CONMEBOL Sudamericana",
        background_top=(8, 16, 36),
        background_bottom=(14, 24, 48),
        primary=(25, 115, 230),
        secondary=(220, 225, 235),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(195, 215, 245),
        panel_color=(14, 24, 48, 225),
        panel_border=(25, 115, 230, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 43. Colombian Primera A: Brilliant Colombian gold & Andean royal blue / passionate crimson, obsidian midnight base
    "colombian-primera-a": CompetitionTheme(
        competition_id="colombian-primera-a",
        name="Colombian Primera A",
        background_top=(12, 18, 38),
        background_bottom=(8, 12, 26),
        primary=(255, 205, 0),
        secondary=(0, 68, 170),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(250, 235, 185),
        panel_color=(14, 22, 44, 225),
        panel_border=(255, 205, 0, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "primera-a": CompetitionTheme(
        competition_id="colombian-primera-a",
        name="Colombian Primera A",
        background_top=(12, 18, 38),
        background_bottom=(8, 12, 26),
        primary=(255, 205, 0),
        secondary=(0, 68, 170),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(250, 235, 185),
        panel_color=(14, 22, 44, 225),
        panel_border=(255, 205, 0, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 44. CONMEBOL Libertadores: Iconic Trophy Gold & Obsidian Midnight Black / Platinum Highlights
    "conmebol-libertadores": CompetitionTheme(
        competition_id="conmebol-libertadores",
        name="CONMEBOL Libertadores",
        background_top=(16, 16, 20),
        background_bottom=(8, 8, 12),
        primary=(230, 185, 45),
        secondary=(215, 220, 230),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 175),
        panel_color=(18, 18, 24, 225),
        panel_border=(230, 185, 45, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "libertadores": CompetitionTheme(
        competition_id="conmebol-libertadores",
        name="CONMEBOL Libertadores",
        background_top=(16, 16, 20),
        background_bottom=(8, 8, 12),
        primary=(230, 185, 45),
        secondary=(215, 220, 230),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 175),
        panel_color=(18, 18, 24, 225),
        panel_border=(230, 185, 45, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "copa-libertadores": CompetitionTheme(
        competition_id="conmebol-libertadores",
        name="CONMEBOL Libertadores",
        background_top=(16, 16, 20),
        background_bottom=(8, 8, 12),
        primary=(230, 185, 45),
        secondary=(215, 220, 230),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 175),
        panel_color=(18, 18, 24, 225),
        panel_border=(230, 185, 45, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 45. Copa Colombia: Electric Andean Navy Blue & Colombian Gold / Crimson Accents
    "copa-colombia": CompetitionTheme(
        competition_id="copa-colombia",
        name="Copa Colombia",
        background_top=(10, 18, 38),
        background_bottom=(6, 12, 26),
        primary=(0, 110, 220),
        secondary=(255, 205, 0),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 175),
        panel_color=(12, 22, 44, 225),
        panel_border=(0, 110, 220, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "copa-betplay": CompetitionTheme(
        competition_id="copa-colombia",
        name="Copa Colombia",
        background_top=(10, 18, 38),
        background_bottom=(6, 12, 26),
        primary=(0, 110, 220),
        secondary=(255, 205, 0),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 175),
        panel_color=(12, 22, 44, 225),
        panel_border=(0, 110, 220, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "copa-betplay-dimayor": CompetitionTheme(
        competition_id="copa-colombia",
        name="Copa Colombia",
        background_top=(10, 18, 38),
        background_bottom=(6, 12, 26),
        primary=(0, 110, 220),
        secondary=(255, 205, 0),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 175),
        panel_color=(12, 22, 44, 225),
        panel_border=(0, 110, 220, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 46. French Ligue 2: Electric Teal/Cyan & Fluorescent Lime / Obsidian Indigo Base
    "ligue-2": CompetitionTheme(
        competition_id="ligue-2",
        name="French Ligue 2",
        background_top=(12, 18, 34),
        background_bottom=(8, 12, 24),
        primary=(0, 215, 185),
        secondary=(198, 242, 27),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 235, 225),
        panel_color=(16, 24, 42, 225),
        panel_border=(0, 215, 185, 180),
        pattern="ligue1_geometric_frames",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    "french-ligue-2": CompetitionTheme(
        competition_id="ligue-2",
        name="French Ligue 2",
        background_top=(12, 18, 34),
        background_bottom=(8, 12, 24),
        primary=(0, 215, 185),
        secondary=(198, 242, 27),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 235, 225),
        panel_color=(16, 24, 42, 225),
        panel_border=(0, 215, 185, 180),
        pattern="ligue1_geometric_frames",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    # 47. Italian Serie B: Vivid Italian Emerald Green & Vibrant Orange / Azzurro Midnight
    "serie-b": CompetitionTheme(
        competition_id="serie-b",
        name="Italian Serie B",
        background_top=(8, 24, 44),
        background_bottom=(6, 14, 28),
        primary=(0, 145, 75),
        secondary=(245, 130, 40),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 235, 215),
        panel_color=(12, 26, 50, 225),
        panel_border=(0, 145, 75, 180),
        pattern="seriea_metallic_angles",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="metallic"
    ),

    "italian-serie-b": CompetitionTheme(
        competition_id="serie-b",
        name="Italian Serie B",
        background_top=(8, 24, 44),
        background_bottom=(6, 14, 28),
        primary=(0, 145, 75),
        secondary=(245, 130, 40),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 235, 215),
        panel_color=(12, 26, 50, 225),
        panel_border=(0, 145, 75, 180),
        pattern="seriea_metallic_angles",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="metallic"
    ),

    # 48. Australian A-League Men: Vivid A-League Orange & Pacific Ocean Sky Blue / Navy Base
    "a-league-men": CompetitionTheme(
        competition_id="a-league-men",
        name="Australian A-League Men",
        background_top=(12, 22, 40),
        background_bottom=(8, 14, 26),
        primary=(250, 75, 25),
        secondary=(0, 165, 230),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 215, 195),
        panel_color=(16, 26, 48, 225),
        panel_border=(250, 75, 25, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "a-league": CompetitionTheme(
        competition_id="a-league-men",
        name="Australian A-League Men",
        background_top=(12, 22, 40),
        background_bottom=(8, 14, 26),
        primary=(250, 75, 25),
        secondary=(0, 165, 230),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 215, 195),
        panel_color=(16, 26, 48, 225),
        panel_border=(250, 75, 25, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "australian-a-league": CompetitionTheme(
        competition_id="a-league-men",
        name="Australian A-League Men",
        background_top=(12, 22, 40),
        background_bottom=(8, 14, 26),
        primary=(250, 75, 25),
        secondary=(0, 165, 230),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 215, 195),
        panel_color=(16, 26, 48, 225),
        panel_border=(250, 75, 25, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "australian-a-league-men": CompetitionTheme(
        competition_id="a-league-men",
        name="Australian A-League Men",
        background_top=(12, 22, 40),
        background_bottom=(8, 14, 26),
        primary=(250, 75, 25),
        secondary=(0, 165, 230),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 215, 195),
        panel_color=(16, 26, 48, 225),
        panel_border=(250, 75, 25, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 49. SAFF Championship: Deep Midnight Bay, Saffron Gold & South Asian Emerald Green / Flag Rounded Cards
    "saff-championship": CompetitionTheme(
        competition_id="saff-championship",
        name="SAFF Championship",
        background_top=(12, 24, 36),
        background_bottom=(8, 16, 24),
        primary=(255, 153, 51),
        secondary=(0, 165, 100),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 195),
        panel_color=(16, 28, 42, 225),
        panel_border=(255, 153, 51, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    "saff-cup": CompetitionTheme(
        competition_id="saff-championship",
        name="SAFF Championship",
        background_top=(12, 24, 36),
        background_bottom=(8, 16, 24),
        primary=(255, 153, 51),
        secondary=(0, 165, 100),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 195),
        panel_color=(16, 28, 42, 225),
        panel_border=(255, 153, 51, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    "saff": CompetitionTheme(
        competition_id="saff-championship",
        name="SAFF Championship",
        background_top=(12, 24, 36),
        background_bottom=(8, 16, 24),
        primary=(255, 153, 51),
        secondary=(0, 165, 100),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 195),
        panel_color=(16, 28, 42, 225),
        panel_border=(255, 153, 51, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 50. Russian Premier League: Arctic Midnight, Premier Red & Russian Blue / Geometric Frames
    "russian-premier-league": CompetitionTheme(
        competition_id="russian-premier-league",
        name="Russian Premier League",
        background_top=(10, 16, 28),
        background_bottom=(6, 10, 18),
        primary=(227, 27, 35),
        secondary=(0, 75, 175),
        highlight=(245, 248, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 220, 245),
        panel_color=(14, 22, 38, 220),
        panel_border=(227, 27, 35, 175),
        pattern="seriea_hex_geometry",
        center_style="bundesliga_diamond_center",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "russian-premier-liga": CompetitionTheme(
        competition_id="russian-premier-league",
        name="Russian Premier League",
        background_top=(10, 16, 28),
        background_bottom=(6, 10, 18),
        primary=(227, 27, 35),
        secondary=(0, 75, 175),
        highlight=(245, 248, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 220, 245),
        panel_color=(14, 22, 38, 220),
        panel_border=(227, 27, 35, 175),
        pattern="seriea_hex_geometry",
        center_style="bundesliga_diamond_center",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "rpl": CompetitionTheme(
        competition_id="russian-premier-league",
        name="Russian Premier League",
        background_top=(10, 16, 28),
        background_bottom=(6, 10, 18),
        primary=(227, 27, 35),
        secondary=(0, 75, 175),
        highlight=(245, 248, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 220, 245),
        panel_color=(14, 22, 38, 220),
        panel_border=(227, 27, 35, 175),
        pattern="seriea_hex_geometry",
        center_style="bundesliga_diamond_center",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 51. German DFB-Pokal: Deep Forest Midnight, DFB Trophy Gold & Emerald Green / Metallic Styling
    "dfb-pokal": CompetitionTheme(
        competition_id="dfb-pokal",
        name="German DFB-Pokal",
        background_top=(10, 24, 18),
        background_bottom=(6, 16, 12),
        primary=(245, 190, 40),
        secondary=(0, 155, 95),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(215, 240, 225),
        panel_color=(12, 28, 22, 225),
        panel_border=(245, 190, 40, 180),
        pattern="bundesliga_diagonal_dynamics",
        center_style="bundesliga_diamond_center",
        font_family="montserrat",
        crest_container_style="metallic"
    ),

    "dfb_pokal": CompetitionTheme(
        competition_id="dfb-pokal",
        name="German DFB-Pokal",
        background_top=(10, 24, 18),
        background_bottom=(6, 16, 12),
        primary=(245, 190, 40),
        secondary=(0, 155, 95),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(215, 240, 225),
        panel_color=(12, 28, 22, 225),
        panel_border=(245, 190, 40, 180),
        pattern="bundesliga_diagonal_dynamics",
        center_style="bundesliga_diamond_center",
        font_family="montserrat",
        crest_container_style="metallic"
    ),

    "german-cup": CompetitionTheme(
        competition_id="dfb-pokal",
        name="German DFB-Pokal",
        background_top=(10, 24, 18),
        background_bottom=(6, 16, 12),
        primary=(245, 190, 40),
        secondary=(0, 155, 95),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(215, 240, 225),
        panel_color=(12, 28, 22, 225),
        panel_border=(245, 190, 40, 180),
        pattern="bundesliga_diagonal_dynamics",
        center_style="bundesliga_diamond_center",
        font_family="montserrat",
        crest_container_style="metallic"
    ),

    # 52. Spanish Copa del Rey: Royal Crimson & Castilian Gold / Radial Spectrum & Trophy Styling
    "copa-del-rey": CompetitionTheme(
        competition_id="copa-del-rey",
        name="Spanish Copa del Rey",
        background_top=(18, 12, 26),
        background_bottom=(10, 8, 18),
        primary=(220, 20, 50),
        secondary=(245, 180, 30),
        highlight=(255, 245, 220),
        text_primary=(255, 255, 255),
        text_secondary=(240, 220, 185),
        panel_color=(24, 16, 32, 225),
        panel_border=(245, 180, 30, 180),
        pattern="laliga_radial_spectrum",
        center_style="carabao_trophy_divider",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    "copa_del_rey": CompetitionTheme(
        competition_id="copa-del-rey",
        name="Spanish Copa del Rey",
        background_top=(18, 12, 26),
        background_bottom=(10, 8, 18),
        primary=(220, 20, 50),
        secondary=(245, 180, 30),
        highlight=(255, 245, 220),
        text_primary=(255, 255, 255),
        text_secondary=(240, 220, 185),
        panel_color=(24, 16, 32, 225),
        panel_border=(245, 180, 30, 180),
        pattern="laliga_radial_spectrum",
        center_style="carabao_trophy_divider",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    "copa-del-ray": CompetitionTheme(
        competition_id="copa-del-rey",
        name="Spanish Copa del Rey",
        background_top=(18, 12, 26),
        background_bottom=(10, 8, 18),
        primary=(220, 20, 50),
        secondary=(245, 180, 30),
        highlight=(255, 245, 220),
        text_primary=(255, 255, 255),
        text_secondary=(240, 220, 185),
        panel_color=(24, 16, 32, 225),
        panel_border=(245, 180, 30, 180),
        pattern="laliga_radial_spectrum",
        center_style="carabao_trophy_divider",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    "spanish-cup": CompetitionTheme(
        competition_id="copa-del-rey",
        name="Spanish Copa del Rey",
        background_top=(18, 12, 26),
        background_bottom=(10, 8, 18),
        primary=(220, 20, 50),
        secondary=(245, 180, 30),
        highlight=(255, 245, 220),
        text_primary=(255, 255, 255),
        text_secondary=(240, 220, 185),
        panel_color=(24, 16, 32, 225),
        panel_border=(245, 180, 30, 180),
        pattern="laliga_radial_spectrum",
        center_style="carabao_trophy_divider",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    # 53. FIFA Under-17 Women's World Cup: Oceanic Midnight, Sunset Coral & Electric Turquoise / Flag Rounded Cards
    "fifa-u17-womens-world-cup": CompetitionTheme(
        competition_id="fifa-u17-womens-world-cup",
        name="FIFA Under-17 Women's World Cup",
        background_top=(10, 20, 38),
        background_bottom=(6, 12, 24),
        primary=(245, 55, 110),
        secondary=(0, 210, 195),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 245, 240),
        panel_color=(14, 26, 46, 225),
        panel_border=(0, 210, 195, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    "fifa-u-17-womens-world-cup": CompetitionTheme(
        competition_id="fifa-u17-womens-world-cup",
        name="FIFA Under-17 Women's World Cup",
        background_top=(10, 20, 38),
        background_bottom=(6, 12, 24),
        primary=(245, 55, 110),
        secondary=(0, 210, 195),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 245, 240),
        panel_color=(14, 26, 46, 225),
        panel_border=(0, 210, 195, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    "fifa-wworld-u17": CompetitionTheme(
        competition_id="fifa-u17-womens-world-cup",
        name="FIFA Under-17 Women's World Cup",
        background_top=(10, 20, 38),
        background_bottom=(6, 12, 24),
        primary=(245, 55, 110),
        secondary=(0, 210, 195),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 245, 240),
        panel_color=(14, 26, 46, 225),
        panel_border=(0, 210, 195, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    "u17-womens-world-cup": CompetitionTheme(
        competition_id="fifa-u17-womens-world-cup",
        name="FIFA Under-17 Women's World Cup",
        background_top=(10, 20, 38),
        background_bottom=(6, 12, 24),
        primary=(245, 55, 110),
        secondary=(0, 210, 195),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 245, 240),
        panel_color=(14, 26, 46, 225),
        panel_border=(0, 210, 195, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # 54. Concacaf Central American Cup: Oceanic Teal-Navy, Solar Gold & Tropical Jade / Modern Frame
    "concacaf-central-american-cup": CompetitionTheme(
        competition_id="concacaf-central-american-cup",
        name="Concacaf Central American Cup",
        background_top=(12, 22, 34),
        background_bottom=(8, 14, 24),
        primary=(245, 175, 25),
        secondary=(0, 165, 115),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(220, 240, 230),
        panel_color=(16, 28, 42, 225),
        panel_border=(245, 175, 25, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "central-american-cup": CompetitionTheme(
        competition_id="concacaf-central-american-cup",
        name="Concacaf Central American Cup",
        background_top=(12, 22, 34),
        background_bottom=(8, 14, 24),
        primary=(245, 175, 25),
        secondary=(0, 165, 115),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(220, 240, 230),
        panel_color=(16, 28, 42, 225),
        panel_border=(245, 175, 25, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "copa-centroamericana": CompetitionTheme(
        competition_id="concacaf-central-american-cup",
        name="Concacaf Central American Cup",
        background_top=(12, 22, 34),
        background_bottom=(8, 14, 24),
        primary=(245, 175, 25),
        secondary=(0, 165, 115),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(220, 240, 230),
        panel_color=(16, 28, 42, 225),
        panel_border=(245, 175, 25, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 55. Swedish Allsvenskan: Nordic Baltic Blue, Radiant Swedish Yellow & Royal Azure / Modern Frame
    "swedish-allsvenskan": CompetitionTheme(
        competition_id="swedish-allsvenskan",
        name="Swedish Allsvenskan",
        background_top=(10, 24, 48),
        background_bottom=(6, 14, 28),
        primary=(254, 204, 0),
        secondary=(0, 106, 167),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 230, 250),
        panel_color=(14, 28, 52, 225),
        panel_border=(254, 204, 0, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "allsvenskan": CompetitionTheme(
        competition_id="swedish-allsvenskan",
        name="Swedish Allsvenskan",
        background_top=(10, 24, 48),
        background_bottom=(6, 14, 28),
        primary=(254, 204, 0),
        secondary=(0, 106, 167),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 230, 250),
        panel_color=(14, 28, 52, 225),
        panel_border=(254, 204, 0, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # 57. Indian Super League: Vibrant saffron/orange, deep marine navy, gold accent
    "indian-super-league": CompetitionTheme(
        competition_id="indian-super-league",
        name="Indian Super League",
        background_top=(12, 20, 42),
        background_bottom=(8, 12, 28),
        primary=(245, 130, 32),
        secondary=(25, 75, 175),
        highlight=(255, 215, 0),
        text_primary=(255, 255, 255),
        text_secondary=(240, 210, 180),
        panel_color=(18, 28, 54, 220),
        panel_border=(245, 130, 32, 170),
        pattern="speed_streaks",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 58. Australian A-League Women: Electric cyan, vibrant coral/orange, deep indigo
    "a-league-women": CompetitionTheme(
        competition_id="a-league-women",
        name="Australian A-League Women",
        background_top=(10, 22, 38),
        background_bottom=(6, 14, 26),
        primary=(0, 180, 216),
        secondary=(255, 112, 67),
        highlight=(144, 224, 239),
        text_primary=(255, 255, 255),
        text_secondary=(180, 220, 240),
        panel_color=(16, 30, 50, 220),
        panel_border=(0, 180, 216, 170),
        pattern="geometric_mesh",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 59. Peruvian Liga 1 Te Apuesto: Inca gold, vivid crimson red, deep obsidian
    "liga-1-te-apuesto": CompetitionTheme(
        competition_id="liga-1-te-apuesto",
        name="Peruvian Liga 1",
        background_top=(28, 10, 14),
        background_bottom=(16, 6, 8),
        primary=(215, 30, 45),
        secondary=(245, 180, 25),
        highlight=(255, 225, 100),
        text_primary=(255, 255, 255),
        text_secondary=(240, 200, 205),
        panel_color=(36, 16, 20, 225),
        panel_border=(215, 30, 45, 175),
        pattern="subtle_waves",
        center_style="stadium_laser",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 60. Chilean Primera Division: Royal navy, Andean crimson, pure white
    "liga-de-primera": CompetitionTheme(
        competition_id="liga-de-primera",
        name="Chilean Primera División",
        background_top=(10, 18, 36),
        background_bottom=(6, 10, 22),
        primary=(210, 25, 40),
        secondary=(0, 65, 180),
        highlight=(230, 240, 255),
        text_primary=(255, 255, 255),
        text_secondary=(190, 210, 240),
        panel_color=(16, 26, 48, 220),
        panel_border=(210, 25, 40, 170),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 61. U20 Copa do Brasil: Brazilian solar yellow, emerald green, royal azure
    "u20-copa-do-brasil": CompetitionTheme(
        competition_id="u20-copa-do-brasil",
        name="U20 Copa do Brasil",
        background_top=(8, 26, 18),
        background_bottom=(4, 16, 10),
        primary=(255, 215, 0),
        secondary=(0, 155, 60),
        highlight=(120, 240, 160),
        text_primary=(255, 255, 255),
        text_secondary=(220, 245, 220),
        panel_color=(14, 36, 24, 225),
        panel_border=(255, 215, 0, 175),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 62. Copa do Brasil Feminino: Canary gold, lush amazon green, magenta aura
    "copa-do-brasil-feminino": CompetitionTheme(
        competition_id="copa-do-brasil-feminino",
        name="Copa do Brasil Feminino",
        background_top=(10, 24, 20),
        background_bottom=(6, 14, 12),
        primary=(255, 205, 30),
        secondary=(0, 160, 75),
        highlight=(255, 105, 180),
        text_primary=(255, 255, 255),
        text_secondary=(230, 245, 235),
        panel_color=(16, 34, 28, 225),
        panel_border=(255, 205, 30, 175),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 63. South African Premiership: Radiant sun gold, evergreen, obsidian
    "south-african-premiership": CompetitionTheme(
        competition_id="south-african-premiership",
        name="South African Premiership",
        background_top=(18, 20, 16),
        background_bottom=(10, 12, 10),
        primary=(255, 185, 20),
        secondary=(0, 125, 65),
        highlight=(255, 225, 120),
        text_primary=(255, 255, 255),
        text_secondary=(235, 230, 210),
        panel_color=(26, 28, 24, 225),
        panel_border=(255, 185, 20, 175),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 64. English FA Cup: Prestigious Emirates red, FA trophy gold, rich dark base
    "fa-cup": CompetitionTheme(
        competition_id="fa-cup",
        name="English FA Cup",
        background_top=(20, 10, 24),
        background_bottom=(12, 6, 16),
        primary=(220, 20, 60),
        secondary=(212, 175, 55),
        highlight=(255, 230, 160),
        text_primary=(255, 255, 255),
        text_secondary=(240, 215, 180),
        panel_color=(28, 16, 26, 225),
        panel_border=(220, 20, 60, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="archivo",
        crest_container_style="glass_plate"
    ),

    # 65. NWSL: Dynamic teal, American red/white/navy
    "nwsl": CompetitionTheme(
        competition_id="nwsl",
        name="National Women's Soccer League",
        background_top=(10, 18, 32),
        background_bottom=(6, 12, 22),
        primary=(0, 180, 216),
        secondary=(230, 57, 70),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 245),
        panel_color=(16, 26, 44, 225),
        panel_border=(0, 180, 216, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="montserrat",
        crest_container_style="glass_plate"
    ),

    # 66. Polish Ekstraklasa: Ekstraklasa blue, Polish crimson, sleek navy
    "ekstraklasa": CompetitionTheme(
        competition_id="ekstraklasa",
        name="Polish Ekstraklasa",
        background_top=(12, 18, 30),
        background_bottom=(8, 12, 20),
        primary=(0, 102, 204),
        secondary=(220, 30, 45),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 220, 245),
        panel_color=(18, 24, 38, 225),
        panel_border=(0, 102, 204, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 67. Egypt Cup: Egyptian gold, pharaonic red, dark obsidian
    "egypt-cup": CompetitionTheme(
        competition_id="egypt-cup",
        name="Egypt Cup",
        background_top=(24, 18, 12),
        background_bottom=(14, 10, 8),
        primary=(212, 175, 55),
        secondary=(180, 20, 20),
        highlight=(255, 235, 160),
        text_primary=(255, 255, 255),
        text_secondary=(240, 230, 200),
        panel_color=(32, 24, 16, 225),
        panel_border=(212, 175, 55, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 68. Dutch Eredivisie: Royal blue, vibrant Dutch orange, clean modern look
    "eredivisie": CompetitionTheme(
        competition_id="eredivisie",
        name="Dutch Eredivisie",
        background_top=(14, 20, 36),
        background_bottom=(8, 12, 22),
        primary=(0, 114, 206),
        secondary=(255, 102, 0),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(18, 26, 46, 225),
        panel_border=(0, 114, 206, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 69. Canadian Premier League: Canadian maple leaf red, deep navy blue
    "canadian-premier-league": CompetitionTheme(
        competition_id="canadian-premier-league",
        name="Canadian Premier League",
        background_top=(24, 10, 12),
        background_bottom=(14, 6, 8),
        primary=(218, 41, 28),
        secondary=(0, 43, 91),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 210, 215),
        panel_color=(32, 16, 18, 225),
        panel_border=(218, 41, 28, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="archivo",
        crest_container_style="glass_plate"
    ),

    # 70. Serie A Women: Italian azzurro, vibrant magenta, sleek dark plate
    "serie-a-women": CompetitionTheme(
        competition_id="serie-a-women",
        name="Serie A Women",
        background_top=(10, 20, 36),
        background_bottom=(6, 12, 24),
        primary=(0, 140, 255),
        secondary=(255, 60, 140),
        highlight=(220, 240, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 250),
        panel_color=(16, 28, 48, 225),
        panel_border=(0, 140, 255, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 71. Copa do Brasil: Brazilian gold, amazon green, electric emerald
    "copa-do-brasil": CompetitionTheme(
        competition_id="copa-do-brasil",
        name="Copa do Brasil",
        background_top=(8, 24, 16),
        background_bottom=(4, 14, 10),
        primary=(255, 215, 0),
        secondary=(0, 155, 60),
        highlight=(120, 240, 160),
        text_primary=(255, 255, 255),
        text_secondary=(220, 245, 220),
        panel_color=(14, 34, 24, 225),
        panel_border=(255, 215, 0, 175),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 72. Kenyan Premier League: Kenyan flag red, green, bold typography
    "kenya-premier-league": CompetitionTheme(
        competition_id="kenya-premier-league",
        name="Kenyan Premier League",
        background_top=(22, 16, 14),
        background_bottom=(12, 10, 8),
        primary=(186, 12, 47),
        secondary=(0, 102, 0),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(240, 225, 220),
        panel_color=(30, 22, 20, 225),
        panel_border=(186, 12, 47, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 73. CAF Super Cup: African gold, CAF emerald green, prestigious dark base
    "caf-super-cup": CompetitionTheme(
        competition_id="caf-super-cup",
        name="CAF Super Cup",
        background_top=(18, 22, 16),
        background_bottom=(10, 14, 10),
        primary=(212, 175, 55),
        secondary=(0, 135, 65),
        highlight=(255, 230, 140),
        text_primary=(255, 255, 255),
        text_secondary=(230, 240, 220),
        panel_color=(26, 32, 22, 225),
        panel_border=(212, 175, 55, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 74. Frauen-Bundesliga: German women's football coral-magenta & dynamic cyan
    "frauen-bundesliga": CompetitionTheme(
        competition_id="frauen-bundesliga",
        name="Frauen-Bundesliga",
        background_top=(20, 12, 24),
        background_bottom=(12, 8, 16),
        primary=(220, 0, 70),
        secondary=(0, 180, 216),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(240, 220, 235),
        panel_color=(28, 18, 32, 225),
        panel_border=(220, 0, 70, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 75. SuperLiga României: Romanian tricolor blue, gold & red accent
    "superliga-romaniei": CompetitionTheme(
        competition_id="superliga-romaniei",
        name="SuperLiga României",
        background_top=(10, 16, 32),
        background_bottom=(6, 10, 20),
        primary=(0, 80, 180),
        secondary=(255, 205, 0),
        highlight=(220, 20, 60),
        text_primary=(255, 255, 255),
        text_secondary=(210, 230, 250),
        panel_color=(16, 24, 44, 225),
        panel_border=(0, 80, 180, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 76. Guatemalan Liga Nacional: Sky blue & pure white maya palette
    "guatemalan-liga-nacional": CompetitionTheme(
        competition_id="guatemalan-liga-nacional",
        name="Guatemalan Liga Nacional",
        background_top=(12, 22, 34),
        background_bottom=(6, 14, 22),
        primary=(73, 151, 208),
        secondary=(255, 255, 255),
        highlight=(160, 215, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 230, 250),
        panel_color=(18, 30, 46, 225),
        panel_border=(73, 151, 208, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 77. Bolivian División Profesional: Andean red, sun gold & rainforest green
    "bolivian-primera-division": CompetitionTheme(
        competition_id="bolivian-primera-division",
        name="Bolivian División Profesional",
        background_top=(22, 14, 14),
        background_bottom=(12, 8, 8),
        primary=(213, 43, 30),
        secondary=(253, 218, 36),
        highlight=(0, 122, 61),
        text_primary=(255, 255, 255),
        text_secondary=(245, 230, 215),
        panel_color=(30, 20, 20, 225),
        panel_border=(213, 43, 30, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # 78. Paraguayan Primera División: Patriotic red, deep royal blue & white
    "paraguayan-primera-division": CompetitionTheme(
        competition_id="paraguayan-primera-division",
        name="Paraguayan Primera División",
        background_top=(14, 18, 32),
        background_bottom=(8, 10, 20),
        primary=(213, 43, 30),
        secondary=(0, 56, 168),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(220, 230, 250),
        panel_color=(20, 26, 44, 225),
        panel_border=(0, 56, 168, 180),
        pattern="tactical_hex",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    "womens-fa-cup": CompetitionTheme(
        competition_id="womens-fa-cup",
        name="Women's FA Cup",
        background_top=(14, 18, 38),
        background_bottom=(8, 12, 28),
        primary=(235, 40, 75),
        secondary=(245, 180, 30),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(225, 235, 250),
        panel_color=(18, 22, 42, 225),
        panel_border=(235, 40, 75, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "northern-super-league": CompetitionTheme(
        competition_id="northern-super-league",
        name="Northern Super League",
        background_top=(16, 22, 38),
        background_bottom=(10, 14, 26),
        primary=(220, 40, 60),
        secondary=(0, 170, 220),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 230, 245),
        panel_color=(18, 24, 44, 225),
        panel_border=(220, 40, 60, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "usl-league-one": CompetitionTheme(
        competition_id="usl-league-one",
        name="USL League One",
        background_top=(12, 20, 36),
        background_bottom=(8, 14, 28),
        primary=(0, 140, 240),
        secondary=(240, 60, 60),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(200, 225, 245),
        panel_color=(16, 24, 42, 225),
        panel_border=(0, 140, 240, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "caf-womens-champions-league": CompetitionTheme(
        competition_id="caf-womens-champions-league",
        name="CAF Women's Champions League",
        background_top=(12, 28, 22),
        background_bottom=(6, 16, 12),
        primary=(218, 165, 32),
        secondary=(0, 135, 65),
        highlight=(255, 220, 130),
        text_primary=(255, 255, 255),
        text_secondary=(220, 240, 230),
        panel_color=(16, 36, 28, 225),
        panel_border=(218, 165, 32, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    "colombian-primera-b": CompetitionTheme(
        competition_id="colombian-primera-b",
        name="Colombian Primera B",
        background_top=(12, 18, 38),
        background_bottom=(8, 12, 26),
        primary=(255, 205, 0),
        secondary=(200, 20, 40),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(250, 235, 185),
        panel_color=(14, 22, 44, 225),
        panel_border=(255, 205, 0, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    "copa-bolivia": CompetitionTheme(
        competition_id="copa-bolivia",
        name="Copa Bolivia",
        background_top=(22, 14, 14),
        background_bottom=(12, 8, 8),
        primary=(213, 43, 30),
        secondary=(253, 218, 36),
        highlight=(0, 122, 61),
        text_primary=(255, 255, 255),
        text_secondary=(245, 230, 215),
        panel_color=(30, 20, 20, 225),
        panel_border=(213, 43, 30, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # USL Championship: Bold American soccer styling, deep navy/slate, gold and bright crimson accents
    "usl-championship": CompetitionTheme(
        competition_id="usl-championship",
        name="USL Championship",
        background_top=(12, 18, 32),
        background_bottom=(6, 10, 20),
        primary=(0, 60, 130),
        secondary=(212, 175, 55),
        highlight=(255, 215, 0),
        text_primary=(255, 255, 255),
        text_secondary=(210, 225, 245),
        panel_color=(16, 24, 42, 225),
        panel_border=(0, 100, 200, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # King's Cup (Thailand): Royal Thai navy, gold and crimson red flourishes
    "king-s-cup": CompetitionTheme(
        competition_id="king-s-cup",
        name="King's Cup",
        background_top=(14, 18, 34),
        background_bottom=(8, 10, 22),
        primary=(0, 40, 120),
        secondary=(218, 41, 28),
        highlight=(245, 190, 40),
        text_primary=(255, 255, 255),
        text_secondary=(240, 230, 210),
        panel_color=(20, 25, 45, 225),
        panel_border=(218, 175, 40, 180),
        pattern="subtle_waves",
        center_style="modern_glass_capsule",
        font_family="inter",
        crest_container_style="glass_plate"
    ),

    # FIFA Under-17 World Cup: Midnight blue, FIFA trophy gold, and vibrant cyan accents
    "fifa-u17-world-cup": CompetitionTheme(
        competition_id="fifa-u17-world-cup",
        name="FIFA Under-17 World Cup",
        background_top=(10, 18, 36),
        background_bottom=(6, 10, 22),
        primary=(0, 110, 220),
        secondary=(245, 190, 40),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(210, 230, 250),
        panel_color=(14, 24, 44, 225),
        panel_border=(0, 120, 220, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # FA Women's League Cup: Energetic magenta/crimson, electric teal, and deep English cup navy
    "womens-league-cup": CompetitionTheme(
        competition_id="womens-league-cup",
        name="FA Women's League Cup",
        background_top=(14, 16, 36),
        background_bottom=(8, 10, 24),
        primary=(225, 30, 95),
        secondary=(0, 185, 225),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(220, 235, 250),
        panel_color=(18, 22, 44, 225),
        panel_border=(225, 30, 95, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # CAF Champions League: Deep continental emerald & gold, majestic African club football styling
    "caf-champions-league": CompetitionTheme(
        competition_id="caf-champions-league",
        name="CAF Champions League",
        background_top=(10, 24, 16),
        background_bottom=(18, 16, 8),
        primary=(240, 175, 40),
        secondary=(0, 145, 85),
        highlight=(255, 230, 140),
        text_primary=(255, 255, 255),
        text_secondary=(235, 225, 195),
        panel_color=(18, 28, 20, 225),
        panel_border=(240, 175, 40, 185),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # CAF Confederation Cup: Rich copper/amber & deep forest green
    "caf-confederation-cup": CompetitionTheme(
        competition_id="caf-confederation-cup",
        name="CAF Confederation Cup",
        background_top=(16, 22, 14),
        background_bottom=(24, 14, 10),
        primary=(235, 120, 25),
        secondary=(0, 140, 75),
        highlight=(255, 210, 120),
        text_primary=(255, 255, 255),
        text_secondary=(240, 220, 190),
        panel_color=(24, 24, 18, 225),
        panel_border=(235, 120, 25, 180),
        pattern="europa_energy_ribbons",
        center_style="europa_energy_divider",
        font_family="archivo",
        crest_container_style="metallic"
    ),

    # African Nations Championship (CHAN): Warm savannah gold & emerald national styling
    "african-nations-championship": CompetitionTheme(
        competition_id="african-nations-championship",
        name="African Nations Championship",
        background_top=(14, 26, 18),
        background_bottom=(22, 18, 10),
        primary=(245, 175, 35),
        secondary=(0, 150, 80),
        highlight=(255, 240, 180),
        text_primary=(255, 255, 255),
        text_secondary=(235, 230, 200),
        panel_color=(20, 30, 22, 225),
        panel_border=(245, 175, 35, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # Women's Africa Cup of Nations (WAFCON): Vibrant gold, emerald & magenta highlights
    "womens-afcon": CompetitionTheme(
        competition_id="womens-afcon",
        name="Women's Africa Cup of Nations",
        background_top=(18, 14, 30),
        background_bottom=(12, 24, 18),
        primary=(245, 166, 35),
        secondary=(225, 45, 125),
        highlight=(255, 230, 180),
        text_primary=(255, 255, 255),
        text_secondary=(240, 225, 210),
        panel_color=(24, 22, 34, 225),
        panel_border=(245, 166, 35, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # FIFA World Cup Qualifying - CAF: Deep forest & FIFA gold
    "fifa-wcq-caf": CompetitionTheme(
        competition_id="fifa-wcq-caf",
        name="FIFA World Cup Qualifying - CAF",
        background_top=(12, 22, 18),
        background_bottom=(10, 14, 24),
        primary=(235, 180, 50),
        secondary=(0, 145, 85),
        highlight=(255, 230, 140),
        text_primary=(255, 255, 255),
        text_secondary=(230, 235, 215),
        panel_color=(18, 26, 24, 225),
        panel_border=(235, 180, 50, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # FIFA Women's World Cup Qualifying - UEFA: Midnight indigo, electric cyan & crimson-magenta
    "fifa-wwcq-uefa": CompetitionTheme(
        competition_id="fifa-wwcq-uefa",
        name="FIFA Women's World Cup Qualifying - UEFA",
        background_top=(14, 14, 38),
        background_bottom=(24, 10, 32),
        primary=(0, 200, 245),
        secondary=(230, 40, 125),
        highlight=(255, 230, 245),
        text_primary=(255, 255, 255),
        text_secondary=(220, 225, 245),
        panel_color=(22, 18, 44, 225),
        panel_border=(0, 200, 245, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # FIFA Women's World Cup Qualifying - Playoff Tournament: Global gold, teal & magenta
    "fifa-wwcq-playoff": CompetitionTheme(
        competition_id="fifa-wwcq-playoff",
        name="FIFA Women's World Cup Qualifying - Playoff Tournament",
        background_top=(28, 10, 32),
        background_bottom=(10, 18, 36),
        primary=(240, 185, 55),
        secondary=(220, 40, 120),
        highlight=(255, 235, 175),
        text_primary=(255, 255, 255),
        text_secondary=(235, 220, 240),
        panel_color=(28, 16, 36, 225),
        panel_border=(240, 185, 55, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # Concacaf W Championship: Deep ocean navy, vibrant coral & gold
    "concacaf-w-championship": CompetitionTheme(
        competition_id="concacaf-w-championship",
        name="Concacaf W Championship",
        background_top=(10, 18, 36),
        background_bottom=(22, 12, 30),
        primary=(245, 180, 45),
        secondary=(0, 195, 215),
        highlight=(255, 235, 180),
        text_primary=(255, 255, 255),
        text_secondary=(220, 230, 245),
        panel_color=(16, 22, 42, 225),
        panel_border=(245, 180, 45, 180),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # Women's International Friendlies: Sleek twilight violet, cyan & silver
    "womens-international-friendlies": CompetitionTheme(
        competition_id="womens-international-friendlies",
        name="Women's International Friendlies",
        background_top=(18, 14, 34),
        background_bottom=(10, 14, 26),
        primary=(0, 200, 240),
        secondary=(220, 50, 140),
        highlight=(240, 245, 255),
        text_primary=(255, 255, 255),
        text_secondary=(215, 220, 240),
        panel_color=(24, 20, 42, 225),
        panel_border=(0, 200, 240, 175),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="inter",
        crest_container_style="flag_rounded_card"
    ),

    # FIFA Women's World Cup: Deep royal plum, celestial gold & vibrant cyan
    "fifa-womens-world-cup": CompetitionTheme(
        competition_id="fifa-womens-world-cup",
        name="FIFA Women's World Cup",
        background_top=(34, 10, 36),
        background_bottom=(12, 16, 36),
        primary=(240, 185, 50),
        secondary=(0, 205, 215),
        highlight=(255, 235, 160),
        text_primary=(255, 255, 255),
        text_secondary=(240, 225, 240),
        panel_color=(32, 16, 38, 225),
        panel_border=(240, 185, 50, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="flag_rounded_card"
    ),

    # FIFA Intercontinental Cup: Prestigious onyx & FIFA gold
    "fifa-intercontinental-cup": CompetitionTheme(
        competition_id="fifa-intercontinental-cup",
        name="FIFA Intercontinental Cup",
        background_top=(16, 14, 22),
        background_bottom=(8, 10, 18),
        primary=(235, 185, 55),
        secondary=(0, 140, 230),
        highlight=(255, 235, 150),
        text_primary=(255, 255, 255),
        text_secondary=(230, 225, 210),
        panel_color=(22, 20, 30, 225),
        panel_border=(235, 185, 55, 185),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # FIFA Women's Champions Cup: Midnight blue, radiant gold & magenta
    "fifa-womens-champions-cup": CompetitionTheme(
        competition_id="fifa-womens-champions-cup",
        name="FIFA Women's Champions Cup",
        background_top=(14, 12, 34),
        background_bottom=(24, 10, 28),
        primary=(235, 180, 50),
        secondary=(225, 40, 130),
        highlight=(255, 230, 175),
        text_primary=(255, 255, 255),
        text_secondary=(235, 220, 240),
        panel_color=(22, 18, 40, 225),
        panel_border=(235, 180, 50, 180),
        pattern="champions_stars",
        center_style="champions_divider",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # Taça de Portugal: Portuguese crimson & emerald, trophy gold accents
    "taca-de-portugal": CompetitionTheme(
        competition_id="taca-de-portugal",
        name="Taça de Portugal",
        background_top=(20, 10, 18),
        background_bottom=(8, 22, 16),
        primary=(220, 25, 45),
        secondary=(0, 150, 90),
        highlight=(255, 215, 70),
        text_primary=(255, 255, 255),
        text_secondary=(235, 220, 220),
        panel_color=(24, 16, 22, 225),
        panel_border=(255, 215, 70, 180),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # ASEAN Club Championship: Tropical indigo & Shopee ember orange, trophy gold
    "asean-club-championship": CompetitionTheme(
        competition_id="asean-club-championship",
        name="ASEAN Club Championship",
        background_top=(18, 14, 34),
        background_bottom=(24, 10, 14),
        primary=(245, 85, 35),
        secondary=(0, 175, 195),
        highlight=(255, 215, 75),
        text_primary=(255, 255, 255),
        text_secondary=(240, 225, 215),
        panel_color=(26, 20, 36, 225),
        panel_border=(245, 85, 35, 185),
        pattern="worldcup_global_arcs",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # Eurojackpot KNVB Beker: Dutch royal navy & vibrant Oranje, trophy gold
    "eurojackpot-knvb-beker": CompetitionTheme(
        competition_id="eurojackpot-knvb-beker",
        name="Eurojackpot KNVB Beker",
        background_top=(12, 18, 34),
        background_bottom=(22, 12, 8),
        primary=(255, 115, 15),
        secondary=(255, 205, 45),
        highlight=(255, 255, 255),
        text_primary=(255, 255, 255),
        text_secondary=(245, 225, 205),
        panel_color=(18, 22, 38, 225),
        panel_border=(255, 115, 15, 185),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # Coupe de France: Tricolor midnight blue, French crimson & silver-gold
    "coupe-de-france": CompetitionTheme(
        competition_id="coupe-de-france",
        name="Coupe de France",
        background_top=(12, 18, 42),
        background_bottom=(24, 10, 20),
        primary=(0, 85, 215),
        secondary=(225, 30, 55),
        highlight=(245, 215, 120),
        text_primary=(255, 255, 255),
        text_secondary=(225, 232, 248),
        panel_color=(18, 24, 46, 225),
        panel_border=(0, 115, 235, 185),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # Dutch Eerste Divisie (Keuken Kampioen Divisie): Royal slate blue & Oranje
    "eerste-divisie": CompetitionTheme(
        competition_id="eerste-divisie",
        name="Eerste Divisie",
        background_top=(12, 18, 34),
        background_bottom=(18, 12, 10),
        primary=(245, 120, 20),
        secondary=(0, 165, 225),
        highlight=(255, 215, 90),
        text_primary=(255, 255, 255),
        text_secondary=(240, 225, 210),
        panel_color=(18, 22, 38, 225),
        panel_border=(245, 120, 20, 180),
        pattern="pl_modern_light_trails",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="modern_frame"
    ),

    # Egyptian Premier League: Pharaonic gold, deep Nile teal & scarlet crimson
    "egyptian-premier-league": CompetitionTheme(
        competition_id="egyptian-premier-league",
        name="Egyptian Premier League",
        background_top=(20, 14, 14),
        background_bottom=(8, 20, 22),
        primary=(235, 180, 45),
        secondary=(195, 25, 45),
        highlight=(255, 235, 165),
        text_primary=(255, 255, 255),
        text_secondary=(240, 225, 200),
        panel_color=(24, 18, 20, 225),
        panel_border=(235, 180, 45, 185),
        pattern="laliga_radial_spectrum",
        center_style="nations_league_vs",
        font_family="montserrat",
        crest_container_style="halo"
    ),

    # 56. Neutral / Unknown Fallback: Sleek graphite/slate, ice-blue/platinum accents
    "neutral-fallback": CompetitionTheme(
        competition_id="neutral-fallback",
        name="Football Fixture",
        background_top=(14, 18, 26),
        background_bottom=(8, 10, 16),
        primary=(50, 130, 240),
        secondary=(80, 95, 120),
        highlight=(210, 225, 250),
        text_primary=(255, 255, 255),
        text_secondary=(185, 200, 220),
        panel_color=(20, 26, 38, 225),
        panel_border=(60, 90, 140, 175),
        pattern="neutral_sleek_graphite",
        center_style="neutral_minimal_divider",
        font_family="inter",
        crest_container_style="glass_plate"
    )
}


def get_competition_theme(competition_id: Optional[str]) -> CompetitionTheme:
    """
    Resolves the CompetitionTheme for a given competition ID.
    Falls back to a polished neutral fallback theme if unknown.
    """
    if not competition_id:
        return THEMES_REGISTRY["neutral-fallback"]

    clean_id = competition_id.strip().lower()
    return THEMES_REGISTRY.get(clean_id, THEMES_REGISTRY["neutral-fallback"])
