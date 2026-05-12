"""
02 — Basit eğitim/test (train_test_split)

Veri kümelerini 80/20 oranında böler; sınıflandırma için Logistic
Regression, regresyon için Linear Regression eğitir. Tek bir
test skoru üretir — bu yaklaşımın sınırlılığını canlı demoda
göstereceğiz (varyans, veri seçimine duyarlılık).

Çalıştırma:
    uv run 02_basit_egitim_test.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from importlib import import_module

veri_modul = import_module("01_veri_indirme")
veri_kumelerini_yukle = veri_modul.veri_kumelerini_yukle

CIKTI = Path(__file__).resolve().parent.parent / "gorseller"
CIKTI.mkdir(parents=True, exist_ok=True)


def _model(gorev: str):
    if gorev == "siniflandirma":
        return make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    return make_pipeline(StandardScaler(), LinearRegression())


def _skor(gorev: str, y_test, y_pred) -> float:
    if gorev == "siniflandirma":
        return float(accuracy_score(y_test, y_pred))
    return float(r2_score(y_test, y_pred))


def calistir():
    kumeler = veri_kumelerini_yukle()
    sonuclar = []
    for k in kumeler:
        X_tr, X_te, y_tr, y_te = train_test_split(
            k.X, k.y, test_size=0.2, random_state=42, stratify=k.y if k.gorev == "siniflandirma" else None,
        )
        model = _model(k.gorev)
        model.fit(X_tr, y_tr)
        skor = _skor(k.gorev, y_te, model.predict(X_te))
        sonuclar.append((k.ad, k.gorev, skor))
        print(f"{k.ad:18s}  ({k.gorev:14s})  skor = {skor:.3f}")
    return sonuclar


def gorsellestir(sonuclar):
    """Tek-skor bar grafiği — modern stil."""
    from _stil import KTU
    adlar = [s[0] for s in sonuclar]
    skorlar = [s[2] for s in sonuclar]
    renkler = [KTU.lacivert if s[1] == "siniflandirma" else KTU.accent for s in sonuclar]

    fig, ax = plt.subplots(figsize=(8.0, 4.2))
    barlar = ax.bar(adlar, skorlar, color=renkler, edgecolor="white", linewidth=1.4, width=0.6)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Test skoru (accuracy / R²)")
    ax.set_title("80/20 train_test_split — tek seferlik skor")
    ax.yaxis.grid(True, linestyle="--", linewidth=0.5, color="#D9DBE3", zorder=0)
    ax.set_axisbelow(True)
    for b, s in zip(barlar, skorlar):
        ax.text(b.get_x() + b.get_width() / 2, s + 0.025, f"{s:.2f}",
                ha="center", va="bottom", fontsize=10, color=KTU.yazi, fontweight="bold")
    cikti = CIKTI / "02_basit_skorlar.png"
    fig.savefig(cikti)
    print(f"[kaydedildi] {cikti}")


if __name__ == "__main__":
    from _stil import uygula
    uygula()
    sonuclar = calistir()
    gorsellestir(sonuclar)
