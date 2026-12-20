# SEO & GEO Optimizer

Google'da bulunmak ve ChatGPT'de önerilmek isteyen işletmeler için Türkçe bir Codex becerisi. Bir siteyi inceler, müşterilerin sorularıyla sayfaları eşleştirir ve hangi değişikliğin nasıl sınanacağını gösterir.

> **Örnek** · “Kadıköy'de cumartesi fren ayarı yapan bisikletçi önerir misin?” sorusu için mağazanın açık olması yeterli bilgi vermeyebilir. Servisin cumartesi çalıştığı, randevu koşulları ve teslim süresi ayrı ayrı doğrulanır.

## Kullanım

[SKILL.md](SKILL.md) dosyasını içeren klasörü `seo-geo-optimizer` adıyla Codex'in beceri dizinine kopyala. Varsayılan konum `~/.codex/skills/seo-geo-optimizer/`. Yeni bir Codex sohbetinde aşağıdaki örneklerden birini kendi sitene uyarla.

```text
$seo-geo-optimizer https://example.com için ChatGPT Search erişimini ve Google görünürlüğünü incele. İlk üç düzeltmeyi kanıt ve testleriyle ver.
```

```text
$seo-geo-optimizer Kadıköy'deki bisiklet atölyem için beş markasız müşteri sorusu hazırla. Mevcut sayfalarla eşleştir ve en önemli sayfa için bir taslak yaz.
```

```text
$seo-geo-optimizer Bu projedeki robots.txt ve canonical sorunlarını düzelt. Mevcut eğitim botu tercihlerine dokunma. Değişiklikleri yerelde test et.
```

## Öneri oranını ölçme

[Ölçüm aracı](scripts/measure.py) daha önce kaydettiğin yanıtları yerelde işler. ChatGPT'ye istek göndermez. Python 3.9+ yeterlidir. [CSV örneği ve alan tanımları](SKILL.md#önerileri-ölç) becerinin içindedir.

```sh
python scripts/measure.py observations.csv
```

Sonuçlar gün, pazar, arama modu ve soruda marka geçip geçmediğine göre ayrılır. Her grupta yanıt sayısı, farklı soru sayısı ve üç ayrı oran bulunur.

| Ölçüm | Hangi durumda sayılır? |
| --- | --- |
| `mentioned` | Yanıt işletmenin adını veriyor. |
| `cited` | Yanıt işletmenin kendi sitesini kaynak gösteriyor. |
| `recommended` | Yanıt işletmeyi ihtiyaca uygun bir seçenek olarak açıkça öneriyor. |

Örneğin on markasız yanıtta marka dört kez anılıp iki kez önerildiyse gözlenen öneri oranı %20 olur. Bu oran yalnızca o örneklemi temsil eder. Gerçek iş etkisini görmek için siteye gelen ziyaretleri ve nitelikli talepleri ayrıca ölç.

## Kapsam

Beceri, yetki ve veri varsa canlı sayfaları ve profilleri inceler. Erişemediği verileri açıkça belirtir. Sıralama veya öneri garantisi vermez. Profil sahiplenme ve yayınlama işlemleri ayrıca yetki gerektirir.

[OpenAI arama botları](https://developers.openai.com/api/docs/bots) · [ChatGPT işletme profilleri](https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt) · [Google yerel sıralama](https://support.google.com/business/answer/7091?hl=tr) · [Google AI arama rehberi](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
