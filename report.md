# Algoritma Analizi – 0/1 Sırt Çantası Problemi

**Öğrenci:** `23360859023 – Elif Nur Ceyhan`  
**Ders:** Algoritma Analizi  
**Konu:** 0/1 Sırt Çantası Problemi  
**Teslim tarihi:** `12.12.2026`

> **Teslim kontrolü:** Bu başlık bloğu kapak sayfası olarak kullanılabilir. Teslimden önce öğrenci bilgileri,
> raporun PDF biçimi, kaynakça ve deney çıktıları kontrol edilmelidir.

---

## İçindekiler
1. Giriş · 2. Yöntem · 3. Kuramsal analiz · 4. Deneysel çalışma · 5. Gerçek seçim · 6. Sorular ve sonuç · 7. Yapay zekâ ve kaynakça

## 1. Giriş
0/1 sırt çantası probleminde her nesne en fazla bir kez seçilir. Amaç, toplam ağırlığı kapasite `W` değerini aşmadan toplam değeri en büyükleyen nesne kümesini bulmaktır.

## 2. Yöntem ve sözde kodlar
Tüm algoritmalar [`knapsack.py`](./knapsack.py) içindeki ortak `Item` ve `Solution` veri modelini kullanır.

### 2.1 Kaba kuvvet
```text
en_iyi ← boş çözüm
her alt küme S için ağırlık/değer hesapla; geçerliyse en iyiyi güncelle
en iyiyi döndür
```
Tüm alt kümeler incelendiği için kesin optimumu garanti eder; zamanı `Θ(n·2^n)`'dir.

### 2.2 Açgözlü
```text
nesneleri değer/ağırlık oranına göre sırala
kapasite kaldığı sürece sıradaki sığan nesneyi seç
```
`Θ(n log n)` hızındadır fakat 0/1 probleminde optimum garanti etmez. Kesirli problemde nesneler bölünebildiği için oran sırası optimaldir; 0/1 probleminde bu kanıt geçerli değildir.

### 2.3 Budamalı geri izleme
```text
nesneleri oranlarına göre bir kez sırala
arama(i, kalan, değer): üst sınır mevcut en iyiyi aşmıyorsa buda
    dahil et ve hariç bırak dallarını gez
```
Kesirli gevşemeden gelen doğru üst sınır optimumu korur. En kötü durumda üstel kalır; her düğümde yeniden sıralama yapılmaz.

### 2.4 Memoization
```text
MEMO(i,w): önbellekteyse döndür
    sığmıyorsa MEMO(i+1,w)
    aksi halde max(MEMO(i+1,w), v_i+MEMO(i+1,w-w_i)) değerini sakla
```
Her `(i,w)` alt problemi bir kez hesaplandığı için optimum garanti edilir.

### 2.5 Tablo DP
```text
DP[0][w] ← 0
her i,w için DP[i][w] = max(DP[i-1][w], v_i+DP[i-1][w-w_i])
tablodan geriye yürüyerek seçilen nesneleri kur
```
Uygun olmayan nesne için `DP[i][w]=DP[i-1][w]` kullanılır; yöntem kesin optimumu garanti eder.

## 3. Kuramsal analiz
| Yaklaşım | Doğruluk | Zaman | Ek bellek |
|---|---|---:|---:|
| Kaba kuvvet | Kesin optimum | Θ(n·2^n) | Θ(n) |
| Açgözlü | 0/1 için garanti yok | Θ(n log n) | Θ(n) |
| Budamalı geri izleme | Kesin optimum | En kötü Θ(2^n·n) | Θ(n) çağrı yığını |
| Memoization | Kesin optimum | Θ(nW) | Θ(nW) |
| Tablo DP | Kesin optimum | Θ(nW) | Θ(nW) |

`DP(i,w)`, ilk `i` nesne ve kapasite `w` ile elde edilen en büyük değerdir. `Θ(nW)` sözde-polinomiktir: `W`'ye göre polinom olsa da `W` ikili kodlanınca girdi uzunluğu `log W` olur. Karşı örnek olarak `W=50`, `(10,60),(20,100),(30,120)` verilebilir: açgözlü 160, optimum 220 değer verir.

## 4. Deneysel çalışma
[`experiments.py`](./experiments.py), sabit tohum `20261207` ile `independent` ve `strongly_related` veri türlerinde
istenen tekrar sayısını çalıştırır. Grafikler aynı `n` için tüm `W` ve tekrarların ortalamasını alır; böylece dikey
sıçramalar engellenir. Her satırdaki `greedy_gap_percent`, açgözlü çözümün aynı girdideki DP optimumuna yüzde sapmasıdır.

Çalıştırma: `python experiments.py --full --repetitions 5 --output results`

Hızlı doğrulama ölçümü 300 satırdan oluşan eski bir karşılaştırma kümesidir
(`n=10,15,20`, `W=100,250`, her kombinasyon için 5 tekrar). Teslim için kullanılan tam koşu
`python experiments.py --full --repetitions 5 --output results` komutuyla başarıyla tamamlandı.
[`results/measurements.csv`](./results/measurements.csv) dosyasında 1.080 ölçüm vardır:
`n=10,15,20,100,250,500,1000`, `W=1000,2500,5000,10000`, iki veri türü ve 5 tekrar.
Kaba kuvvet ve geri izleme üstel oldukları için tam koşuda yalnızca `n≤20` değerlerinde ölçülür;
bu, talimattaki kaba kuvvet `n≤25` ve geri izleme `n≤50` üst sınırlarına uygundur. Büyük boyutlarda
greedy ve iki DP sürümü ölçülür. Hızlı ve tam sonuçlar birbirine karıştırılmamalıdır.

### 4.1 Hızlı ölçüm ortalamaları (saniye)
| Tür | n | Kaba | Geri izleme | Memo | Tablo DP | Açgözlü |
|---|---:|---:|---:|---:|---:|---:|
| independent | 10 | 0.000534 | 0.000020 | 0.000138 | 0.000149 | 0.000005 |
| independent | 15 | 0.018997 | 0.000047 | 0.000490 | 0.000224 | 0.000020 |
| independent | 20 | 0.631892 | 0.000039 | 0.000513 | 0.000283 | 0.000020 |
| strongly_related | 10 | 0.000533 | 0.000048 | 0.000096 | 0.000177 | 0.000005 |
| strongly_related | 15 | 0.017941 | 0.000116 | 0.000277 | 0.000303 | 0.000014 |
| strongly_related | 20 | 0.627081 | 0.000061 | 0.000546 | 0.000270 | 0.000019 |

Kaba kuvvet `2^n`, DP `nW`, açgözlü `n log n` eğilimi gösterir. Tam koşudan sonra grafikler [`results/time_independent.png`](./results/time_independent.png) ve [`results/time_strongly_related.png`](./results/time_strongly_related.png) olarak oluşur.

### 4.2 Süre / beklenen fonksiyon oranları
| Algoritma | Beklenen fonksiyon | Yorum |
|---|---|---|
| Kaba kuvvet | `2^n` (uygulamada `n·2^n`) | n büyürken mutlak süre hızla büyür |
| Memoization / Tablo DP | `nW` | n ve W ile polinomik artış beklenir |
| Açgözlü | `n log n` | en yavaş büyüme beklenir |

Kod, her `(tür,n,W,algoritma)` grubu için ortalama süreyi beklenen fonksiyona bölen
[`results/ratio_measurements.csv`](./results/ratio_measurements.csv) dosyasını üretir. DP için beklenen fonksiyon
`nW`, kaba kuvvet için uygulama maliyetini de yansıtan `n·2^n`, açgözlü için `n log n` kullanılır. Oranlar makine
sabitleri nedeniyle tam sabit değildir. Tam oran dosyasında 216 grup bulunur. Açgözlü sapması tam CSV'deki
`greedy_gap_percent` sütunundan hesaplanmalıdır.

### 4.3 Doğrulama
[`test_knapsack.py`](./test_knapsack.py), 100 rastgele örnekte üç kesin algoritmayı kaba kuvvetle karşılaştırır. Sonuç: **2 test geçti; 100 karşılaştırmanın tamamı başarılı oldu.**

## 5. Gerçek seçim uygulaması
[`real_selection.py`](./real_selection.py), 32 eşya ve `W=5000` kullanır.
| Yöntem | Değer | Ağırlık |
|---|---:|---:|
| Açgözlü | 3415 | 4950 |
| DP optimum | 3430 | 4990 |

Değer farkı `15`, açgözlü sapması `%0,44`'tür. Açgözlü seçilenler: SSD, E-reader, Flash drive, Sunglasses, Mouse, Charger, Tablet, Headphones, Compass, Microphone, First-aid kit, Multitool, Hard disk, Camera, Lens, Cap. DP seçilenler: Tablet, Camera, Lens, Headphones, First-aid kit, Flash drive, Charger, Mouse, Sunglasses, Hard disk, Multitool, Cable set, Microphone, SSD, E-reader.

## 6. Sorular ve sonuç
**Kaba kuvvet hangi n'den sonra kullanılamaz?** Evrensel eşik donanıma bağlıdır; `n=20` yaklaşık 0,63 saniye iken `n=25` için `2^25=33.554.432` alt küme vardır. Çoklu tekrarlarla `n≈25` sonrası pratik değildir.

**`Θ(nW)` neden genel polinom değildir?** `W=2^k` için `nW=n·2^k` olur; girdi `W`'yi `k=log W` bit ile kodlar. Bu nedenle algoritma sözde-polinomiktir.

**Açgözlü ne zaman seçilir?** Çok hızlı yaklaşık çözüm gerektiğinde, kalite kaybı kabul edildiğinde veya özel yapı açgözlü optimaliteyi kanıtladığında. Genel 0/1 probleminde optimum gerekiyorsa DP/kesin yöntem kullanılmalıdır.

**Sonuç:** DP kesin ve kapasite makulse uygundur. Geri izleme iyi üst sınırlarla hızlanır fakat en kötü durumda üsteldir. Kaba kuvvet küçük `n` için doğrulama aracıdır; açgözlü en hızlı fakat garantisiz yaklaşımdır.

## 7. Yapay zekâ kullanımı ve kaynakça
Üretken yapay zekâ dosya düzeni, algoritma taslağı ve test/deney iskeletinin gözden geçirilmesinde kullanıldı. Nihai kod test edildi; 100 rastgele örnek, gerçek seçim çıktısı ve hızlı CSV sonucu kontrol edilerek rapora aktarıldı. Tam deney komutu teslimden önce çalıştırılmalı ve oluşan grafik/CSV sonuçları bu rapordaki hızlı ölçüm tablosunun yerine eklenmelidir.

1. T. H. Cormen et al., *Introduction to Algorithms*, Dynamic Programming ve Greedy Algorithms bölümleri.
2. R. Sedgewick ve K. Wayne, *Algorithms*, Knapsack Problem bölümü.
