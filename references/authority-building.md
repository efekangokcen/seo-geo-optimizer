# Bağımsız yayın ve bağlantı fırsatları

```sh
python3 scripts/authority.py examples/authority.csv --market TR --sector taş
```

[Örnek adaylar](../examples/authority.csv) kurgusaldır. Gerçek adaylar için hedef müşterinin aradığı sorularda hangi bağımsız yayınların göründüğünü ve [yanıtlarda kaynak olan sayfaları](citations.md) incele. Yerel hizmette oda üyelikleri, üreticinin yetkili bayi sayfaları ve yerel projelere bak. Yazılımda G2, Capterra, Product Hunt, ilgili teknik topluluklar ve gerçekten kullanılan ürün dizinlerini değerlendir. Pazar ve sektör için tam eşleşme kullan.

Her URL'yi aç. Hedef müşteriye ulaşıyorsa audience=yes, alakasızsa no, doğrulanamıyorsa unknown yaz. Editoryal koşulları değerlendir. risk=clear, spam veya unknown seç. evidence alanına gözlenen gerekçeyi ekle. Aynı dönemden yönlendirmeleri, nitelikli talepleri ve rakip için gözlenen kaynak sayısını ayrı gir. Bilinmeyen değerleri boş bırak.

Araç uygun adayları review, eksik kanıtı verify, alakasız veya spam adayları exclude olarak ayırır. Önce gözlenen nitelikli talepleri, sonra rakip atıflarını ve yönlendirmeleri inceler. En uygun adaylar için özgün katkı, kanıt, hedef sayfa ve ölçüm öner. Sırf alan adı puanı için listeleme, kopya yayın veya ücretli sıralama bağlantısı önerme. Üyelik, iletişim ve yayın adımlarını verilen yetkiyle sınırla.

[Google spam politikaları](https://developers.google.com/search/docs/essentials/spam-policies)
