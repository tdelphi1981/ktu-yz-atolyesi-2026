"""
03 — Çapraz doğrulama (cross_val_score)

Bu dosya, atölyede canlı promptla üretilen "train_test_split → 5-fold CV"
dönüşümünün hedef kodudur. Aynı veri kümeleri için 5 katlı çapraz
doğrulama uygular, dağılımı kutu grafiğiyle gösterir.

Çalıştırma:
    uv run 03_capraz_dogrulama.py
"""
from __future__ import annotations

from importlib import import_module
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

veri_modul = import_module("01_veri_indirme")
veri_kumelerini_yukle = veri_modul.veri_kumelerini_yukle

CIKTI = Path(__file__).resolve().parent.parent / "gorseller"
CIKTI.mkdir(parents=True, exist_ok=True)

K = 5
RANDOM_STATE = 42


def _model(gorev: str):
    if gorev == "siniflandirma":
        return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    return make_pipeline(StandardScaler(), LinearRegression())


def _split(gorev: str):
    if gorev == "siniflandirma":
        return StratifiedKFold(n_splits=K, shuffle=True, random_state=RANDOM_STATE)
    return KFold(n_splits=K, shuffle=True, random_state=RANDOM_STATE)


def calistir():
    kumeler = veri_kumelerini_yukle()
    sonuclar = {}
    for k in kumeler:
        model = _model(k.gorev)
        skor = "accuracy" if k.gorev == "siniflandirma" else "r2"
        skorlar = cross_val_score(model, k.X, k.y, cv=_split(k.gorev), scoring=skor)
        sonuclar[k.ad] = (k.gorev, skorlar)
        print(
            f"{k.ad:18s}  ({k.gorev:14s})  "
            f"ortalama = {skorlar.mean():.3f}  std = {skorlar.std():.3f}  "
            f"katlar = {np.array2string(skorlar, precision=3)}"
        )
    return sonuclar


def gorsellestir(sonuclar):
    from _stil import KTU
    adlar = list(sonuclar.keys())
    veri = [sonuclar[a][1] for a in adlar]
    renkler = [
        KTU.lacivert if sonuclar[a][0] == "siniflandirma" else KTU.accent
        for a in adlar
    ]

    fig, ax = plt.subplots(figsize=(8.0, 3.8))
    bp = ax.boxplot(
        veri, tick_labels=adlar, patch_artist=True, widths=0.5,
        medianprops=dict(color="white", linewidth=2),
        boxprops=dict(linewidth=0),
        whiskerprops=dict(color=KTU.silik, linewidth=1.0),
        capprops=dict(color=KTU.silik, linewidth=1.0),
        flierprops=dict(marker="o", markerfacecolor="white",
                        markeredgecolor=KTU.silik, markersize=4),
    )
    for patch, c in zip(bp["boxes"], renkler):
        patch.set_facecolor(c)

    # Kat noktaları (jitter)
    rng = np.random.default_rng(RANDOM_STATE)
    for i, v in enumerate(veri, start=1):
        x = rng.normal(loc=i, scale=0.05, size=len(v))
        ax.scatter(x, v, color="white", edgecolor=renkler[i - 1],
                   s=28, linewidths=1.2, zorder=3)

    ax.set_ylim(0, 1.08)
    ax.set_ylabel(f"{K}-katlı çapraz doğrulama skoru")
    ax.set_title(f"{K}-fold cross_val_score — dağılım")
    ax.yaxis.grid(True, linestyle="--", linewidth=0.5, color="#D9DBE3", zorder=0)
    ax.set_axisbelow(True)
    cikti = CIKTI / "03_cv_kutu.png"
    fig.savefig(cikti)
    print(f"[kaydedildi] {cikti}")


if __name__ == "__main__":
    from _stil import uygula
    uygula()
    sonuclar = calistir()
    gorsellestir(sonuclar)
