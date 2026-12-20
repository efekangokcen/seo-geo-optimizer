# SEO & GEO Optimizer · Studio

Codex için sektöre özel 3B web tasarımı, animasyon, içerik ve arama görünürlüğü becerisi. İşletmeni tarif et. Codex hangi nesneyi veya süreci göstereceğini belirler, geometriyi ve hareketleri kodlar, sayfaları oluşturur ve tarayıcıda sınar.

## Kendi sektöründe kullan

Depoyu `~/.codex/skills/seo-geo-optimizer` konumuna yerleştir. Yeni bir Codex sohbetinde kendi işletmeni ve hedefini yaz.

```text
$seo-geo-optimizer Özel tasarım masa lambaları üretiyoruz.
Yeni modelimiz için üç boyutlu bir site oluştur. Kaydırınca iki
mafsal hareket etsin, başlık eğilsin ve gün batımında ışık yansın.
Mekanizmayı göster, telefonda test et, projeyi çalışır halde teslim et.
```

```text
$seo-geo-optimizer Bir lojistik şirketiyiz. Depodan kapıya teslimatı
anlatan özgün bir 3B sahne oluştur. Rota üzerindeki aktarma noktaları
sırayla açılsın. Teklif akışı ve iki bağlantılı rehber ekle.
```

Her sektör için ayrı tasarım oluşturabilirsin. Hazır örneği olmayan bir işte Codex yeni bir Three.js sahnesi, kaydırma davranışı, görsel tema ve statik alternatif yazar. Kullanıcıya ait teknik çizim yoksa model kavramsal olur.

## Hazır sahneler

| Seçenek | Görsel ve hareket | Tasarım |
| --- | --- | --- |
| `architecture` | Katları ve çatısı ayrılan avlulu ev | Teknik çizim ızgarası ve asimetrik yerleşim |
| `fragrance` | Yivli şişe, açılan kapak ve yakın çekim | Sıcak tonlar ve serif başlıklar |
| `cloud` | Veri düğümleri ve ayrılan sunucu katmanları | Gece mavisi zemin ve ışıklı çizgiler |
| `wind` | Kıyı maketi, hareketli rotorlar ve yukarıdan görünüm | Açık gökyüzü ve saha notları |
| `audio` | Renk seçenekleri, açılan kulaklık ve ses demosu | Önceki Sonora örneğiyle uyumlu |

Python 3.9+ ile depo kökünde deneyebilirsin.

```sh
python scripts/studio.py init ornek --sector architecture
python scripts/studio.py build ornek/project.json dist
python scripts/audit.py dist --origin https://architecture.example --preview
```

`dist/index.html` dosyasını aç. Sayfayı kaydır, modeli sürükle veya yön tuşlarını kullan. Home tuşu elle verdiğin açıyı sıfırlar. Örnek alan adları noindex ile derlenir. Her yeni derlemede boş bir hedef kullan.

## Yeni bir sahne geliştirme

```sh
python scripts/studio.py init yeni --sector "mobilya" --brand "Atölye"
```

Bu komut proje iskeletini açar. Özel sektörlerde yaratıcı üretimi [Codex becerisi](SKILL.md) yapar. Komut satırı aracı tek başına serbest metinden 3B nesne üretmez. Derleyici, eksik bir projeyi başka bir sektörün içeriğiyle doldurmaz.

| Proje dosyası | İşlev |
| --- | --- |
| `project.json` | Marka, metinler, sahne sayısı, menü, isteğe bağlı yazılar, dönüşüm hedefi ve SEO verisi |
| `scene.js` | Projeye özel geometri ve kaydırma hareketleri. [Çalışan örnekler](assets/models.js) |
| `theme.css` | Tipografi, kompozisyon, duyarlı yerleşim ve renkler. [Tema örnekleri](assets/themes.css) |
| `poster.svg` | WebGL kapalıysa görüntülenecek statik çizim |

[Sahne motoru](assets/stage.js) kamerayı, dokunma ve klavye kontrollerini, azaltılmış hareketi ve yeniden çizimi yönetir. [Derleyici](scripts/studio.py) HTML, canonical, Open Graph, JSON-LD, robots ve sitemap üretir. [İçerik rehberi](references/editorial.md) müşteri sorularını blog yazıları ve ilgili sayfalarla eşleştirir.

Derlemede [Three.js 0.160.1](https://www.npmjs.com/package/three/v/0.160.1) indirilir, arşiv doğrulanır ve MIT lisansıyla çıktıya kopyalanır. Yerel arşivin varsa build komutuna `--archive three-0.160.1.tgz` ekle. Oluşturulan siteler çevrimdışı da açılır.

Canlıya geçmeden önce kurgusal örnekleri ve bağlantıları değiştir, HTTPS kök adresini `origin` alanına yaz ve tekrar derle. Statik üretici alan adı kökünü hedefler. Alt dizinleri ve sunucu kurallarını ayrıca kontrol et.

## Denetle ve ölç

```sh
python scripts/audit.py dist --origin https://site.com --queries sorgular.csv
python scripts/measure.py observations.csv
```

İlk araç statik HTML'deki bağlantıları, erişim derinliğini, başlıkları, görsel açıklamalarını, yapılandırılmış veri sözdizimini ve site haritasını inceler. Hatalar varsa 1 koduyla çıkar. Sunucu yanıtlarını veya Google'ın dizinini sorgulamaz. İsteğe bağlı sorgu dosyası aynı dönemden `query,page,clicks,impressions,position` sütunlarını bekler. 4–20 ortalama konumdaki sorguları ve birden fazla URL'de görünen sorguları incelemeye sunar.

İkinci araç [kaydedilmiş yanıtları](SKILL.md#önerileri-ölç) gün, pazar, mod ve markalı/markasız sorguya göre gruplar. Markanın anılması, sitesinin kaynak gösterilmesi ve açıkça önerilmesi ayrı sayılır. ChatGPT'ye otomatik istek göndermez. Örneklem sonuçlarını gerçek müşteri talepleriyle birlikte değerlendir.

[OpenAI tarayıcıları](https://developers.openai.com/api/docs/bots) · [ChatGPT Business Hub](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt) · [Google AI arama rehberi](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
