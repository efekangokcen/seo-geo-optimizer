# Yerel görünürlük ve profil incelemesi

```sh
python3 scripts/maps.py examples/grid.csv --profiles examples/profiles.csv
```

[Ölçüm dosyası](../examples/grid.csv) için sabit koordinatlara kalıcı point kodu ver. Aynı dil, konum, saat aralığı ve cihazla gerçek gözlemleri veya yetkili bir sağlayıcının dışa aktarımını kullan. Örneğin üç ticari sorgu için 7×7 ağ seçilebilir. Nokta aralığını hizmet alanına göre belirle. Veri yoksa hayali konum üretme.

- depth bakılan sonuç sayısıdır. found için 1 ile depth arasında gerçek sıra gir. absent kontrol edilmiş ama görünmemiş demektir. error başarısız ölçümdür. Son ikisinde rank boş kalır. İlk üç oranı geçerli noktalar üzerinden hesaplanır. Dönem değişiminde yalnızca aynı şube, sorgu ve derinlikteki ortak geçerli noktaları kullan. Kayıp noktaları haritada incele.
- [Profil dosyası](../examples/profiles.csv) isteğe bağlıdır. Aynı şube grubunda işletmeyi ve üç gerçek rakibi ayrı business değerleriyle sakla. Kategori, toplam yorum ve dönemler arası net farkları incele. Performans sütunları eşit süreli dönemlere ait olmalı. Bilinmeyen boş kalsın. Arama tıklamasını gerçekleşmiş görüşme veya nitelikli taleple karıştırma.
- Mağaza ve hizmet bölgesi ayrımını doğrula. Gerçek ad, doğru ana kategori, hizmetler, özel gün saatleri, görünür telefon, açık adres uygunsa adres, şube bağlantısı ve bağımsız kayıtlardaki çelişkileri tabloya koy. Gizli adresi yayınlama. Profil bağlantısını örneğin ?utm_source=google&utm_medium=organic&utm_campaign=gbp&utm_content=merkez ile izle. Yönlendirmede etiketleri, temiz canonical adresini ve mobil tel bağlantısını kontrol et.
- Tüm uygun müşterilere tarafsız bir taslak öner. “Deneyiminizi paylaşmak ister misiniz? Görüşünüzü buraya yazabilirsiniz.” İndirim, anahtar kelime telkini veya memnuniyet filtresi kullanma. Yanıtta kişisel ayrıntı açıklama. Örneğin “Geri bildiriminiz için teşekkür ederiz. Konuyu inceleyebilmemiz için lütfen işletme hattından bize ulaşın.”
- İstenirse haftalık içerik planı ver. Gerçek proje, sık sorulan soru, ekip veya süreç, güncel hizmet duyurusu şeklinde dört haftalık bir döngü kur. Her biri için izinli görsel ve ilgili eylemi belirt. 30 günde profil ve ölçüm, 60 günde yerel kanıtlar ve içerik, 90 günde aynı noktalar ve nitelikli talepleri karşılaştır. İşletmeye özgü olmayan ilçe sayfası açma.

[Google yerel sıralama](https://support.google.com/business/answer/7091?hl=tr) · [Performans tanımları](https://support.google.com/business/answer/9918094?hl=tr)
