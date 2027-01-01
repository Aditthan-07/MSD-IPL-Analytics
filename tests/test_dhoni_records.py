"""
Comprehensive pytest test suite for MS Dhoni official IPL records and invariants (2008-2026).
"""

import pytest
import sys
import os

# Ensure src can be imported
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.validators import validate_all_records
from src.career_evolution import compute_career_aggregates, get_franchise_splits
from src.opponent_metrics import get_10_team_splits, get_csk_franchise_summary
from src.phase_metrics import get_phase_splits, get_20th_over_records, get_over_by_over_metrics
from src.chase_metrics import get_innings_splits, get_chase_outcomes
from src.captaincy import get_captaincy_records, get_trophy_breakdown
from src.wicketkeeping import get_wicketkeeping_totals
from src.loader import load_match_logs, load_deliveries

def test_complete_career_validator():
    """Verify master validator returns True for all invariants."""
    assert validate_all_records() is True

def test_career_batting_totals():
    """Test official aggregate batting statistics."""
    stats = compute_career_aggregates()
    assert stats["matches"] == 278
    assert stats["innings"] == 242
    assert stats["runs"] == 5439
    assert stats["average"] == 38.30
    assert stats["strike_rate"] == 137.45
    assert stats["highest_score"] == "84*"
    assert stats["fifties"] == 24
    assert stats["hundreds"] == 0
    assert stats["fours"] == 375
    assert stats["sixes"] == 264
    assert stats["not_outs"] == 100

def test_franchise_splits():
    """Test CSK and RPS tenure splits."""
    splits = get_franchise_splits()
    assert splits["CSK"]["matches"] == 248
    assert splits["CSK"]["runs"] == 4865
    assert splits["RPS"]["matches"] == 30
    assert splits["RPS"]["runs"] == 574
    assert splits["CSK"]["matches"] + splits["RPS"]["matches"] == 278
    assert splits["CSK"]["runs"] + splits["RPS"]["runs"] == 5439

def test_against_csk_zero_matches():
    """Verify strictly 0 matches played against CSK."""
    csk_sum = get_csk_franchise_summary()
    assert csk_sum["matches_against_csk"] == 0
    assert csk_sum["runs_against_csk"] == 0
    
    logs = load_match_logs()
    assert len(logs[logs["opponent"] == "CSK"]) == 0

def test_ten_team_coverage():
    """Verify 10 canonical teams are represented."""
    opp_df = get_10_team_splits()
    expected_teams = {"MI", "RCB", "KKR", "SRH", "RR", "DC", "PBKS", "GT", "LSG", "CSK"}
    found_teams = set(opp_df["opponent"].unique())
    assert expected_teams.issubset(found_teams)
    
    # Verify opponent runs sum to career total
    assert opp_df["runs"].sum() == 5439
    assert opp_df["matches"].sum() == 278

def test_twentieth_over_record():
    """Verify all-time 20th-over IPL record."""
    over20 = get_20th_over_records()
    assert over20["runs"] == 844
    assert over20["balls"] == 347
    assert over20["strike_rate"] == 243.23
    assert over20["sixes"] == 72
    assert over20["all_time_rank"] == 1

def test_captaincy_record():
    """Verify captaincy win rates and playoff metrics."""
    cap = get_captaincy_records()
    assert cap["captain_matches"] == 235
    assert cap["wins"] == 136
    assert cap["losses"] == 97
    assert cap["no_results"] == 2
    assert cap["win_rate_pct"] == 57.87
    assert cap["titles"] == 5
    assert cap["finals_played"] == 11
    
    trophies = get_trophy_breakdown()
    assert len(trophies) == 5

def test_wicketkeeping_record():
    """Verify all-time wicketkeeping dismissal records."""
    wk = get_wicketkeeping_totals()
    assert wk["total_dismissals"] == 205
    assert wk["catches"] == 158
    assert wk["stumpings"] == 47
    assert wk["all_time_rank"] == 1

def test_ball_by_ball_consistency():
    """Verify delivery level consistency with career aggregates."""
    deliv = load_deliveries()
    assert len(deliv) == 3957
    assert deliv["batsman_runs"].sum() == 5439
    assert deliv["is_four"].sum() == 375
    assert deliv["is_six"].sum() == 264


def test_innings_splits_and_successful_chases_consistency():
    """Verify innings splits and successful chase invariants."""
    logs = load_match_logs()
    batted = logs[(logs["balls"] > 0) & (logs["innings_number"].isin([1, 2]))]
    splits = get_innings_splits()
    first = splits["first_innings"]
    chasing = splits["chasing"]
    outcomes = get_chase_outcomes()

    assert first["innings"] + chasing["innings"] == len(batted)
    assert first["runs"] + chasing["runs"] == int(batted["runs"].sum())
    assert first["balls"] + chasing["balls"] == int(batted["balls"].sum())
    assert outcomes["successful_chases_innings"] <= chasing["innings"]
    assert outcomes["successful_runs"] <= chasing["runs"]
