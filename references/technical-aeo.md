# Canlı arama erişimi

```sh
python3 scripts/live_audit.py https://site.example/hizmet --expect "Montaj kapsamı"
```

Örnek alan adını hedefle değiştir. Komut herkese açık HTTPS sayfasını ve robots.txt dosyasını okur. Aynı kökte beş yönlendirmeye kadar izler. Farklı kökte durursa hedefin kapsamını doğrula. İlk 2 MiB incelenir. truncated işaretli veride kesin eksiklik iddia etme. Ağ hatasını sıralama sorunu sayma.

1. Her adımda Googlebot, OAI-SearchBot, PerplexityBot ve Claude-SearchBot için ortak robots kurallarının tahminini incele. Özel ve tekrarlanan grupları, en uzun eşleşmeyi ve genel grubu kontrol et. 404/410 için kısıt bulunmadığı varsayılır. Diğer belirsiz yanıtlarda null döner. Sağlayıcı önbelleği, özel kurallar ve farklı bot yanıtları sonucu değiştirebilir. Eğitim tercihlerini koru.
2. Sahibi olduğun veya test yetkin bulunan sayfalarda gerekirse --simulate OAI-SearchBot ekle. Başka bir bot için seçeneği tekrarla. Simülasyon yalnızca User-Agent değiştirir. Kapalı veya belirsiz yolda durur. 403/429, güvenlik ekranı ve yönlendirmeleri karşılaştır. Engel varsa aşmaya çalışma. Gerçek erişimi CDN ve sunucu kayıtlarında sağlayıcının desteklediği yöntemle doğrula. Bir User-Agent etiketi tek başına kanıt sayılmaz.
3. robots alanı X-Robots-Tag yanıtıdır. meta, canonicals, empty_html ve answer_found sonuçlarını ilk HTML ve tarayıcıdaki görünür içerikle karşılaştır. Metin taraması CSS görünürlüğünü çözmez. Gerekirse SSR veya statik üretimle cevabı ve bağlantıyı ilk HTML'e taşı. Arama motoru dizin durumunu ve kaynak kullanımını ayrı ölç. Yalnız bot için içerik üretme.

[Google](https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt) · [OpenAI](https://developers.openai.com/api/docs/bots) · [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) · [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)
