# KTÜ Yapay Zekâ Atölyesi — Atölye Materyalleri

**Etkinlik:** Akademik Görselleştirme ve İçerik Üretimi
**Tarih:** 12 Mayıs 2026 · 11:00–12:00 · KTÜ TTM
**Konuşmacı:** Dr. Öğr. Üyesi Tolga BERBER (Karadeniz Teknik Üniversitesi)

Bu klasör, atölye için hazırlanmış tüm materyalleri içerir. İki bağımsız paket olarak organize edilmiştir.

---

## 📁 `kolaylastirici/` — Atölyeyi yönetecek konuşmacı için

İçinde olanlar:
- `kolaylastirici_kilavuzu.pdf` — Dakika dakika senaryo + söylenecek cümleler + zaman daralırsa planı
- `sunum.pdf` — 30 slaytlık Beamer sunumu (16:9)
- Kaynaklar: `kolaylastirici_kilavuzu.tex`, `sunum.tex`, `ortak/`, `kod/`, `gorseller/`, `input/`
- `Makefile` — `make all` ile tüm PDF'leri yeniden derler

---

## 📁 `katilimci/` — Atölyeye katılan kişi için

İçinde olanlar:
- `katilimci_kitapcigi.pdf` — Tutorial tarzı, 6 uygulamanın adım-adım rehberi
- `KURULUM.md` — `uv`, Claude Code, TeX Live için kurulum rehberi
- Kaynaklar: `katilimci_kitapcigi.tex`, `ortak/`, `kod/`, `gorseller/`, `input/`
- `Makefile` — kitapçığı yeniden derlemek için

---

## ⚡ Hızlı başlangıç (katılımcı)

```bash
# 1) uv kurulumu (Python paket yöneticisi)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2) Claude Code (Node 18+ gerekli)
npm install -g @anthropic-ai/claude-code

# 3) Atölye kodlarını çalıştır
cd cikti/katilimci/kod
uv venv
uv pip install -r requirements.txt
uv run 01_veri_indirme.py
```

Detay: `katilimci/KURULUM.md`

---

## 🧩 Atölye akışı (60 dk, 6 uygulama)

| Saat | Uygulama |
|---|---|
| 11:00–11:05 | Açılış + token kavramı |
| 11:05–11:13 | **Uyg.1** Veri indirme (sklearn + UCI URL) |
| 11:13–11:23 | **Uyg.2** Promptla evrim: train/test → 5-fold CV |
| 11:23–11:35 | **Uyg.3** Diyagram üretimi (TikZ + Mermaid) |
| 11:35–11:43 | **Uyg.4** Basit konu analizi (TF-IDF + LDA) |
| 11:43–11:51 | **Uyg.5** PNG → TikZ kalite (veri elimizde) |
| 11:51–11:57 | **Uyg.6** PNG → TikZ (veri yok, görselden tahmin) |
| 11:57–12:00 | Kapanış + etik |

---

## 🛠 Gereksinimler

- **Python 3.10+** — `uv` ile otomatik yönetilir
- **Claude Code CLI** — `npm install -g @anthropic-ai/claude-code`
- **TeX Live** (opsiyonel, TikZ derleme için)
- **Node.js 18+** — Mermaid render için `npx`

---

## 📜 Lisans ve atıf

Materyaller atölye katılımcılarının kişisel kullanımı için hazırlanmıştır. Tezde/sunumda/yayında alıntılarken kaynak belirtin:

> Berber, T. (2026). *Akademik Görselleştirme ve İçerik Üretimi — KTÜ Yapay Zekâ Atölyesi*. Karadeniz Teknik Üniversitesi.

**AI kullanım notu:** Kod örnekleri Claude Code (Anthropic) yardımıyla taslaklandı; tüm sonuçlar yazar tarafından bağımsız olarak çalıştırılıp doğrulandı.

---

*Veriyle düşün, yapay zekâyla üret.*
