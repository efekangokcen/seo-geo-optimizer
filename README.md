# SEO & GEO Optimizer · Studio

Türkçe bir Codex becerisi. Kaydırdıkça parçalarına ayrılan bir ürün modeli, bağlantılı blog yazıları, teknik SEO denetimi ve ChatGPT görünürlük ölçümünü aynı projede bir araya getirir.

## İlk deneme

Python 3.9 veya üzeriyle bu deponun kökünde çalıştır.

```sh
python scripts/studio.py init proje
python scripts/studio.py build proje/project.json dist
python scripts/audit.py dist --origin https://sonora.example --preview
```

**`dist/index.html` dosyasını aç.** Grafit, kum veya gece mavisi rengini seç. Modeli sürükle ya da klavyenin yön tuşlarıyla döndür. Kaydırdıkça önce kulak yastıklarını, ardından gövdeden ayrılan bobini ve diyaframı incele. Ses demosu tarayıcıda üretilen kısa bir stereo dizidir. Bir kulaklığın gerçek ses kalitesini ölçmez.

Sonora kurgusal bir tasarım örneğidir. Örnek alan adları `noindex` ile üretilir. Önizleme denetiminde bu uyarılar beklenir. Bu örnekteki model görsel anlatım için sadeleştirilmiştir.

## Kendi projen

Codex için depo klasörünü `~/.codex/skills/seo-geo-optimizer` konumuna yerleştir. Yeni sohbette ihtiyacına göre bir komut ver.

```text
$seo-geo-optimizer Bu kahve makinesi için özgün bir lansman sitesi yap.
Kaydırırken öğütücü, su haznesi ve demleme grubunu ayrı göster.
İki bakım rehberi ile bir karşılaştırma yazısı oluştur. Mobilde test et.
```

```text
$seo-geo-optimizer Mevcut sitemi ve sorgu verilerimi incele.
Hangi yazıları geliştirmeliyiz? İlk kümeyi uygula, iç bağlantıları
kur ve yaptığın değişiklikleri test et. Canlıya yayınlama.
```

| Düzenlenecek dosya | İşlev |
| --- | --- |
| [project.json](assets/project.json) | Marka, kök adresi, aksiyon, özellikler, iki sahne ve blog verisi |
| [motion.js](assets/motion.js) | Three.js geometrisi, malzemeler, kamera, ses ve dokunma davranışı |
| [skin.css](assets/skin.css) | Tipografi, mobil görünüm, sahne yerleşimi ve azaltılmış hareket |
| [studio.py](scripts/studio.py) | HTML, yazı rotaları, SVG kapaklar, canonical, Open Graph, JSON-LD, robots ve sitemap üretimi |
| [İçerik rehberi](references/editorial.md) | Sorgu analizi, özgün kanıt, içerik kümeleri ve dönüşüm takibi |

`init` komutu düzenlenebilir proje kopyası oluşturur. Bu kopyada `brand`, `name`, `origin`, `cta`, `specs`, `chapters` ve `posts` alanlarını değiştir. Her yazıda benzersiz bir `slug` ve başka bir yazıyı gösteren `related` kullan. İsteğe bağlı `author` alanına gerçek yazarı ekle. Her derlemede boş çıktı klasörü seç.

- **Özel görsel** için proje klasörüne ürün fotoğrafını koy ve `media` alanına örneğin `urun.webp` yaz. Bu mod Three.js indirmez. Başka bir ürünü üç boyutlu göstermek için o ürüne uygun geometri veya model gerekir.
- **Kulaklık sahnesi** için `media` değeri `headphones` olmalı. İlk derlemede npm üzerinden [Three.js 0.160.1](https://www.npmjs.com/package/three/v/0.160.1) indirilir, arşiv doğrulanır ve MIT lisansıyla çıktıya kopyalanır. Yerel arşiv için build komutuna `--archive three-0.160.1.tgz` ekle. Üretilen site çevrimdışı da açılır.
- **Yayın** için gerçek HTTPS kök adresi ve doğrulanmış içerik kullan. Üretici alan adı kökünde sunulan statik sayfaları hedefler. Alt dizin veya özel rotalar için URL üretimini uyarla. Üretim kontrolünde `--preview` kullanma. Mevcut sitenin robots kurallarını koru.

## Denetle ve ölç

```sh
python scripts/audit.py dist --origin https://site.com --queries sorgular.csv
python scripts/measure.py observations.csv
```

İlk araç statik HTML'deki bağlantıları, erişim derinliğini, başlıkları, görsel açıklamalarını, yapılandırılmış veri sözdizimini ve site haritasını inceler. Hatalar varsa 1 koduyla çıkar. Sunucu yanıtlarını veya Google'ın dizinini sorgulamaz. İsteğe bağlı sorgu dosyası aynı dönemden `query,page,clicks,impressions,position` sütunlarını bekler. 4–20 ortalama konumdaki sorguları ve birden fazla URL'de görünen sorguları incelemeye sunar.

İkinci araç [kaydedilmiş yanıtları](SKILL.md#önerileri-ölç) gün, pazar, mod ve markalı/markasız sorguya göre gruplar. Markanın anılması, sitesinin kaynak gösterilmesi ve açıkça önerilmesi ayrı sayılır. ChatGPT'ye otomatik istek göndermez. Örneklem sonuçlarını gerçek müşteri talepleriyle birlikte değerlendir.

[OpenAI tarayıcıları](https://developers.openai.com/api/docs/bots) · [ChatGPT Business Hub](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt) · [Google AI arama rehberi](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
