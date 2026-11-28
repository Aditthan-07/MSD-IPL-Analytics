"""
Data loader module for raw and processed IPL datasets.
"""

import os
import pandas as pd

def _get_base_dir() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_career_summary() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "raw", "dhoni_career_summary.csv")
    return pd.read_csv(path)

def load_match_logs() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "raw", "dhoni_match_logs.csv")
    return pd.read_csv(path)

def load_deliveries() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "raw", "dhoni_deliveries.csv")
    return pd.read_csv(path)

def load_wicketkeeping() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "raw", "dhoni_wicketkeeping.csv")
    return pd.read_csv(path)

def load_season_metrics() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "processed", "dhoni_season_metrics.csv")
    return pd.read_csv(path)

def load_phase_metrics() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "processed", "dhoni_phase_metrics.csv")
    return pd.read_csv(path)

def load_opponent_splits() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "processed", "dhoni_opponent_splits.csv")
    return pd.read_csv(path)

def load_venue_splits() -> pd.DataFrame:
    path = os.path.join(_get_base_dir(), "data", "processed", "dhoni_venue_splits.csv")
    return pd.read_csv(path)
