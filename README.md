# 0/1 Sırt Çantası Problemi

```bash
python -m unittest -v test_knapsack.py
python experiments.py --repetitions 5 --output results
python real_selection.py
```

Deney komutu gerçek ölçümleri `results/measurements.csv` ve teorik oranları
`results/theoretical_ratios.csv` dosyalarına yazar; iki veri türü için grafikleri
aynı `results` klasöründe üretir.
