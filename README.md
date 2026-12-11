# 0/1 Sırt Çantası Problemi – Algoritma Analizi

Bu klasör teslim için hazırlanmıştır. Öğrenci bilgileri raporun kapak bölümünde yer almaktadır.

## Dosyalar

- `knapsack.py`: Kaba kuvvet, açgözlü, budamalı geri izleme, memoization ve tablo tabanlı DP.
- `test_knapsack.py`: Küçük örneklerde 100 rastgele doğrulama testi ve karşı örnek testleri.
- `experiments.py`: İlişkisiz/güçlü ilişkili veri üretimi, süre ölçümü, CSV ve grafik üretimi.
- `real_selection.py`: En az 30 gerçek eşya seçeneğiyle uygulama ve açgözlü/optimal karşılaştırması.
- `report.md`: Deney sonuçları, oranların yorumu, gerçek seçim çıktısı ve teslim kontrol listesini içeren rapor.
- `results/ratio_measurements.csv`: Ölçülen sürenin beklenen `n·2^n`, `n log n` veya `nW` fonksiyonuna oranları.

## Çalıştırma

```bash
python -m unittest -v test_knapsack.py
python real_selection.py
python experiments.py --quick
```

Tam deneyler, özellikle kaba kuvvet ve geri izleme için çok uzun sürebileceğinden ayrı çalıştırılmalıdır:

```bash
python experiments.py --full --repetitions 5 --output results
```

Tam deneyde büyük `n` değerleri greedy ve DP için, üstel yöntemler ise `n≤20` için ölçülür;
bu seçim kaba kuvvet `n≤25` ve geri izleme `n≤50` üst sınırlarını aşmaz. Deney tamamlandığında
`measurements.csv` yanında talimatın istediği süre/beklenen-fonksiyon oranlarını içeren
`ratio_measurements.csv` da oluşturulur.

Grafik üretimi için `matplotlib` gerekir; algoritmaların kendisi yalnızca Python standart kütüphanesini kullanır.

> Akademik dürüstlük: Kodun çalışma mantığını ve rapordaki yorumları kendi cümlelerinizle gözden geçiriniz. Yapay zekâ desteği aldıysanız raporun ilgili bölümünde belirtiniz.
