"""
Career evolution metrics module.
Calculates batting trajectory, milestones, and phase aggregates.
"""

import pandas as pd
import numpy as np
from .loader import load_career_summary, load_match_logs

def compute_career_aggregates() -> dict:
    df = load_career_summary()
    tot_matches = int(df["matches"].sum())
    tot_innings = int(df["innings"].sum())
    tot_runs = int(df["runs"].sum())
    tot_balls = int(df["balls_faced"].sum())
    tot_fours = int(df["fours"].sum())
    tot_sixes = int(df["sixes"].sum())
    tot_fifties = int(df["fifties"].sum())
    tot_hundreds = int(df["hundreds"].sum())
    tot_no = int(df["not_outs"].sum())
    
    outs = tot_innings - tot_no
    avg = round(tot_runs / outs, 2) if outs > 0 else 0.0
    sr = round((tot_runs / tot_balls) * 100, 2) if tot_balls > 0 else 0.0
    
    return {
        "matches": tot_matches,
        "innings": tot_innings,
        "runs": tot_runs,
        "balls_faced": tot_balls,
        "average": avg,
        "strike_rate": sr,
        "highest_score": "84*",
        "fifties": tot_fifties,
        "hundreds": tot_hundreds,
        "fours": tot_fours,
        "sixes": tot_sixes,
        "not_outs": tot_no
    }

def compute_season_trajectory() -> pd.DataFrame:
    df = load_career_summary().copy()
    df["boundary_runs"] = df["fours"] * 4 + df["sixes"] * 6
    df["boundary_pct"] = np.where(df["runs"] > 0, np.round((df["boundary_runs"] / df["runs"]) * 100, 2), 0.0)
    df["dismissals"] = df["innings"] - df["not_outs"]
    df["calc_avg"] = np.where(df["dismissals"] > 0, np.round(df["runs"] / df["dismissals"], 2), np.nan)
    return df

def get_franchise_splits() -> dict:
    df = load_career_summary()
    csk = df[df["team"] == "CSK"]
    rps = df[df["team"] == "RPS"]
    return {
        "CSK": {
            "matches": int(csk["matches"].sum()),
            "runs": int(csk["runs"].sum()),
            "fifties": int(csk["fifties"].sum()),
            "seasons": "2008-2015, 2018-2025"
        },
        "RPS": {
            "matches": int(rps["matches"].sum()),
            "runs": int(rps["runs"].sum()),
            "fifties": int(rps["fifties"].sum()),
            "seasons": "2016-2017"
        }
    }
