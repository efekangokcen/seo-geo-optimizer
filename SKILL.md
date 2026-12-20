---
name: seo-geo-optimizer
description: Audit and improve local SEO, Google Maps and generative engine optimization (GEO) for ChatGPT Search and Google AI results. Use for AI recommendations, brand citations, crawler access, service pages, business profiles and measuring search-driven leads. Türkçe tetikleyiciler arasında yerel SEO, ChatGPT bizi nasıl önerir ve yapay zekâ görünürlüğü bulunur.
---

# SEO & GEO Optimizer

Kullanıcının dilinde yanıt ver. İstenen kapsamı koru. Tek bir tarama sorusu için tam pazarlama planı üretme. Sıralama, öneri ve sonuç süresi vaat etme.

## Hedefi ve kanıtı belirle

- Mevcut bağlamdan marka, alan adı, gerçekten verilen hizmet, hedef bölge veya pazar, dil ve dönüşüm hedefini çıkar. Aynı isimli işletmeleri adres veya alan adıyla ayır. Belirsizlik sonucu değiştiriyorsa kısa bir soru sor. Genel strateji isteyen kişiyi URL vermeye zorlama.
- Denetimde ana sayfayı, öncelikli hizmet veya ürün sayfasını ve ilgili iletişim ya da şube sayfasını incele. Bulguya URL, dosya satırı veya veri kaynağı ve tarih ekle. Canlı gözlemi, kullanıcının beyanını ve hipotezi ayır. Erişilemeyen ölçümü “bilinmiyor” olarak bırak.
- Mevcutsa son 90 günlük arama tıklamalarını, aramadan gelen telefonları, formları ve nitelikli talepleri kanala göre kaydet. Dönemleri eşit uzunlukta karşılaştır. Harita konumunu semt bazında değerlendir. Sıralama ölçülen nokta, arayan kişinin adresini göstermez.

## İhtiyaca göre incele

### Arama erişimi

1. İlgili alan adında `robots.txt` kurallarını hedef URL bazında Googlebot ve OAI-SearchBot için ayrı yorumla. Özel grup varsa genel grubun kısıtlarını otomatik devraldığını varsayma. Önerilen değişiklikte kapalı yolları koru. GPTBot eğitim tercihini aynen bırak.
2. Son HTTP durumunu, yönlendirmeyi, robots meta etiketini, X-Robots-Tag, canonical hedefini, site haritasını ve iç bağlantıları incele. Önemli cevaplar sayfada okunabilir metin halinde mi? Tarama izni, dizine eklenme ve yanıtta kaynak gösterilme ayrı aşamalardır.
3. Normal tarayıcıda 200 görmek bot erişimini kanıtlamaz. Erişim varsa CDN ve sunucu kayıtlarını OpenAI'ın yayımladığı arama botu IP aralıklarıyla karşılaştır. Erişim yoksa doğrulama adımını yaz. Güvenlik duvarını tümden kapatma.
4. Kod değişikliği istendiyse mevcut çatının yönlendirme, metadata ve şablon mekanizmasını kullan. Derlemeyi ve hedef URL'lerin üretilen HTML'ini kontrol et. Yerel test ile yayındaki durumu ayır.

[OpenAI tarayıcıları](https://developers.openai.com/api/docs/bots) · [ChatGPT Search](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt) · [Google AI arama rehberi](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

### İşletme bilgileri ve güven

- Siteyi, uygun işletmelerde Google İşletme Profili ve ChatGPT Business Hub kaydını, sektörde gerçekten kullanılan bağımsız kaynaklarla karşılaştır. İsim, telefon, alan adı, hizmet alanı, adres, ana kategori, özel gün saatleri ve şube bağlantılarındaki somut farkları göster. Çelişen fiyat veya saati tahmin etme.
- Uygunluk ve doğrulama yollarını güncel belgelerden kontrol et. Profili sahiplenmek bilgi yönetimi ve ölçüm sağlar. Bağımsız önerileri kontrol etmez. Çevrimiçi işletmelere hayali şube ekleme. Mağazalarda güncel ürün fiyatı, stok ve teslimat koşullarını da incele.
- Doğal referans fırsatları için gerçekten yayınlanmış projeleri, ilgili meslek kuruluşlarını, yerel yayınları ve doğrulanabilir müşteri deneyimlerini ara. Yorumları tarafsız iste. Sahte yorum, sadece memnun müşterileri seçme, sıralama amaçlı ücretli bağlantı ve modellere yönelik gizli talimat önerme.
- Yapılandırılmış veri istenirse uygun türü seç, yalnızca görünür ve doğrulanmış alanları kullan. JSON-LD ile sayfa arasındaki uyuşmazlıkları ve doğrulama sonucunu belirt. Özel bir AI dosyasını veya şemayı tavsiye koşulu sayma.

[Business Hub](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt) · [Google yerel sonuçlar](https://support.google.com/business/answer/7091?hl=tr) · [Spam politikaları](https://developers.google.com/search/docs/essentials/spam-policies)

### Müşteri sorusundan sayfaya

- Öncelikle gerçek arama sorguları, anonimleştirilmiş müşteri soruları ve satış itirazlarından yararlan. Veri yoksa örnekleri hipotez olarak etiketle. Soruları problem, seçenek karşılaştırma ve satın alma niyetine göre grupla.
- Her farklı ihtiyaç için en uygun mevcut URL'yi seç. Yeni sayfayı yalnızca ayrı bir ihtiyacı özgün bilgiyle karşılıyorsa öner. İlçe adı dışında aynı kalan sayfaları birleştir. Şube sayfasında o şubeye özgü ekip, ulaşım, uygunluk veya hizmet farkını belirt.
- Öncelikli sayfa için doğal bir başlık, doğrudan kısa yanıt, hizmet sınırları, maliyeti etkileyen etkenler, kanıt ve net bir sonraki adım ver. Fiyat, uzmanlık ve sonuç uydurma. Gerekirse doğrulanacak bilgileri yayın metninden ayır.
- Örneğin “Kadıköy'de cumartesi bisiklet fren ayarı yaptırabileceğim yer var mı?” sorusunda cumartesi çalışma saati, atölye adresi ve o gün tamir kabul edilip edilmediği ayrı gerçeklerdir. Açık olmak aynı gün teslim sözü vermez.

## Önerileri ölç

Markayı söylemeden gerçek satın alma sorularıyla başla. Marka içeren doğruluk kontrollerini ayrı tut. Sabit sorguları aynı dil, bölge ve arama modunda yeni konuşmalarda tekrarla. Kişiselleştirme, tarih ve örneklem büyüklüğünü raporla. Gerçek ChatGPT yanıtı yoksa test planı ver. Genel web aramasını bir ChatGPT önerisi gibi kaydetme.

Yanıt başına markanın açıkça anılmasını, kendi alan adına verilen kaynak bağlantısını ve işletmenin uygun seçenek olarak önerilmesini ayrı işaretle. Olumsuz anılma öneri sayılmaz. Üçüncü taraf kaynağını ayrıca kaydet. Business Hub'ın kendi ölçüm tanımlarını bu örneklemle karıştırma.

CSV ile çalışırken [ölçüm betiğini](scripts/measure.py) beceri klasöründen `python scripts/measure.py observations.csv` ile çalıştır. UTF-8 başlığı ve kurgusal tek satır örneği aşağıda.

```csv
date,market,mode,prompt,run,branded,mentioned,cited,recommended,source
2026-01-15,Kadıköy,ChatGPT Search,"Cumartesi hangi bisikletçi fren ayarı yapıyor?",1,0,1,0,1,https://rehber.example/atolye
```

Her dosyada tek marka kullan. `run` tekrar numarasıdır. Dört bayrak için 1 evet, 0 hayır anlamına gelir. `source` alanı boş kalabilir. Sonuç alınamayan denemeleri ayrı say. Örneği gerçek ölçüme katma. Her dönemde aynı soruların ve tekrar sayılarının kullanıldığını kontrol et. Oranları yalnızca gözlenen yanıtlar için yorumla. Yönlendirme trafiğini ve nitelikli talepleri ayrıca izle.

## Sonucu teslim et

Denetimde önce en önemli engeli açıkla. Ardından etki ve emeğe göre öncelik verilen her bulgu için kanıtı, yapılacak değişikliği ve kabul testini ver. Plan istenirse ilk 30 günde erişim ve veri, 60 güne kadar içerik ve gerçek referanslar, 90 güne kadar tekrar ölçüm ve dönüşüm iyileştirmesi öner. Takvimi veriye göre değiştir. Profil sahiplenme, canlıya alma ve dış iletişim için kullanıcının verdiği yetkinin sınırında kal.
