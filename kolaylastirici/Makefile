# KTÜ Yapay Zekâ Atölyesi — 12 May 2026
# Tüm materyallerin derlenmesi için Makefile

LATEX := pdflatex -interaction=nonstopmode -halt-on-error
PY := .venv/bin/python
UV := /Users/tolgaberber/.local/bin/uv
NPX := /Users/tolgaberber/.nvm/versions/node/v24.14.1/bin/npx

# Hedef PDF'ler
PDFS := katilimci_kitapcigi.pdf kolaylastirici_kilavuzu.pdf sunum.pdf

# Görseller (kod çıktıları + diyagramlar)
PNG_FIGURES := gorseller/02_basit_skorlar.png \
               gorseller/03_cv_kutu.png \
               gorseller/ornek_dusuk_dpi.png \
               gorseller/05_konu_analizi.png \
               gorseller/akis_semasi_mermaid.png

PDF_FIGURES := gorseller/ornek_tikz.pdf \
               gorseller/akis_semasi.pdf \
               gorseller/verisiz_tikz.pdf

.PHONY: all clean clean-aux env figures pdfs

all: env figures pdfs

# ---- Python ortamı ----
env: .venv/.installed

.venv/.installed: kod/requirements.txt
	@test -d .venv || $(UV) venv .venv
	$(UV) pip install --python .venv/bin/python -r kod/requirements.txt
	@touch $@

# ---- Görseller ----
figures: $(PNG_FIGURES) $(PDF_FIGURES)

gorseller/02_basit_skorlar.png: kod/02_basit_egitim_test.py kod/01_veri_indirme.py | env
	cd kod && ../$(PY) 02_basit_egitim_test.py

gorseller/03_cv_kutu.png: kod/03_capraz_dogrulama.py kod/01_veri_indirme.py | env
	cd kod && ../$(PY) 03_capraz_dogrulama.py

gorseller/ornek_dusuk_dpi.png: kod/04_dusuk_dpi_ornek.py kod/01_veri_indirme.py | env
	cd kod && ../$(PY) 04_dusuk_dpi_ornek.py

gorseller/05_konu_analizi.png: kod/05_konu_analizi.py | env
	cd kod && ../$(PY) 05_konu_analizi.py

gorseller/ornek_tikz.pdf: gorseller/ornek_tikz.tex
	cd gorseller && $(LATEX) ornek_tikz.tex

gorseller/verisiz_tikz.pdf: gorseller/verisiz_tikz.tex
	cd gorseller && $(LATEX) verisiz_tikz.tex

gorseller/akis_semasi.pdf: kod/06_akis_semasi.tex
	cd kod && $(LATEX) 06_akis_semasi.tex
	mv kod/06_akis_semasi.pdf gorseller/akis_semasi.pdf

gorseller/akis_semasi_mermaid.png: kod/07_akis_semasi.mmd
	$(NPX) -y -p @mermaid-js/mermaid-cli mmdc \
	    -i kod/07_akis_semasi.mmd \
	    -o gorseller/akis_semasi_mermaid.png \
	    -b transparent -w 1400

# ---- PDF'ler ----
pdfs: $(PDFS)

katilimci_kitapcigi.pdf: katilimci_kitapcigi.tex ortak/preamble_tr.tex ortak/ktu_tema.sty $(PNG_FIGURES) $(PDF_FIGURES)
	$(LATEX) $<
	$(LATEX) $<

kolaylastirici_kilavuzu.pdf: kolaylastirici_kilavuzu.tex ortak/preamble_tr.tex ortak/ktu_tema.sty
	$(LATEX) $<
	$(LATEX) $<

sunum.pdf: sunum.tex $(PNG_FIGURES) $(PDF_FIGURES)
	$(LATEX) $<
	$(LATEX) $<

# ---- Temizlik ----
clean-aux:
	rm -f *.aux *.log *.out *.toc *.nav *.snm *.vrb \
	      gorseller/*.aux gorseller/*.log \
	      kod/*.aux kod/*.log

clean: clean-aux
	rm -f $(PDFS) $(PDF_FIGURES) $(PNG_FIGURES)
