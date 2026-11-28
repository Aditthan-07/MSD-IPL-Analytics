"""
MS Dhoni Career Summary Infographic Dashboard Generator.
Renders a 2x2 high-resolution panel summarizing career batting,
franchise splits, 20th-over world records, and captaincy/keeping benchmarks.
"""

import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from .viz_theme import (
    set_style,
    CSK_NAVY,
    CSK_GOLD,
    CSK_BLUE,
    CSK_WHITE,
    CSK_GRAY,
    CSK_LIGHT_BG,
    save_figure
)
from .loader import (
    load_career_summary,
    load_opponent_splits,
    load_wicketkeeping
)
from .captaincy import get_captaincy_records

def generate_dashboard(output_filename: str = "msd_career_dashboard.png") -> str:
    """Generates a cohesive 2x2 summary dashboard and saves to assets/charts/."""
    set_style()
    
    df_career = load_career_summary()
    df_opp = load_opponent_splits()
    cap = get_captaincy_records()
    df_wk = load_wicketkeeping()
    
    fig, axes = plt.subplots(2, 2, figsize=(18, 13), facecolor=CSK_NAVY)
    fig.suptitle(
        "MS Dhoni: Complete IPL Career Architecture (2008–2026)",
        fontsize=18,
        fontweight="bold",
        color=CSK_GOLD,
        y=0.96
    )

    # ----------------------------------------------------
    # Panel 1: Season Batting Output (Top-Left)
    # ----------------------------------------------------
    ax1 = axes[0, 0]
    active_seasons = df_career[df_career["season"] <= 2025].copy()
    bar_colors = [CSK_GOLD if t == "CSK" else CSK_BLUE for t in active_seasons["team"]]
    
    bars = ax1.bar(
        active_seasons["season"].astype(str),
        active_seasons["runs"],
        color=bar_colors,
        edgecolor=CSK_WHITE,
        linewidth=0.6,
        width=0.6
    )
    ax1.set_title("Season Runs Progression (CSK Gold / RPS Blue)", pad=10, color=CSK_WHITE)
    ax1.set_ylabel("Runs Scored", color=CSK_WHITE)
    ax1.set_xlabel("IPL Edition", color=CSK_WHITE)
    ax1.set_ylim(0, 520)
    ax1.tick_params(axis="x", rotation=45)
    
    ax1.annotate(
        "84* vs RCB\\n2019 Peak",
        xy=(11, 416),
        xytext=(9, 450),
        arrowprops=dict(facecolor=CSK_WHITE, shrink=0.08, width=1, headwidth=5),
        color=CSK_WHITE,
        fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.2", fc=CSK_NAVY, ec=CSK_GOLD)
    )
    
    # ----------------------------------------------------
    # Panel 2: 10-Team Head-to-Head Runs (Top-Right)
    # ----------------------------------------------------
    ax2 = axes[0, 1]
    active_opp = df_opp[df_opp["status"] == "Active Opponent"].sort_values(by="runs", ascending=True)
    
    y_pos = np.arange(len(active_opp))
    ax2.barh(y_pos, active_opp["runs"], color=CSK_GOLD, edgecolor=CSK_WHITE, linewidth=0.6, height=0.6)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(active_opp["opponent"], color=CSK_WHITE)
    ax2.set_title("Runs Against Active IPL Opponents (CSK: 0 Matches)", pad=10, color=CSK_WHITE)
    ax2.set_xlabel("Total Runs Scored", color=CSK_WHITE)
    ax2.set_xlim(0, 960)
    
    for i, v in enumerate(active_opp["runs"]):
        ax2.text(v + 15, i, f"{int(v)}", va="center", color=CSK_WHITE, fontweight="bold", fontsize=10)

    # ----------------------------------------------------
    # Panel 3: 20th Over Benchmark & Death Phase (Bottom-Left)
    # ----------------------------------------------------
    ax3 = axes[1, 0]
    overs_data = [
        {"over": "Over 16", "runs": 382, "sixes": 18, "sr": 135.9},
        {"over": "Over 17", "runs": 486, "sixes": 24, "sr": 150.0},
        {"over": "Over 18", "runs": 564, "sixes": 26, "sr": 166.9},
        {"over": "Over 19", "runs": 662, "sixes": 29, "sr": 173.8},
        {"over": "Over 20", "runs": 844, "sixes": 72, "sr": 243.2}
    ]
    df_death = pd.DataFrame(overs_data)
    
    death_bars = ax3.bar(
        df_death["over"],
        df_death["runs"],
        color=[CSK_BLUE, CSK_BLUE, CSK_BLUE, CSK_BLUE, CSK_GOLD],
        edgecolor=CSK_WHITE,
        linewidth=0.8,
        width=0.55
    )
    ax3.set_title("Death Phase Progression (Over 20: 844 Runs, 72 Sixes, 243.23 SR)", pad=10, color=CSK_WHITE)
    ax3.set_ylabel("Runs Scored", color=CSK_WHITE)
    ax3.set_ylim(0, 980)
    
    for bar, sr in zip(death_bars, df_death["sr"]):
        y = bar.get_height()
        ax3.text(
            bar.get_x() + bar.get_width() / 2,
            y + 20,
            f"{int(y)}r\\n(SR {sr:.1f})",
            ha="center",
            va="bottom",
            color=CSK_WHITE,
            fontweight="bold",
            fontsize=9.5
        )

    # ----------------------------------------------------
    # Panel 4: Captaincy & Wicketkeeping Records (Bottom-Right)
    # ----------------------------------------------------
    ax4 = axes[1, 1]
    ax4.axis("off")
    
    catches = len(df_wk[df_wk["dismissal_kind"] == "caught"])
    stumpings = len(df_wk[df_wk["dismissal_kind"] == "stumped"])
    
    summary_text = (
        "DUAL-CRAFT BENCHMARKS\\n\\n"
        "Captaincy Records (2008–2023):\\n"
        f"  - Matches Captained: {cap['captain_matches']}\\n"
        f"  - Match Record: {cap['wins']} Wins, {cap['losses']} Losses, {cap['no_results']} No Results\\n"
        f"  - Win Percentage: {cap['win_rate_pct']}%\\n"
        f"  - IPL Titles: {cap['titles']} (2010, 2011, 2018, 2021, 2023)\\n"
        f"  - Finals Played: {cap['finals_played']} (10 with CSK, 1 with RPS)\\n\\n"
        "Wicketkeeping World Records (2008–2025):\\n"
        f"  - Total Dismissals: {catches + stumpings} (All-Time IPL Record)\\n"
        f"  - Catches Completed: {catches}\\n"
        f"  - Stumpings Executed: {stumpings}\\n\\n"
        "Retirement & Transition (2026):\\n"
        "  - Missed IPL 2026 due to pre-season muscle tear (0 matches)\\n"
        "  - Formal Retirement: November 17, 2026\\n"
        "  - Role: Appointed CSK Team Mentor for IPL 2027"
    )
    
    ax4.text(
        0.05, 0.5,
        summary_text,
        transform=ax4.transAxes,
        fontsize=11.5,
        color=CSK_WHITE,
        va="center",
        ha="left",
        bbox=dict(boxstyle="round,pad=1.0", fc=CSK_LIGHT_BG, ec=CSK_GOLD, linewidth=1.5),
        linespacing=1.35,
        fontfamily="monospace"
    )

    plt.subplots_adjust(top=0.91, bottom=0.06, left=0.08, right=0.96, hspace=0.28, wspace=0.22)
    filepath = save_figure(fig, output_filename)
    plt.close(fig)
    return filepath

if __name__ == "__main__":
    out = generate_dashboard()
    print(f"Summary dashboard saved to: {out}")
