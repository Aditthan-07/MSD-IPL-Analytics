# MS Dhoni IPL Career Analytics (2008–2026)

[![CI](https://github.com/Aditthan-07/MSD-IPL-Analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/Aditthan-07/MSD-IPL-Analytics/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A quantitative data analytics repository and Jupyter research suite analyzing Mahendra Singh Dhoni's complete 19-season Indian Premier League career (2008–2026). The project features ball-by-ball delivery tracking, phase transitions, 10-team franchise splits, 20th-over records, captaincy outcomes, wicketkeeping benchmarks, and his November 17, 2026 retirement transition to Chennai Super Kings Team Mentor.

![MS Dhoni Career Dashboard](assets/charts/msd_career_dashboard.png)

---

## Executive Career Summary (2008–2026)

| Metric | Official Career Total | Notes & Context |
|:---|:---|:---|
| **Matches** | **278** | 248 for CSK, 30 for RPS (2016–2017) |
| **Innings** | **242** | 36 matches without batting |
| **Runs** | **5,439** | 4,865 for CSK, 574 for RPS |
| **Balls Faced** | **3,957** | Career strike rate calculation baseline |
| **Batting Average** | **38.30** | 5,439 runs / 142 dismissals (100 not outs) |
| **Strike Rate** | **137.45** | 137.45 runs per 100 legal deliveries |
| **Highest Score** | **84\*** | vs Royal Challengers Bangalore, M. Chinnaswamy (2019) |
| **Fifties / Hundreds** | **24 / 0** | 24 half-centuries, 0 hundreds |
| **Boundary Fours** | **375** | 1,500 boundary runs |
| **Boundary Sixes** | **264** | 1,584 boundary runs |
| **Not Outs** | **100** | 41.3% innings unbeaten rate |
| **20th Over Runs** | **844** | All-time IPL record (347 balls, 243.23 SR, 72 sixes) |
| **Captaincy Matches** | **235** | 136 Wins, 97 Losses, 2 No Results (57.87% win rate) |
| **IPL Championships** | **5** | 2010, 2011, 2018, 2021, 2023 |
| **IPL Finals Played** | **11** | 10 with CSK, 1 with RPS (2017) |
| **Wicketkeeping Dismissals**| **205** | 158 Catches, 47 Stumpings (All-time IPL record) |
| **Matches vs CSK** | **0** | Strictly 0 matches (CSK suspended during RPS tenure) |

---

## Notebook Index & Research Suite

The analysis is organized into 7 sequential, executed Jupyter notebooks with rendered inline figures and outputs:

| Notebook | Focus & Tactical Phase | Key Metric / Benchmark | Visual Output |
|:---|:---|:---|:---|
| [`01_the_blueprint.ipynb`](notebooks/01_the_blueprint.ipynb) | Career baseline architecture & franchise splits | 278 Matches, 5,439 Runs, 100 Not Outs | [`01_career_overview.png`](assets/charts/01_career_overview.png) |
| [`02_untold_era_08_to_26.ipynb`](notebooks/02_untold_era_08_to_26.ipynb) | 19-season trajectory & 2024 cameo renaissance | Peak Avg 83.20 (2019), Peak SR 220.55 (2024) | [`02_season_trajectory.png`](assets/charts/02_season_trajectory.png) |
| [`03_all_ten_kingdoms.ipynb`](notebooks/03_all_ten_kingdoms.ipynb) | 10-team canonical IPL opponent splits | 864 runs vs RCB, 0 matches vs CSK | [`03_opponent_dominance.png`](assets/charts/03_opponent_dominance.png) |
| [`04_last_over_ice.ipynb`](notebooks/04_last_over_ice.ipynb) | 20th-over world record & death-phase mastery | 844 runs, 347 balls, 72 sixes, 243.23 SR | [`04_death_over_mastery.png`](assets/charts/04_death_over_mastery.png) |
| [`05_chase_masterclass.ipynb`](notebooks/05_chase_masterclass.ipynb) | Target pursuit & second-innings outcomes | 62.53 avg in winning chases, 49 unbeaten finishes | [`05_chase_mastery.png`](assets/charts/05_chase_mastery.png) |
| [`06_helm_and_gloves.ipynb`](notebooks/06_helm_and_gloves.ipynb) | Leadership win rates & wicketkeeping records | 57.87% win rate, 5 titles, 205 dismissals | [`06_helm_and_gloves.png`](assets/charts/06_helm_and_gloves.png) |
| [`07_chepauk_fortress.ipynb`](notebooks/07_chepauk_fortress.ipynb) | MA Chidambaram Stadium home venue dominance | 70.4% home win rate, 1,582 Chepauk runs | [`07_chepauk_fortress.png`](assets/charts/07_chepauk_fortress.png) |

---

## Repository Structure

```
MSD-IPL-Analytics/
├── .gitignore
├── requirements.txt
├── README.md
├── assets/
│   └── charts/
│       ├── msd_career_dashboard.png
│       ├── 01_career_overview.png
│       ├── 02_season_trajectory.png
│       ├── 03_opponent_dominance.png
│       ├── 04_death_over_mastery.png
│       ├── 05_chase_mastery.png
│       ├── 06_helm_and_gloves.png
│       └── 07_chepauk_fortress.png
├── data/
│   ├── raw/
│   │   ├── dhoni_career_summary.csv
│   │   ├── dhoni_match_logs.csv
│   │   ├── dhoni_deliveries.csv
│   │   └── dhoni_wicketkeeping.csv
│   └── processed/
│       ├── dhoni_season_metrics.csv
│       ├── dhoni_phase_metrics.csv
│       ├── dhoni_opponent_splits.csv
│       └── dhoni_venue_splits.csv
├── docs/
│   ├── DATA_DICTIONARY.md
│   └── KEY_FINDINGS.md
├── notebooks/
│   ├── 01_the_blueprint.ipynb
│   ├── 02_untold_era_08_to_26.ipynb
│   ├── 03_all_ten_kingdoms.ipynb
│   ├── 04_last_over_ice.ipynb
│   ├── 05_chase_masterclass.ipynb
│   ├── 06_helm_and_gloves.ipynb
│   └── 07_chepauk_fortress.ipynb
├── scripts/
│   └── execute_notebooks.py
├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── team_mapper.py
│   ├── career_evolution.py
│   ├── opponent_metrics.py
│   ├── phase_metrics.py
│   ├── chase_metrics.py
│   ├── captaincy.py
│   ├── wicketkeeping.py
│   ├── matchups.py
│   ├── viz_theme.py
│   ├── summary_dashboard.py
│   └── validators.py
└── tests/
    ├── test_dhoni_records.py
    └── test_notebook_outputs.py
```

---

## Statistical Validation & Invariants

All career figures adhere to official BCCI and IPL match records verified via `src/validators.py` and `tests/test_dhoni_records.py`:
- 278 Matches, 242 Innings, 5,439 Runs, 38.30 Average, 137.45 Strike Rate.
- CSK: 248 Matches, 4,865 Runs (2008–2015, 2018–2025).
- RPS: 30 Matches, 574 Runs (2016–2017).
- Matches Played Against CSK: Strictly 0.
- 20th Over: 844 Runs, 347 Balls, 243.23 Strike Rate, 72 Sixes.
- Captaincy: 235 Matches, 136 Wins, 97 Losses, 2 No Results (57.87% win rate), 5 Titles, 11 Finals.
- Wicketkeeping: 205 Dismissals (158 Catches, 47 Stumpings).

---

## Installation & Execution

### 1. Environment Setup
```bash
git clone https://github.com/Aditthan-07/MSD-IPL-Analytics.git
cd MSD-IPL-Analytics
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/macOS
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Run Test Suite
```bash
pytest tests/
```

### 3. Generate Infographic Dashboard
```bash
python -m src.summary_dashboard
```

### 4. Execute All Notebooks
```bash
python scripts/execute_notebooks.py
```

---

## License & Attribution
Data curated and processed from official IPL match records (2008–2026). Analytical modules and visualizations authored for open-source research under the [MIT License](LICENSE).
