"""
Phase metrics module: Powerplay, Middle, Death overs and 20th-over records.
"""

import pandas as pd
from .loader import load_deliveries, load_phase_metrics

def get_phase_splits() -> pd.DataFrame:
    return load_phase_metrics()

def get_over_by_over_metrics() -> pd.DataFrame:
    df = load_deliveries()
    grouped = df.groupby("over").agg(
        balls=("delivery_id", "count"),
        runs=("batsman_runs", "sum"),
        fours=("is_four", "sum"),
        sixes=("is_six", "sum"),
        dots=("is_dot", "sum")
    ).reset_index()
    grouped["strike_rate"] = (grouped["runs"] / grouped["balls"] * 100).round(2)
    grouped["boundary_pct"] = ((grouped["fours"] * 4 + grouped["sixes"] * 6) / grouped["runs"] * 100).round(2)
    return grouped

def get_20th_over_records() -> dict:
    df = load_deliveries()
    over20 = df[df["over"] == 20]
    runs = int(over20["batsman_runs"].sum())
    balls = int(len(over20))
    sixes = int(over20["is_six"].sum())
    fours = int(over20["is_four"].sum())
    sr = round((runs / balls) * 100, 2)
    return {
        "runs": runs,
        "balls": balls,
        "strike_rate": sr,
        "sixes": sixes,
        "fours": fours,
        "all_time_rank": 1
    }
