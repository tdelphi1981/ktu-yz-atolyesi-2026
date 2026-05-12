"""
05 — Basit konu analizi (Topic Modeling)

20 Newsgroups veri kümesinden üç bilim kategorisini (sci.med, sci.space,
comp.graphics) yükler; TF-IDF ile vektörleştirir; Latent Dirichlet
Allocation ile 3 konuya ayırır; her konunun en ağırlıklı 10 kelimesini
bar grafiğiyle gösterir.

Çalıştırma:
    uv run 05_konu_analizi.py
"""
from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import fetch_20newsgroups
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import TfidfVectorizer

CIKTI = Path(__file__).resolve().parent.parent / "gorseller"
CIKTI.mkdir(parents=True, exist_ok=True)

KATEGORILER = ["sci.med", "sci.space", "comp.graphics"]
N_KONU = 3
N_KELIME = 10
KTU_LACIVERT = "#0A1E4A"
KTU_ACCENT = "#4A6FB0"
KTU_ALTIN = "#D4A847"


def metinleri_yukle():
    veri = fetch_20newsgroups(
        subset="train",
        categories=KATEGORILER,
        remove=("headers", "footers", "quotes"),
        shuffle=True,
        random_state=42,
    )
    return veri.data


def konu_modellemesi(metinler):
    tfidf = TfidfVectorizer(
        max_features=1000, stop_words="english", min_df=3, max_df=0.85
    )
    X = tfidf.fit_transform(metinler)
    lda = LatentDirichletAllocation(
        n_components=N_KONU, random_state=42, learning_method="batch", max_iter=15
    )
    lda.fit(X)
    return lda, tfidf.get_feature_names_out()


def top_kelimeler(lda, kelimeler):
    sonuclar = []
    for konu_idx, dagilim in enumerate(lda.components_):
        # Normalize edip oran olarak ver
        oranlar = dagilim / dagilim.sum()
        top_idx = np.argsort(oranlar)[::-1][:N_KELIME]
        sonuclar.append([(kelimeler[i], float(oranlar[i])) for i in top_idx])
    return sonuclar


def gorsellestir(sonuclar):
    from _stil import KTU
    renkler = [KTU.lacivert, KTU.accent, KTU.altin]
    # Kompakt boy: sunumda yatay sığsın
    fig, axes = plt.subplots(1, N_KONU, figsize=(11.0, 3.8), sharey=False)
    for i, (ax, kelime_listesi, renk) in enumerate(zip(axes, sonuclar, renkler)):
        kelimeler, oranlar = zip(*kelime_listesi[::-1])  # tersten: en büyük üstte
        ax.barh(kelimeler, oranlar, color=renk, edgecolor="white", linewidth=0.8, height=0.7)
        ax.set_title(f"Konu {i + 1}", fontsize=11, fontweight="bold", color=KTU.lacivert, pad=8)
        ax.set_xlabel("Kelime oranı", fontsize=9)
        ax.tick_params(axis="y", labelsize=9)
        # Az tick — overlap önlenir
        ax.locator_params(axis="x", nbins=4)
        ax.tick_params(axis="x", labelsize=8)
        ax.xaxis.grid(True, linestyle="--", linewidth=0.4, color="#E5E6EE", zorder=0)
        ax.set_axisbelow(True)
    fig.suptitle(
        "20 Newsgroups · sci.med + sci.space + comp.graphics · LDA (3 konu)",
        fontsize=12, fontweight="bold", color=KTU.lacivert, y=1.02,
    )
    cikti = CIKTI / "05_konu_analizi.png"
    fig.savefig(cikti)
    print(f"[kaydedildi] {cikti}")


if __name__ == "__main__":
    from _stil import uygula
    uygula()
    print(f"20 Newsgroups indiriliyor (ilk seferde ~14 MB): {KATEGORILER}")
    metinler = metinleri_yukle()
    print(f"Toplam belge: {len(metinler)}")
    lda, kelimeler = konu_modellemesi(metinler)
    sonuclar = top_kelimeler(lda, kelimeler)
    for i, kelime_listesi in enumerate(sonuclar, start=1):
        top5 = ", ".join(k for k, _ in kelime_listesi[:5])
        print(f"  Konu {i} (top-5): {top5}")
    gorsellestir(sonuclar)
