"""
MSD-IPL-Analytics: Quantitative analysis of MS Dhoni's complete IPL career (2008-2026).
Covers ball-by-ball delivery analysis, death-over records, 10-team franchise splits,
captaincy records, and wicketkeeping milestones.
"""

__version__ = "1.0.0"
__author__ = "Aditthan-07"

from .viz_theme import set_style, CSK_NAVY, CSK_GOLD, CSK_BLUE, save_figure
from .loader import (
    load_career_summary,
    load_match_logs,
    load_deliveries,
    load_wicketkeeping,
    load_season_metrics,
    load_phase_metrics,
    load_opponent_splits,
    load_venue_splits
)
from .team_mapper import normalize_team, CURRENT_IPL_TEAMS
from .career_evolution import compute_career_aggregates, compute_season_trajectory
from .opponent_metrics import get_10_team_splits, get_csk_franchise_summary
from .phase_metrics import get_phase_splits, get_20th_over_records
from .chase_metrics import get_innings_splits, get_chase_outcomes
from .captaincy import get_captaincy_records, get_trophy_breakdown
from .wicketkeeping import get_wicketkeeping_totals, get_dismissal_types
from .matchups import get_bowler_matchups
from .validators import validate_all_records
