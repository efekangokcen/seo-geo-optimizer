# Sorgu analizi ve alt sorular

```sh
python3 scripts/opportunities.py examples/queries.csv --brand Atölye --min-position 8 --max-position 15
python3 scripts/fanout.py "Granit tezgâh" --alternative "kuvars" --need "yoğun kullanılan mutfak" --page https://atolye.example/tezgah
```

[Örnek veri](../examples/queries.csv) gerçek bir dışa aktarımın yerine geçmez. Tek mülk ve dilde query, page, clicks, impressions, position satırları kullan. UTF-8, virgül ayırıcı ve ondalık nokta kullan. Aynı satırda country, device, period, appearance varsa ayrı değerlendir. Bu sütunlar yoksa aynı ülke, cihaz, dönem ve sonuç türüne ait veriyi önce ayır. Toplam sorgu ve sayfa tablolarını birleştirme.

- Marka varyantları için --brand, sektörel soru terimleri için --term tekrarlanabilir. Marka girilmezse sınıf bilinmez. Türkçe sözcük eşleşmelerini gözden geçir. --min-words 8 uzun ifadeleri süzer. Kısa soruları da ayrıca incele.
- Aynı sorgu ve URL için gösterim ağırlıklı konum hesaplanır. Aynı yuvarlanmış konum ve marka sınıfındaki diğer satırların toplam tıklama/gösterim oranı kıyastır. Varsayılan --min-peers 3. Karşılaştırmayı düşük hacimde ihtiyatla yorumla. Görüntüleme filtresi varsayılan 1–20. Niyet ve düşük göreli CTR birer inceleme sinyalidir.
- Önce mevcut sayfanın başlığını, cevabını ve iç bağlantılarını oku. Zaten cevap varsa sonuç metnini incele. Aynı niyette birden fazla URL için [editoryal rehberi](editorial.md) uygula.
- Fanout taslaklarına hedef müşterinin diliyle alternatif, kısıt, maliyet ve uygun olmadığı durumları ekle. Bunlar arama motorunun iç sorgularını göstermez. Gerçek itirazlar ve anonim sorularla doğrula, tekrarları birleştir. Her soruya kanıt, hedef sayfa, sonraki eylem ve başarı ölçüsü ata. Bir sayfanın cevaplayabileceği sorular için ayrı URL açma.

## Yazı bileşenleri

[Örnek bölüm](../examples/section.json) nesnesini yazının sections dizisine ekleyebilirsin. Mevcut başlık-paragraf çiftleriyle birlikte çalışır. heading ve answer gerekli. İsteğe bağlı table için caption, en az iki columns ve aynı genişlikte rows kullan. İlk sütun satır başlığı olur. limit uygunluk sınırıdır. sources listesindeki her kaynak label ve HTTPS url taşır. checked yalnızca gerçek doğrulama tarihidir. Kurgusal örneği yayına çıkarma. Statik çıktıda tablonun, kaynakların ve mobil kaydırmanın çalıştığını doğrula.
