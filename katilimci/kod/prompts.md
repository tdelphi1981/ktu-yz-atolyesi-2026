# Atölye sırasında kullanılacak hazır promptlar

Bu dosya canlı demoda kopyala-yapıştır kolaylığı için hazırlanmıştır.
Sırayla uygulanırlar — her bir prompt bir önceki adımın çıktısı
üzerinde çalışır.

---

## Prompt 1 — Veri indirme + temizlik

```
materyal/kod/ klasöründe Python ile çalışıyoruz. uv kullanıyorum.
Şu işi yapan bir betik yaz:

1) sklearn'den load_breast_cancer, load_wine, load_diabetes ile üç
   veri kümesini yükle (as_frame=True). Sınıflandırma/regresyon
   görevini etiketle.
2) UCI Heart Disease (processed.cleveland) veri kümesini URL'den
   indir (urllib.request), sütun adlarını ver, eksik değerleri at,
   hedefi 0/1'e indirgen.
3) Her veri kümesini ortak bir dataclass (VeriKumesi) içinde tut:
   ad, X (DataFrame), y (Series), görev.
4) veri_kumelerini_yukle() fonksiyonunu listede döndürsün.

Dosya adı: 01_veri_indirme.py. Türkçe yorum yaz.
```

## Prompt 2 — Basit train/test ile ilk skorlar

```
01_veri_indirme.py'yi içeri aktar. Her veri kümesi için
train_test_split (80/20, stratify=sınıflandırmada) ile böl. 
StandardScaler + LogisticRegression (sınıflandırma) ya da 
StandardScaler + LinearRegression (regresyon) pipeline'ı eğit. 
Test skorunu yazdır.

Sonra bar grafiğiyle göster:
- x: veri kümesi adı
- y: tek seferlik test skoru
- KTÜ renk paleti: lacivert #0A1E4A, vurgu #4A6FB0
- PNG olarak gorseller/02_basit_skorlar.png'e kaydet (dpi=180)

Dosya adı: 02_basit_egitim_test.py
```

## Prompt 3 — Train/test → 5-fold çapraz doğrulamaya dönüştür

> **Atölyenin can alıcı promptu.** 02_basit_egitim_test.py açıkken yazın.

```
Bu dosya tek seferlik train/test split ile çalışıyor; bir veri 
seçimine duyarlı olduğu için sonuçlar yanıltıcı olabilir. Bunu 
5-fold çapraz doğrulamaya dönüştür:

- Sınıflandırma için StratifiedKFold(n_splits=5, shuffle=True, 
  random_state=42), regresyon için KFold aynı parametrelerle.
- cross_val_score ile her kat skorunu al; ortalama ve standart 
  sapmayı yazdır.
- Görseli kutu grafiğine (boxplot) çevir: her veri kümesi için 5 
  kat skorunun dağılımı. Kat skorlarını jitter'la nokta olarak da 
  üzerine bindir.
- Türkçe etiket, KTÜ renk paleti, dpi=180.
- gorseller/03_cv_kutu.png olarak kaydet.
- Dosya adı: 03_capraz_dogrulama.py.

Sonunda bana sonucu özetle: hangi veri kümesinde tek-skor ile CV 
ortalaması arasında en büyük fark var?
```

## Prompt 4 — Düşük kaliteli PNG'yi TikZ'e çevir

> **Görsel kalite düzeltme promptu.** `gorseller/ornek_dusuk_dpi.png`
> açıkken (Read tool ile gösterip) yazın.

```
Şu resme bak: gorseller/ornek_dusuk_dpi.png. 60 DPI, eksen 
etiketleri yok, başlık yok, raster — yayına gitmez. Bu histogramı 
aynı veriyle (breast_cancer 'mean radius' sütunu) TikZ + pgfplots 
ile yeniden çiz:

- Eksen etiketleri Türkçe: "Ortalama yarıçap (mean radius)" ve "Frekans"
- Başlık: "Wisconsin meme kanseri — ortalama yarıçap dağılımı"
- 20 bin, KTÜ lacivert dolgu, beyaz kenar
- Bağımsız derlenebilir bir .tex dosyası olsun (\documentclass{standalone})
- gorseller/ornek_tikz.tex olarak kaydet.
- Veriyi 02 veya 03'teki yükleyiciden al, bin değerlerini önceden 
  hesaplayıp pgfplots koordinat listesi olarak göm.

Sonra hem PNG hem TikZ çıktısını yan yana karşılaştırarak farkı 
özetle (DPI/vektör/etiket).
```

## Prompt 5 — TikZ akış şeması (Uygulama 3a)

```
Bu atölyenin akışını standalone bir TikZ flowchart .tex dosyası 
olarak çiz, KTÜ lacivert teması:

Başla → Uyg.1 Veri indirme → Uyg.2 Promptla evrim → 
Uyg.3 Diyagram üretimi → Uyg.4 Konu analizi → 
Uyg.5 PNG→TikZ → Bitir.

Türkçe etiketler. Renk paleti: lacivert #0A1E4A, vurgu #4A6FB0, 
altın #D4A847 (yeni uygulamaları altın renkle vurgula), 
yeşil #2E7D4F (bitiriş).

\documentclass[tikz,border=8pt]{standalone}, tikz library: 
positioning, shapes.geometric, arrows.meta, calc.

kod/06_akis_semasi.tex olarak kaydet. Sonra terminal'den:
!  cd kod && pdflatex 06_akis_semasi.tex && \
   mv 06_akis_semasi.pdf ../gorseller/akis_semasi.pdf
```

## Prompt 6 — Mermaid akış şeması (Uygulama 3b)

```
Aynı akışın Mermaid sürümünü yaz (flowchart TD):

Başla → Uyg.1 Veri indirme → Uyg.2 Promptla evrim → 
Uyg.3 Diyagram üretimi → Uyg.4 Konu analizi → 
Uyg.5 PNG→TikZ → Bitir.

themeVariables ile aynı renk paletini ayarla; classDef ile 
yeni uygulamaları (3, 4) altın renkle vurgula.

kod/07_akis_semasi.mmd olarak kaydet. Terminal'den render et:
!  npx -y -p @mermaid-js/mermaid-cli mmdc \
     -i kod/07_akis_semasi.mmd \
     -o gorseller/akis_semasi_mermaid.png \
     -b transparent -w 1400
```

## Prompt 7 — Basit konu analizi (Uygulama 4)

```
materyal/kod/ içinde 05_konu_analizi.py yaz:

- sklearn.datasets.fetch_20newsgroups ile sci.med + sci.space + 
  comp.graphics yükle; başlık/altyazı/alıntıları çıkar 
  (remove=('headers','footers','quotes')).
- TfidfVectorizer(max_features=1000, stop_words='english', 
  min_df=3, max_df=0.85).
- LatentDirichletAllocation(n_components=3, random_state=42, 
  max_iter=15).
- Her konu için top-10 kelimeyi normalize oranlarıyla yazdır.
- 3 panelli yatay bar grafiği (her panel bir konu), KTÜ 
  lacivert/vurgu/altın paleti, başlıkta Türkçe açıklama, 
  gorseller/05_konu_analizi.png, dpi=180.

Sonunda terminalden çalıştır:
!  uv run kod/05_konu_analizi.py
```

## Prompt 9 — Verisi olmayan grafiği TikZ'e çevir (Uygulama 6)

> Görsel önceden Claude'a okutulur: `Read input/verisiz_grafik.png`

```
input/verisiz_grafik.png dosyasına bak. İki çizgili bir Excel 
grafiği var (Expected Reliability ve Reliability s=2). Şunu yap:

- Görselden her noktanın yaklaşık değerini oku (üstteki sayı 
  etiketleri zaten yazılı). Sayı etiketi yoksa eksen birimlerine 
  göre 0,01 hassasiyetle tahmin et.
- Aynı veriyle TikZ + pgfplots ile standalone .tex olarak 
  yeniden çiz.
- KTÜ teması: lacivert (Beklenen Güvenilirlik, kare marker), 
  kırmızı (Güvenilirlik s=2, daire marker). Plex Sans.
- Türkçeleştir: "Gelecekteki çalışma koşulundaki değişim (%)", 
  "Güvenilirlik".
- Veri noktası etiketleri görünür olsun (her noktanın yanında 
  küçük yazıyla).
- gorseller/verisiz_tikz.tex olarak kaydet, derle.

Sonra önce/sonra karşılaştırmasını yorumla.
```

## Prompt 8 — Rapor için Markdown özet

```
Bugünkü çalışmadan bir özet üret (materyal/cikti/rapor.md):
- Hangi veri kümeleri kullanıldı (tablo)
- 80/20 tek skor vs 5-fold CV ortalaması karşılaştırması (tablo)
- En yüksek varyans gösteren veri kümesi neden böyle davrandı?
- PNG ve TikZ görsellerine atıf (resim gömme)
- Etik not: AI ile üretildi; kontrol/doğrulama yapan kullanıcıdır.

Üretirken halüsinasyon yapma — sayıları yalnızca çıktılardan al.
```
