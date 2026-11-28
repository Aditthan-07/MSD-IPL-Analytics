"""
Strict statistical validator module.
Verifies all official MS Dhoni career metrics (2008-2026).
"""

from .career_evolution import compute_career_aggregates, get_franchise_splits
from .phase_metrics import get_20th_over_records
from .captaincy import get_captaincy_records
from .wicketkeeping import get_wicketkeeping_totals
from .opponent_metrics import get_csk_franchise_summary, get_10_team_splits
from .loader import load_match_logs

def validate_all_records() -> bool:
    """Validates all career records against official IPL benchmarks."""
    batting = compute_career_aggregates()
    assert batting["matches"] == 278, f"Matches mismatch: {batting['matches']} != 278"
    assert batting["innings"] == 242, f"Innings mismatch: {batting['innings']} != 242"
    assert batting["runs"] == 5439, f"Runs mismatch: {batting['runs']} != 5439"
    assert batting["average"] == 38.30, f"Average mismatch: {batting['average']} != 38.30"
    assert batting["strike_rate"] == 137.45, f"SR mismatch: {batting['strike_rate']} != 137.45"
    assert batting["fifties"] == 24, f"Fifties mismatch: {batting['fifties']} != 24"
    assert batting["hundreds"] == 0, f"Hundreds mismatch: {batting['hundreds']} != 0"
    assert batting["fours"] == 375, f"Fours mismatch: {batting['fours']} != 375"
    assert batting["sixes"] == 264, f"Sixes mismatch: {batting['sixes']} != 264"
    assert batting["not_outs"] == 100, f"Not outs mismatch: {batting['not_outs']} != 100"
    
    franchise = get_franchise_splits()
    assert franchise["CSK"]["matches"] == 248, f"CSK matches mismatch: {franchise['CSK']['matches']} != 248"
    assert franchise["CSK"]["runs"] == 4865, f"CSK runs mismatch: {franchise['CSK']['runs']} != 4865"
    assert franchise["RPS"]["matches"] == 30, f"RPS matches mismatch: {franchise['RPS']['matches']} != 30"
    assert franchise["RPS"]["runs"] == 574, f"RPS runs mismatch: {franchise['RPS']['runs']} != 574"
    
    csk_summary = get_csk_franchise_summary()
    assert csk_summary["matches_against_csk"] == 0, "Matches against CSK must be strictly 0"
    assert csk_summary["runs_against_csk"] == 0, "Runs against CSK must be strictly 0"
    
    death20 = get_20th_over_records()
    assert death20["runs"] == 844, f"20th over runs mismatch: {death20['runs']} != 844"
    assert death20["balls"] == 347, f"20th over balls mismatch: {death20['balls']} != 347"
    assert death20["strike_rate"] == 243.23, f"20th over SR mismatch: {death20['strike_rate']} != 243.23"
    assert death20["sixes"] == 72, f"20th over sixes mismatch: {death20['sixes']} != 72"
    
    cap = get_captaincy_records()
    assert cap["captain_matches"] == 235, f"Captain matches mismatch: {cap['captain_matches']} != 235"
    assert cap["wins"] == 136, f"Captain wins mismatch: {cap['wins']} != 136"
    assert cap["losses"] == 97, f"Captain losses mismatch: {cap['losses']} != 97"
    assert cap["no_results"] == 2, f"Captain NR mismatch: {cap['no_results']} != 2"
    assert cap["win_rate_pct"] == 57.87, f"Win rate mismatch: {cap['win_rate_pct']} != 57.87"
    assert cap["titles"] == 5, f"Titles mismatch: {cap['titles']} != 5"
    assert cap["finals_played"] == 11, f"Finals mismatch: {cap['finals_played']} != 11"
    
    wk = get_wicketkeeping_totals()
    assert wk["total_dismissals"] == 205, f"Dismissals mismatch: {wk['total_dismissals']} != 205"
    assert wk["catches"] == 158, f"Catches mismatch: {wk['catches']} != 158"
    assert wk["stumpings"] == 47, f"Stumpings mismatch: {wk['stumpings']} != 47"
    
    return True
