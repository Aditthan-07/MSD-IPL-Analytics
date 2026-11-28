"""
Franchise mapping module.
Normalizes historical, renamed, and defunct franchises into canonical active entities.
"""

CURRENT_IPL_TEAMS = [
    "MI", "RCB", "KKR", "SRH", "RR", "DC", "PBKS", "GT", "LSG", "CSK"
]

TEAM_NAME_MAP = {
    # Delhi
    "Delhi Daredevils": "DC",
    "Delhi Capitals": "DC",
    "DD": "DC",
    "DC": "DC",
    # Punjab
    "Kings XI Punjab": "PBKS",
    "Punjab Kings": "PBKS",
    "KXIP": "PBKS",
    "PBKS": "PBKS",
    # Hyderabad
    "Deccan Chargers": "SRH",
    "Sunrisers Hyderabad": "SRH",
    "DCG": "SRH",
    "SRH": "SRH",
    # Bangalore
    "Royal Challengers Bangalore": "RCB",
    "Royal Challengers Bengaluru": "RCB",
    "RCB": "RCB",
    # Kolkata
    "Kolkata Knight Riders": "KKR",
    "KKR": "KKR",
    # Mumbai
    "Mumbai Indians": "MI",
    "MI": "MI",
    # Rajasthan
    "Rajasthan Royals": "RR",
    "RR": "RR",
    # Gujarat
    "Gujarat Titans": "GT",
    "GT": "GT",
    # Lucknow
    "Lucknow Super Giants": "LSG",
    "LSG": "LSG",
    # Chennai
    "Chennai Super Kings": "CSK",
    "CSK": "CSK",
    # Defunct
    "Pune Warriors": "PWI",
    "Pune Warriors India": "PWI",
    "PWI": "PWI",
    "Kochi Tuskers Kerala": "KTK",
    "KTK": "KTK",
    "Gujarat Lions": "GL",
    "GL": "GL",
    "Rising Pune Supergiant": "RPS",
    "Rising Pune Supergiants": "RPS",
    "RPS": "RPS"
}

def normalize_team(name: str) -> str:
    """Normalizes any historical franchise name to its standard abbreviation."""
    if not isinstance(name, str):
        return "UNKNOWN"
    clean = name.strip()
    return TEAM_NAME_MAP.get(clean, clean)

def is_active_team(abbr: str) -> bool:
    """Checks if franchise is among current 10 active teams."""
    return abbr in CURRENT_IPL_TEAMS
