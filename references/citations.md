# Yanıtlarda kaynak ve rakip takibi

```sh
python3 scripts/citations.py examples/answers.csv --sources examples/sources.csv --insights examples/insights.csv
```

Tek marka ve dil kullan. [Yanıtlar](../examples/answers.csv) eski measure.py biçiminde. [Kaynaklar](../examples/sources.csv) ve [Insights](../examples/insights.csv) isteğe bağlı.

1. Varsa müşteri sorularından sabit bir liste seç. Motor, arama modu, dil, arayüz veya API bilgisini birlikte `mode` alanına yaz. Aynı pazarda yeni sohbetlerle aynı tekrarları yap. Erişimin olan ChatGPT, Gemini, Perplexity gibi ürünlerde gerçek yanıtları tarih ve tekrar numarasıyla kaydet. Özel veriyi çıkar. Sonuç alınamayan denemeleri ayrıca say. Kullanıcı istemedikçe ücretli sorgu veya zamanlanmış iş başlatma.
2. Yanıt başına bir kayıt tut. Çoklu bağlantı için date, market, mode, prompt ve run ile her URL'yi eşleştir. `kind` değerleri own, competitor, independent, unknown. Marka adı geçen bağımsız rehber hâlâ bağımsızdır. `source` içindeki tek bağlantıyı yeniden sınıflandırmak için sources.csv içinde aynı URL'yi kullan. İsteğe bağlı claim, checked, gap, target alanlarına desteklenen iddiayı, doğrulama gününü, eksik bilgiyi ve hedef sayfayı yaz.
3. Aynı alan adına giden birden çok URL, yanıt başına bir alan adı gözlemidir. Çıktıdaki change aynı tekrar kümesiyle bir önceki gözlem tarihini karşılaştırır. Farklı soru kümelerini veya eksik kaynak kayıtlarını topluca kıyaslama. Kayıtsız kaynaklar değişimi yanıltabilir. Tek yanıtı eğilim sayma.
4. Rakibin kaynaklarını aç. İddiayı doğrula, kendi sayfandaki kapsamla karşılaştır. Her önemli açık için soru → kaynak → kanıt → hedef URL → değişiklik → tekrar ölçüm tarihi ver. İlgili dış yayınlar için [kaynak değerlendirmesini](authority-building.md) uygula. Aynı soruları örneğin bir hafta sonra tekrar ölç.
5. [Google Insights](https://support.google.com/webmasters/answer/16308503) kartı varsa dönem, mülk, sorgu grubu, gösterimler ve pay bandını ayrı aktar. Bantlar 0-20, 20-40, 40-60, 60-80, 80-100. Eksik pay boş kalır. Bu oranı manuel yanıtlara ekleme ve aralıktan kesin değer çıkarma.
