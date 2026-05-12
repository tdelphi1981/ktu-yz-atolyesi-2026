"""
01 — Veri indirme

Bu betik üç sklearn yerleşik veri kümesini ve bir URL'den indirilen
UCI Heart Disease veri kümesini ortak bir biçime getirir.

Çalıştırma:
    uv run 01_veri_indirme.py
"""
from __future__ import annotations

import io
import sys
import urllib.request
from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer, load_diabetes, load_wine


@dataclass
class VeriKumesi:
    ad: str
    X: pd.DataFrame
    y: pd.Series
    gorev: str  # "siniflandirma" veya "regresyon"

    def ozet(self) -> str:
        return (
            f"{self.ad:18s}  örnek={len(self.X):4d}  "
            f"öznitelik={self.X.shape[1]:3d}  görev={self.gorev}"
        )


def _sklearn_yukle(yukleyici, ad: str, gorev: str) -> VeriKumesi:
    veri = yukleyici(as_frame=True)
    X = veri.data
    y = veri.target.rename("hedef") if hasattr(veri.target, "rename") else pd.Series(
        veri.target, name="hedef"
    )
    return VeriKumesi(ad=ad, X=X, y=y, gorev=gorev)


def _uci_heart_disease() -> VeriKumesi:
    """UCI Heart Disease (Cleveland) — URL'den indirir."""
    url = (
        "https://archive.ics.uci.edu/ml/machine-learning-databases/"
        "heart-disease/processed.cleveland.data"
    )
    sutunlar = [
        "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
        "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num",
    ]
    with urllib.request.urlopen(url, timeout=20) as r:
        ham = r.read().decode("utf-8")
    df = pd.read_csv(io.StringIO(ham), header=None, names=sutunlar, na_values="?")
    df = df.dropna().reset_index(drop=True)
    y = (df["num"] > 0).astype(int).rename("hedef")  # 0=sağlıklı, 1=hastalık var
    X = df.drop(columns=["num"])
    return VeriKumesi(ad="heart_disease", X=X, y=y, gorev="siniflandirma")


def veri_kumelerini_yukle() -> list[VeriKumesi]:
    """Demo'da kullanılacak tüm veri kümelerini döndürür."""
    kumeler: list[VeriKumesi] = [
        _sklearn_yukle(load_breast_cancer, "breast_cancer", "siniflandirma"),
        _sklearn_yukle(load_wine, "wine", "siniflandirma"),
        _sklearn_yukle(load_diabetes, "diabetes", "regresyon"),
    ]
    try:
        kumeler.append(_uci_heart_disease())
    except Exception as exc:  # internet yoksa demo'yu kırma
        print(f"[uyarı] UCI heart_disease indirilemedi: {exc}", file=sys.stderr)
    return kumeler


if __name__ == "__main__":
    kumeler = veri_kumelerini_yukle()
    print("Yüklenen veri kümeleri")
    print("-" * 60)
    for k in kumeler:
        print(k.ozet())
    print("-" * 60)
    print(f"Toplam: {len(kumeler)} veri kümesi")
