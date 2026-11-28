"""
Bowler head-to-head matchups module.
"""

import pandas as pd
from .loader import load_deliveries

def get_bowler_matchups() -> pd.DataFrame:
    df = load_deliveries()
    grouped = df.groupby("bowler").agg(
        balls=("delivery_id", "count"),
        runs=("batsman_runs", "sum"),
        fours=("is_four", "sum"),
        sixes=("is_six", "sum"),
        dots=("is_dot", "sum")
    ).reset_index()
    grouped["strike_rate"] = (grouped["runs"] / grouped["balls"] * 100).round(2)
    grouped = grouped[grouped["balls"] >= 20].sort_values(by="runs", ascending=False)
    return grouped
