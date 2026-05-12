"""
04 — Düşük DPI, eksik etiket örneği

Canlı demoda Claude Code'a verilecek "kötü" görseli üretir.
Eksik eksen etiketleri, küçük yazı tipi, raster düşük çözünürlük.
Sonra Claude Code'a "bunu TikZ'e çevir, etiketleri tamamla,
vektörel ver" denecek.

Çalıştırma:
    uv run 04_dusuk_dpi_ornek.py
"""
from __future__ import annotations

from importlib import import_module
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

veri_modul = import_module("01_veri_indirme")
veri_kumelerini_yukle = veri_modul.veri_kumelerini_yukle

CIKTI = Path(__file__).resolve().parent.parent / "gorseller"
CIKTI.mkdir(parents=True, exist_ok=True)


def kotu_histogram():
    kumeler = veri_kumelerini_yukle()
    bc = next(k for k in kumeler if k.ad == "breast_cancer")
    # Tek bir öznitelik: "mean radius"
    sutun = "mean radius"
    fig, ax = plt.subplots(figsize=(4.2, 2.5))
    # Kasten kötü: etiket yok, başlık yok, az bin, düşük DPI
    ax.hist(bc.X[sutun].values, bins=8, color="gray")
    fig.tight_layout()
    cikti = CIKTI / "ornek_dusuk_dpi.png"
    # 60 DPI: raster bozulma için yeterince düşük
    fig.savefig(cikti, dpi=60)
    print(f"[kaydedildi] {cikti}  (kasten düşük DPI, eksik etiket)")


if __name__ == "__main__":
    # NOT: Bu betik kasten kötü stilde — modern stil eklemeyiz, böylece
    # Uygulama 5'te "düzeltilecek" kötü görsel başarıyla üretilir.
    plt.rcParams["text.usetex"] = False
    kotu_histogram()
