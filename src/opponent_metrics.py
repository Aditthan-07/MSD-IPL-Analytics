"""
Opponent metrics module with 10-team canonical IPL splits.
"""

import pandas as pd
from .loader import load_opponent_splits

def get_10_team_splits() -> pd.DataFrame:
    return load_opponent_splits()

def get_active_opponent_splits() -> pd.DataFrame:
    df = load_opponent_splits()
    return df[df["status"] == "Active Opponent"].copy()

def get_csk_franchise_summary() -> dict:
    df = load_opponent_splits()
    row = df[df["opponent"] == "CSK"].iloc[0]
    return {
        "matches_against_csk": int(row["matches"]),
        "innings_against_csk": int(row["innings"]),
        "runs_against_csk": int(row["runs"]),
        "context": "CSK was suspended during Dhoni's 2016-2017 RPS tenure. Never played against CSK.",
        "matches_for_csk": 248,
        "runs_for_csk": 4865
    }

def get_top_opponents(metric: str = "runs", n: int = 5) -> pd.DataFrame:
    df = get_active_opponent_splits()
    return df.sort_values(by=metric, ascending=False).head(n)
