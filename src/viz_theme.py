"""
Visual theme module with CSK dark-navy and gold branding.
Provides standardized aesthetic configurations for matplotlib and seaborn.
"""

import os
import matplotlib.pyplot as plt
import seaborn as sns

CSK_NAVY = "#0B132B"
CSK_GOLD = "#FDB913"
CSK_BLUE = "#005BAA"
CSK_WHITE = "#FFFFFF"
CSK_GRAY = "#8D99AE"
CSK_LIGHT_BG = "#1C2541"
CSK_ACCENT = "#FFD166"

PALETTE = [CSK_GOLD, CSK_BLUE, CSK_ACCENT, "#48CAE4", "#E0A96D", "#90E0EF"]

def set_style():
    """Configures global matplotlib and seaborn style parameters."""
    plt.style.use("seaborn-v0_8-darkgrid" if "seaborn-v0_8-darkgrid" in plt.style.available else "default")
    
    custom_params = {
        "figure.facecolor": CSK_NAVY,
        "axes.facecolor": CSK_LIGHT_BG,
        "axes.edgecolor": CSK_GRAY,
        "axes.labelcolor": CSK_WHITE,
        "text.color": CSK_WHITE,
        "xtick.color": CSK_WHITE,
        "ytick.color": CSK_WHITE,
        "grid.color": "#3A405A",
        "grid.alpha": 0.4,
        "font.family": "sans-serif",
        "font.size": 11,
        "axes.titlesize": 14,
        "axes.titleweight": "bold",
        "axes.labelsize": 12,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "figure.titlesize": 16,
        "figure.titleweight": "bold",
    }
    plt.rcParams.update(custom_params)

def get_palette():
    """Returns the primary categorical palette."""
    return PALETTE

def save_figure(fig, filename: str, output_dir: str = None):
    """Saves figure to high-resolution PNG file."""
    if output_dir is None:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        output_dir = os.path.join(base_dir, "assets", "charts")
    os.makedirs(output_dir, exist_ok=True)
    filepath = os.path.join(output_dir, filename)
    fig.savefig(filepath, dpi=300, bbox_inches="tight", facecolor=fig.get_facecolor(), edgecolor="none")
    return filepath
