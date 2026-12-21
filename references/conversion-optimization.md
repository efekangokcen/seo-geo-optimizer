# Dönüşüm deneyleri

```sh
python3 scripts/experiments.py examples/experiments.csv
```

Önce hedef URL'yi ve mevcut marka vaadini incele. Müşterinin tereddüdünü, görünür kanıtı, ana eylemi ve mobil sürtünmeyi yaz. Tıklama ve nitelikli talebi ayrı değerlendir. Geçmişte talep getiren mesajı belirle. Veri yoksa ilk öneriyi hipotez say.

Tek bir değişken için mevcut metni ve iki özgün alternatif üret. Örneğin teklif formu ölçü kabul ediyorsa “Teklif al”, “Ölçülerimle teklif iste” ve “Projem için fiyat sor” seçeneklerini karşılaştır. Formun veya ürünün sunmadığı bir avantajı vaat etme. Başlık deneyinde CTA ve görseli sabit tut.

[Örnek deney](../examples/experiments.csv) her deney ve segment için control ile en az bir varyant kullanır. Aynı dönem, tek hedef ve tek değişken gerekir. visitors benzersiz katılımcı, converted hedefe ulaşan benzersiz katılımcıdır. Kişisel veri ekleme. Araç dönüşüm yüzdesini ve kontrole göre yüzde puan farkını verir. Bu fark tek başına istatistiksel karar sağlamaz.

Test başlamadan hedef ölçüyü, gerekli örneklemi, eşzamanlı rastgele dağılımı, bitiş ölçütünü ve form hatası gibi koruma ölçülerini belirle. Önce-sonra gözlemini A/B sonucu gibi sunma. Trafik kaynağı ve dönem değişimini kontrol et. Düşüş görülürse önce ölçümü, sonra mesajı incele. Sonuçta sürdür, yeniden dene veya geri al kararının gerekçesini yaz. Yayına alma veya reklam harcaması için kullanıcının yetkisini aşma.
