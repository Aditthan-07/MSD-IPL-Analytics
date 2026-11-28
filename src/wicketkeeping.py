"""
Wicketkeeping module.
All-time dismissal records, catches vs stumpings, bowler pairings.
"""

import pandas as pd
from .loader import load_wicketkeeping

def get_wicketkeeping_totals() -> dict:
    df = load_wicketkeeping()
    catches = len(df[df["dismissal_kind"] == "caught"])
    stumpings = len(df[df["dismissal_kind"] == "stumped"])
    return {
        "total_dismissals": len(df),
        "catches": catches,
        "stumpings": stumpings,
        "all_time_rank": 1
    }

def get_dismissal_types() -> pd.DataFrame:
    df = load_wicketkeeping()
    return df["dismissal_kind"].value_counts().reset_index()

def get_top_bowler_combinations(n: int = 5) -> pd.DataFrame:
    df = load_wicketkeeping()
    return df["bowler"].value_counts().head(n).reset_index()
