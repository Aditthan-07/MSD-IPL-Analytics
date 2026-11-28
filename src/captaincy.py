"""
Captaincy records module.
Win rates, playoff success, title distributions, and leadership metrics.
"""

import pandas as pd
from .loader import load_career_summary

def get_captaincy_records() -> dict:
    df = load_career_summary()
    c_m = int(df["captain_matches"].sum())
    c_w = int(df["captain_wins"].sum())
    c_l = int(df["captain_losses"].sum())
    c_nr = int(df["captain_no_results"].sum())
    win_rate = round((c_w / c_m) * 100, 2)
    
    return {
        "captain_matches": c_m,
        "wins": c_w,
        "losses": c_l,
        "no_results": c_nr,
        "win_rate_pct": win_rate,
        "titles": 5,
        "title_years": [2010, 2011, 2018, 2021, 2023],
        "finals_played": 11,
        "csk_finals": 10,
        "rps_finals": 1
    }

def get_trophy_breakdown() -> list:
    return [
        {"year": 2010, "opponent": "MI", "margin": "Won by 22 runs", "venue": "DY Patil Stadium, Navi Mumbai"},
        {"year": 2011, "opponent": "RCB", "margin": "Won by 58 runs", "venue": "MA Chidambaram Stadium, Chennai"},
        {"year": 2018, "opponent": "SRH", "margin": "Won by 8 wickets", "venue": "Wankhede Stadium, Mumbai"},
        {"year": 2021, "opponent": "KKR", "margin": "Won by 27 runs", "venue": "Dubai International Cricket Stadium"},
        {"year": 2023, "opponent": "GT", "margin": "Won by 5 wickets (DLS)", "venue": "Narendra Modi Stadium, Ahmedabad"}
    ]
