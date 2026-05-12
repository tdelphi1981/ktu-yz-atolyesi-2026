# Kurulum Rehberi — KTÜ Yapay Zekâ Atölyesi (12 May 2026)

Bu oturumda her şeyi **tek bir terminal penceresinden** Claude Code ile yöneteceğiz. Aşağıdaki üç araç yeterli: Python paket yöneticisi olarak **uv**, kod asistanı olarak **Claude Code**, ve TeX çıktıları için **TeX Live** (sadece TikZ adımı için, opsiyonel).

---

## 1) uv kurulumu (Python ortamı için)

`uv`, `pip + venv + python` üçlüsünü tek komutta birleştiren, **çok hızlı** bir Python paket yöneticisidir. Sanal ortam açmak, paket kurmak ve betik çalıştırmak için tek bir araç yeter.

### macOS / Linux
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows (PowerShell)
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Doğrulama
```bash
uv --version
```

### Atölye için ortam kurma
```bash
cd materyal/kod
uv venv                                # .venv oluşturur (saniyeler içinde)
uv pip install -r requirements.txt     # numpy, pandas, scikit-learn, matplotlib
```

> **Hızlı yol — sanal ortam aktive etmeden çalıştır:**
> ```bash
> uv run 01_veri_indirme.py
> ```
> `uv run` betiği uygun Python yorumlayıcısıyla otomatik çalıştırır; `source .venv/bin/activate` ile uğraşmaya gerek yok.

---

## 2) Claude Code kurulumu

Claude Code, Anthropic'in resmi terminal asistanıdır. Kod yazar, çalıştırır, hatayı görür, düzeltir — hepsi tek pencerede.

### Yükleme (önerilen: npm)
```bash
npm install -g @anthropic-ai/claude-code
```

> Node.js 18+ gerekli. Yoksa: `brew install node` (macOS) veya nodejs.org.

### Başlatma
Projenizin klasöründe:
```bash
cd materyal
claude
```

İlk açılışta API anahtarı veya hesap girişi istenir. Atölye için ücretsiz katman (Claude.ai hesabı) yeterlidir.

### Faydalı komutlar (oturum içinden)
| Komut | İşlev |
|---|---|
| `/help` | Tüm komutlar |
| `/clear` | Konuşmayı sıfırla |
| `/init` | CLAUDE.md oluştur (projeyi tarayıp not çıkarır) |
| `/model` | Model değiştir |
| `! komut` | Tek seferlik shell komutu (örn. `! ls`) |

---

## 3) TeX Live (opsiyonel — yalnızca TikZ çıktısı için)

Atölyede PNG → TikZ dönüşümünü göstereceğiz. Üretilen `ornek_tikz.tex` dosyasını derlemek istiyorsanız:

### macOS
```bash
brew install --cask mactex-no-gui
```
veya tam paket: https://tug.org/mactex

### Linux (Debian/Ubuntu)
```bash
sudo apt install texlive-full
```

### Windows
https://miktex.org veya https://tug.org/texlive

### Doğrulama
```bash
pdflatex --version
```

> Atölyeyi TeX kurmadan da takip edebilirsiniz — `ornek_tikz.tex` çıktısını sonradan üniversite ekranında veya Overleaf'te derleyebilirsiniz.

---

## 4) Hızlı kontrol (atölye öncesi)

Aşağıdaki üç komut sorunsuz çalışıyorsa hazırsınız:

```bash
uv --version                  # uv 0.x.y
claude --version              # @anthropic-ai/claude-code x.y.z
pdflatex --version | head -1  # pdfTeX 3.x ...  (opsiyonel)
```

Kod örneklerini hızlıca deneyin:
```bash
cd materyal/kod
uv run 01_veri_indirme.py     # 4 veri kümesi özet listesi yazmalı
```

İnternet bağlantısı yoksa UCI heart_disease atlanır (uyarı verir, demo devam eder).

---

## Sorun giderme

**`uv: command not found`** — Kurulum sonrası yeni bir terminal açın veya `source ~/.bashrc` / `source ~/.zshrc`.

**`ModuleNotFoundError: No module named 'numpy'`** — `uv run` yerine sistem `python3` kullanıyor olabilirsiniz. `uv run 01_veri_indirme.py` deyin.

**UCI verisi inmiyor** — Kurum güvenlik duvarı olabilir. Demo'da bu kısım eksik kalsa da diğer üç sklearn veri kümesi yeterli.

**LaTeX'te Türkçe karakter bozuk** — `\usepackage[turkish,shorthands=off]{babel}` satırını kontrol edin. `shorthands=off` ŞART.
