"""
Chase metrics module.
Analyzes 1st vs 2nd innings splits, successful run-chase averages, and unbeaten finishes.
"""

import pandas as pd
from .loader import load_match_logs

def _summarize_batting_slice(slice_df: pd.DataFrame) -> tuple[int, int, int, float, float]:
    """Compute (innings_count, runs, balls, not_outs, average, strike_rate) for a match slice."""
    runs = int(slice_df["runs"].sum())
    balls = int(slice_df["balls"].sum())
    not_outs = int(slice_df["is_not_out"].sum())
    outs = len(slice_df) - not_outs
    avg = round(runs / outs, 2) if outs > 0 else 0.0
    sr = round(runs / balls * 100, 2) if balls > 0 else 0.0
    return runs, balls, not_outs, avg, sr


def get_innings_splits() -> dict:
    df = load_match_logs()
    batted = df[df["balls"] > 0]

    first = batted[batted["innings_number"] == 1]
    second = batted[batted["innings_number"] == 2]

    r1, b1, no1, avg1, sr1 = _summarize_batting_slice(first)
    r2, b2, no2, avg2, sr2 = _summarize_batting_slice(second)

    return {
        "first_innings": {
            "innings": len(first),
            "runs": r1,
            "balls": b1,
            "average": avg1,
            "strike_rate": sr1,
            "not_outs": no1,
        },
        "chasing": {
            "innings": len(second),
            "runs": r2,
            "balls": b2,
            "average": avg2,
            "strike_rate": sr2,
            "not_outs": no2,
        },
    }


def get_chase_outcomes() -> dict:
    df = load_match_logs()
    batted_chases = df[(df["balls"] > 0) & (df["innings_number"] == 2)]
    successful = batted_chases[batted_chases["winner"] == batted_chases["team"]]

    r_succ, _, no_succ, avg_succ, sr_succ = _summarize_batting_slice(successful)

    return {
        "successful_chases_innings": len(successful),
        "successful_runs": r_succ,
        "successful_not_outs": no_succ,
        "successful_average": avg_succ,
        "successful_strike_rate": sr_succ,
    }
