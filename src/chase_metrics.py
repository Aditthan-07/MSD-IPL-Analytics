"""
Chase metrics module.
Analyzes 1st vs 2nd innings splits, successful run-chase averages, and unbeaten finishes.
"""

import pandas as pd
from .loader import load_match_logs

def get_innings_splits() -> dict:
    df = load_match_logs()
    batted = df[df["balls"] > 0]
    
    first = batted[batted["innings_number"] == 1]
    second = batted[batted["innings_number"] == 2]
    
    r1 = int(first["runs"].sum())
    b1 = int(first["balls"].sum())
    no1 = int(first["is_not_out"].sum())
    outs1 = len(first) - no1
    avg1 = round(r1 / outs1, 2) if outs1 > 0 else 0.0
    sr1 = round(r1 / b1 * 100, 2) if b1 > 0 else 0.0
    
    r2 = int(second["runs"].sum())
    b2 = int(second["balls"].sum())
    no2 = int(second["is_not_out"].sum())
    outs2 = len(second) - no2
    avg2 = round(r2 / outs2, 2) if outs2 > 0 else 0.0
    sr2 = round(r2 / b2 * 100, 2) if b2 > 0 else 0.0
    
    return {
        "first_innings": {
            "innings": len(first),
            "runs": r1,
            "balls": b1,
            "average": avg1,
            "strike_rate": sr1,
            "not_outs": no1
        },
        "chasing": {
            "innings": len(second),
            "runs": r2,
            "balls": b2,
            "average": avg2,
            "strike_rate": sr2,
            "not_outs": no2
        }
    }

def get_chase_outcomes() -> dict:
    df = load_match_logs()
    batted_chases = df[(df["balls"] > 0) & (df["innings_number"] == 2)]
    successful = batted_chases[batted_chases["winner"] == batted_chases["team"]]
    
    r_succ = int(successful["runs"].sum())
    b_succ = int(successful["balls"].sum())
    no_succ = int(successful["is_not_out"].sum())
    outs_succ = len(successful) - no_succ
    avg_succ = round(r_succ / outs_succ, 2) if outs_succ > 0 else 0.0
    sr_succ = round(r_succ / b_succ * 100, 2) if b_succ > 0 else 0.0
    
    return {
        "successful_chases_innings": len(successful),
        "successful_runs": r_succ,
        "successful_not_outs": no_succ,
        "successful_average": avg_succ,
        "successful_strike_rate": sr_succ
    }
