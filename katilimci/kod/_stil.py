"""
Ortak matplotlib stili — KTÜ Yapay Zekâ Atölyesi

IBM Plex Sans fontunu yükler (TeX Live OTF kaynağından), KTÜ renk paletini
tanımlar ve modern axes stilini uygular (sans çerçeve, ince grid, küçük tick).

Kullanım:
    from _stil import KTU, uygula
    uygula()
    plt.bar(..., color=KTU.lacivert)
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import matplotlib as mpl
from matplotlib import font_manager


@dataclass(frozen=True)
class _KTU:
    lacivert: str = "#0A1E4A"
    accent:   str = "#4A6FB0"
    altin:    str = "#D4A847"
    yesil:    str = "#2E7D4F"
    uyari:    str = "#B23A48"
    gri:      str = "#F2F3F7"
    yazi:     str = "#1B1F2A"
    silik:    str = "#8E8FA0"


KTU = _KTU()
PALET = [KTU.lacivert, KTU.accent, KTU.altin, KTU.yesil, KTU.uyari]


def _plex_yukle() -> str | None:
    """TeX Live'dan IBM Plex Sans OTF'lerini matplotlib font cache'ine ekler."""
    tl_dir = Path("/usr/local/texlive/2026/texmf-dist/fonts/opentype/ibm/plex")
    if not tl_dir.is_dir():
        return None
    eklenen = False
    for otf in tl_dir.glob("IBMPlexSans-*.otf"):
        try:
            font_manager.fontManager.addfont(str(otf))
            eklenen = True
        except Exception:
            pass
    return "IBM Plex Sans" if eklenen else None


def uygula() -> None:
    """Modern matplotlib stilini uygula."""
    font_adi = _plex_yukle()
    aile = [font_adi] if font_adi else []
    aile += ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"]

    mpl.rcParams.update({
        # Font
        "font.family": "sans-serif",
        "font.sans-serif": aile,
        "font.size": 11,
        "font.weight": "normal",
        # Axes
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.titlecolor": KTU.lacivert,
        "axes.titlepad": 10,
        "axes.labelsize": 10,
        "axes.labelcolor": KTU.yazi,
        "axes.labelweight": "normal",
        "axes.labelpad": 6,
        "axes.edgecolor": KTU.yazi,
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": True,
        "axes.spines.bottom": True,
        "axes.facecolor": "white",
        # Ticks
        "xtick.color": KTU.yazi,
        "ytick.color": KTU.yazi,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "xtick.major.width": 0.6,
        "ytick.major.width": 0.6,
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "xtick.direction": "out",
        "ytick.direction": "out",
        # Grid
        "axes.grid": False,
        "grid.color": "#D9DBE3",
        "grid.linewidth": 0.5,
        "grid.linestyle": "--",
        # Figure
        "figure.facecolor": "white",
        "figure.titlesize": 13,
        "figure.titleweight": "bold",
        "figure.dpi": 110,
        "savefig.dpi": 180,
        "savefig.bbox": "tight",
        "savefig.facecolor": "white",
        # Renk döngüsü
        "axes.prop_cycle": mpl.cycler(color=PALET),
        # Legend
        "legend.frameon": False,
        "legend.fontsize": 9,
        "legend.title_fontsize": 10,
        # Patch
        "patch.linewidth": 0.6,
        "patch.edgecolor": "white",
    })
