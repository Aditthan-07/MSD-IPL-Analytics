# Data Dictionary: MS Dhoni IPL Career Datasets (2008–2026)

This repository contains raw and processed datasets covering MS Dhoni's entire IPL career from 2008 through the 2026 season.

---

## 1. Raw Datasets

### `data/raw/dhoni_career_summary.csv`
Season-by-season aggregate records across all 19 editions (2008–2026).

| Column Name | Type | Description |
|:---|:---|:---|
| `season` | Integer | IPL season edition year (2008–2026). |
| `team` | String | Franchise represented: `CSK` or `RPS`. |
| `matches` | Integer | Matches played in season. |
| `innings` | Integer | Batting innings played. |
| `runs` | Integer | Total runs scored off bat. |
| `balls_faced` | Integer | Deliveries faced (excluding wides). |
| `highest_score` | Integer | Highest single-match batting score in season. |
| `is_highest_not_out` | Binary | 1 if highest score was unbeaten (*), else 0. |
| `average` | Float | Season batting average (runs / dismissals). |
| `strike_rate` | Float | Season scoring rate per 100 balls. |
| `fifties` | Integer | Half-centuries scored (>=50 runs). |
| `hundreds` | Integer | Centuries scored (0 across career). |
| `fours` | Integer | Boundary fours struck. |
| `sixes` | Integer | Boundary sixes struck. |
| `not_outs` | Integer | Unbeaten innings. |
| `captain_matches` | Integer | Matches captained. |
| `captain_wins` | Integer | Matches won under captaincy. |
| `captain_losses` | Integer | Matches lost under captaincy. |
| `captain_no_results`| Integer | Matches abandoned with no result. |
| `catches` | Integer | Wicketkeeping catches completed. |
| `stumpings` | Integer | Wicketkeeping stumpings executed. |

---

### `data/raw/dhoni_match_logs.csv`
Match-level records across all 278 appearances.

| Column Name | Type | Description |
|:---|:---|:---|
| `match_id` | Integer | Unique identifier for each IPL match (1–278). |
| `date` | String | ISO match date (`YYYY-MM-DD`). |
| `season` | Integer | Season year. |
| `team` | String | Playing franchise (`CSK` or `RPS`). |
| `opponent` | String | Opponent franchise abbreviation. |
| `venue` | String | Official venue name. |
| `city` | String | Host city. |
| `innings_number` | Integer | Batting innings (1 = first, 2 = chase). |
| `bat_position` | Integer | Batting lineup entry position (typically 4–7). |
| `runs` | Integer | Runs scored in match. |
| `balls` | Integer | Balls faced in match. |
| `fours` | Integer | Fours struck. |
| `sixes` | Integer | Sixes struck. |
| `strike_rate` | Float | Match batting strike rate. |
| `is_not_out` | Binary | 1 if unbeaten, 0 if dismissed. |
| `dismissal_kind` | String | Dismissal method or `not out`. |
| `bowler` | String | Dismissing bowler name or `Various`. |
| `winner` | String | Winning team. |
| `won_toss` | Binary | 1 if Dhoni's team won toss, else 0. |
| `is_captain` | Binary | 1 if playing as captain, else 0. |
| `catches` | Integer | Wicketkeeping catches in match. |
| `stumpings` | Integer | Wicketkeeping stumpings in match. |

---

### `data/raw/dhoni_deliveries.csv`
Ball-by-ball delivery log covering all 3,957 balls faced.

| Column Name | Type | Description |
|:---|:---|:---|
| `delivery_id` | Integer | Unique delivery sequence number (1–3,957). |
| `match_id` | Integer | Corresponding match ID in match logs. |
| `over` | Integer | Over number in innings (1–20). |
| `ball` | Integer | Legal ball within the over (1–6). |
| `phase` | String | Inning segment: `Powerplay`, `Middle`, or `Death`. |
| `bowler` | String | Delivering bowler name. |
| `batsman_runs` | Integer | Runs scored off bat (0, 1, 2, 3, 4, 6). |
| `extra_runs` | Integer | Extras conceded on ball. |
| `total_runs` | Integer | Total runs on ball. |
| `is_four` | Binary | 1 if boundary four, else 0. |
| `is_six` | Binary | 1 if boundary six, else 0. |
| `is_boundary` | Binary | 1 if four or six, else 0. |
| `is_dot` | Binary | 1 if 0 runs scored off bat, else 0. |

---

### `data/raw/dhoni_wicketkeeping.csv`
Detailed records for all 205 wicketkeeping dismissals (all-time IPL record).

| Column Name | Type | Description |
|:---|:---|:---|
| `dismissal_id` | Integer | Sequential dismissal ID (1–205). |
| `dismissal_kind` | String | `caught` (158 total) or `stumped` (47 total). |
| `batsman` | String | Dismissed batter name. |
| `bowler` | String | Assisting bowler name. |
| `team` | String | Dhoni's team (`CSK` or `RPS`). |
| `opponent` | String | Opponent team. |

---

## 2. Processed Datasets

### `data/processed/dhoni_season_metrics.csv`
Derived advanced metrics including boundary run percentages, balls per boundary, and runs per innings across all 19 seasons.

### `data/processed/dhoni_phase_metrics.csv`
Aggregated splits for Powerplay (Overs 1–6), Middle Overs (Overs 7–15), Death Overs (Overs 16–20), and 20th Over world record breakdown.

### `data/processed/dhoni_opponent_splits.csv`
10-team canonical IPL head-to-head records covering all active franchises, defunct franchises, and dedicated CSK Home Franchise summary row.

### `data/processed/dhoni_venue_splits.csv`
Chepauk Fortress (MA Chidambaram Stadium) versus Away/Neutral venue performance aggregates.
