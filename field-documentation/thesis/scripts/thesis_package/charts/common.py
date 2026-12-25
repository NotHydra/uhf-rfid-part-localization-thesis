"""Shared Matplotlib configuration, Indonesian axis formatters, and active-zone base map."""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

from ..config import ANCHORS_2D, C_NAVY, OBS_XMAX, OBS_XMIN, OBS_YMAX, OBS_YMIN, PORT_COLORS
from ..io_utils import fmt_id


def configure_mpl() -> None:
    """Configure consistent publication-grade Matplotlib typography and grid styling."""
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9.3,
            "axes.titlesize": 10.6,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.6,
            "axes.labelweight": "bold",
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 8.0,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linestyle": "--",
            "figure.facecolor": "white",
            "axes.facecolor": "#fcfcfd",
        }
    )


def id_comma_formatter(dec: int = 1) -> FuncFormatter:
    """Return a Matplotlib tick formatter using Indonesian decimal commas."""
    return FuncFormatter(lambda x, _pos: f"{x:.{dec}f}".replace(".", ","))


def create_2plus1_figure(
    figsize: tuple[float, float] = (8.8, 7.25),
    *,
    left: float = 0.088,
    right: float = 0.982,
    top: float = 0.825,
    bottom: float = 0.075,
    wspace: float = 0.56,
    hspace: float = 0.39,
) -> tuple[plt.Figure, list[plt.Axes]]:
    """Create a 2+1 centered GridSpec figure where all three panels share identical dimensions."""
    fig = plt.figure(figsize=figsize)
    gs = fig.add_gridspec(
        2,
        4,
        left=left,
        right=right,
        top=top,
        bottom=bottom,
        wspace=wspace,
        hspace=hspace,
    )
    ax_a = fig.add_subplot(gs[0, 0:2])
    ax_b = fig.add_subplot(gs[0, 2:4])
    ax_c = fig.add_subplot(gs[1, 1:3])
    return fig, [ax_a, ax_b, ax_c]


def draw_active_zone_base(ax: plt.Axes) -> None:
    """Draw the 3.00 m x 3.00 m active Pre-Machining observation zone and antenna triangle."""
    ax.add_patch(
        mpatches.Rectangle(
            (OBS_XMIN, OBS_YMIN),
            OBS_XMAX - OBS_XMIN,
            OBS_YMAX - OBS_YMIN,
            facecolor="#f8fafc",
            edgecolor="#94a3b8",
            linewidth=1.1,
            linestyle="-",
            zorder=0,
        )
    )
    tri_x = [ANCHORS_2D[1][0], ANCHORS_2D[2][0], ANCHORS_2D[3][0], ANCHORS_2D[1][0]]
    tri_y = [ANCHORS_2D[1][1], ANCHORS_2D[2][1], ANCHORS_2D[3][1], ANCHORS_2D[1][1]]
    ax.fill(tri_x, tri_y, facecolor="#e0f2fe", alpha=0.32, zorder=1)
    ax.plot(tri_x, tri_y, color="#0284c7", lw=1.2, ls="--", alpha=0.75, zorder=2)

    ant_offsets = {1: (-0.06, -0.18), 2: (-0.06, 0.14), 3: (0.04, 0.14)}
    for p, (ax_x, ax_y) in ANCHORS_2D.items():
        ax.scatter([ax_x], [ax_y], marker="^", s=95, color=PORT_COLORS[p], edgecolor=C_NAVY, linewidth=0.9, zorder=7)
        dx, dy = ant_offsets[p]
        ax.text(
            ax_x + dx,
            ax_y + dy,
            f"A{p} ({fmt_id(ax_x,2)}; {fmt_id(ax_y,2)})",
            fontsize=8.1,
            fontweight="bold",
            color=PORT_COLORS[p],
            ha="left" if p != 3 else "right",
            va="center",
            zorder=8,
        )

    ax.set_xlim(0.25, 4.15)
    ax.set_ylim(2.52, 6.75)
    ax.set_aspect("equal", adjustable="box")
    ax.xaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.xaxis.set_major_formatter(id_comma_formatter(1))
    ax.yaxis.set_major_formatter(id_comma_formatter(1))
    ax.set_xlabel("Koordinat X (m)")
    ax.set_ylabel("Koordinat Y (m)")
