"""Editable sector starters. A project owns its scene, theme, fallback and copy."""
import json
import re
import shutil
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
ALIASES = {
    'architecture': ('mimarlık','mimari','architecture'),
    'fragrance': ('parfüm','parfümeri','parfum','fragrance','perfume'),
    'cloud': ('bulut','cloud','hosting','bulut bilişim'),
    'wind': ('rüzgar','rüzgâr','rüzgar enerjisi','rüzgâr enerjisi','wind'),
    'audio': ('kulaklık','headphones','audio')
}


def project(sector, brand):
    def article(slug,tag,title,intro,sub,paragraph,related):
        return dict(slug=slug,tag=tag,title=title,intro=intro,sections=[[sub,paragraph]],related=related)
    if sector=='architecture':
        d=dict(brand=brand or 'Arka Studio', name='Avlu Evi',category='01  /  Konut projesi',accent='#a4431b',
            lead='Dar bir arsada gün ışığına yer açan iki katlı bir kıyı evi. Ahşap gölgelikler, odalarla avlu arasına ince bir sınır çiziyor.',
            alt='Ahşap güneş kırıcılı, havuzlu modern avlu evinin katmanlı maketi',cta=['Proje künyesi','#details'],
            navigation=['Proje','Cephe','Kesit'],journal='Stüdyo notları',explore='Maketi incele',reverse=True,
            specs=[['Proje türü','Konut'],['Aşama','Kavramsal tasarım'],['Kat sayısı','2'],['Malzeme','Ahşap, cam, beton']],
            chapters=[['01 / Cephe','Işığın izinde.','Çıkma, avluya bakan zeminde gölgeli bir geçiş alanı oluşturuyor. Üst kattaki düşey ahşaplar, odalardan bahçeye bakışı çerçeveliyor.','Gölge notları','golge'],
                      ['02 / Kesit','Kat kat yaşam.','Çatı ve üst kat ayrıldığında salonun terasa nasıl açıldığını görebilirsin. Daha sakin odalar, ortak yaşam alanının üzerinde toplanıyor.','Projeyi incele','#details']],
            posts=[article('golge','Malzeme','Cephede gölgeyi nasıl okuruz?','Bir cepheyi tek bir öğle fotoğrafıyla değerlendirmek zor. Aynı açıklığı üç farklı saatte incelemek, gölgenin nasıl yer değiştirdiğini gösterir.','Avlu Evi için bir deney','Maketin sabit bir noktasını seç. Işığı soldan, yukarıdan ve sağdan tutarak çıtaların oluşturduğu gölgeleri çiz. Gerçek uygulamada yerleşimi arsanın yönü, çevre binalar ve mevsimle birlikte değerlendir.','plan'),
                   article('plan','Plan','Bir evde ortak ve özel alanlar','Oda isimlerini kapatıp sokaktan başlayarak eve giren birinin izlediği yolu çiz. Bu çizgi hangi odaların kapısından geçiyor?','Farklı saatlerde aynı güzergâh','Mutfaktan terasa giderken bir çalışma masasının yanından geçmek gündüz önemli olabilir. Aynı rotayı akşam yatak odası açısından değerlendir. Krokinin üzerinde sessiz kalmasını istediğin noktaları işaretle.','golge')])
        icon='<path d="M60 370 252 290 540 367 358 460Z" fill="#adbea4"/><path d="M135 245h340v141H135z" fill="#675447"/><path d="M183 133h255v127H183z" fill="#bfa27a"/><path d="M115 247h385M165 130h297M115 389h385" stroke="#faf6ec" stroke-width="25"/><path d="M215 145v88m45-88v88m45-88v88m45-88v88m45-88v88" stroke="#734529" stroke-width="11"/>'
    elif sector=='fragrance':
        d=dict(brand=brand or 'LORÉA',name='Ambre 07',category='Eau de parfum',accent='#99501d',
            lead='İlk anda turunç kabuğu. Ardından ince bir sedir izi ve tende kalan sıcak amber.',
            alt='Altın yakalı amber renkli cam parfüm şişesi ve yivli siyah kapak',cta=['Koku profili','#details'],
            navigation=['Koleksiyon','Açılış','Dip nota'],journal='Koku defteri',explore='Notaları keşfet',
            specs=[['Aile','Odunsu amber'],['Açılış','Turunç'],['Kalp','Sedir'],['Dip','Amber']],
            chapters=[['01 / Açılış','Turunç esintisi.','Kabuğunu yeni soyduğun bir turuncun keskin, hafif acı kokusunu düşün. Ambre 07 bu canlı dokunuşla açılıyor.','Deneme rehberi','deneme'],
                      ['02 / Dip nota','Sıcak bir iz.','Turunç geri çekilirken kuru sedir belirginleşiyor. En sonda amberin yumuşak, reçinemsi kokusu kalıyor.','Koku profili','#details']],
            posts=[article('deneme','Ritüel','İki kokuyu nasıl karşılaştırırsın?','Her kokuyu ayrı bir deneme kâğıdında değerlendir. Adını ve saati arka tarafa yaz. İlk izlenimini tek cümleyle kaydet.','Bir süre sonra tekrar dene','Kâğıtları birbirinden uzak tut ve daha sonra ilk notlarını okumadan tekrar kokla. Bu kez değişen tarafı yaz. En başta sevdiğin koku ile daha sonra hatırlamak istediğin koku farklı olabilir.','notalar'),
                   article('notalar','Sözlük','Bir parfümde nota ne anlatır?','Nota, algıladığın kokuyu adlandırmanın bir yoludur. Bir notanın adı, şişede o bitkinin doğrudan bulunduğunu tek başına göstermez.','Kendi sözlüğünü kur','“Odunsu” kelimesi sana yeterince açık gelmiyorsa yeni açılmış bir kurşun kalemi ya da ıslak ağaç kabuğunu düşün. Sana en yakın gelen çağrışımı yaz.','deneme')])
        icon='<rect x="180" y="208" width="240" height="300" rx="42" fill="#8f4318"/><rect x="235" y="80" width="130" height="125" rx="12" fill="#271816"/><rect x="250" y="193" width="100" height="20" fill="#d69b43"/><rect x="202" y="275" width="196" height="150" fill="#f9edd6"/><text x="300" y="366" text-anchor="middle" font-size="58" fill="#472718">07</text>'
    elif sector=='cloud':
        d=dict(brand=brand or 'Strata',name='Verinin yolu.',category='Bulut altyapısı',accent='#66f6d4',
            lead='Bir isteğin uygulamadan depolamaya uzanan yolunu izle. Her katmanı ayrı incele, kendi altyapı planını çıkar.',
            alt='Üç katmanlı sunucu grubu ve hareketli veri düğümleri',cta=['Mimari özeti','#details'],
            navigation=['Genel bakış','Katmanlar','Akış'],journal='Geliştirici notları',explore='Akışı incele',
            specs=[['İstek','Ağ katmanı'],['İşlem','Uygulama katmanı'],['Kayıt','Veri katmanı'],['Gösterim','Kavramsal model']],
            chapters=[['01 / Katmanlar','Her katın bir işi var.','Ağ katmanı isteği karşılar. Uygulama gerekli işlemi seçer. Veri katmanı kayıtları okur veya günceller.','İstek rehberi','istek'],
                      ['02 / Akış','Tek bir iz.','Aynı işlem kimliğini katmanlar boyunca takip et. Böylece toplam bekleme süresinin hangi adımlara dağıldığını inceleyebilirsin.','İzleme rehberi','izleme']],
            posts=[article('istek','Mimari','Bir okuma isteği nasıl ilerler?','Bir katalog ekranında ürüne dokunduğunu düşün. Uygulama önce ürün kimliğini alır, ardından kayıtlı ayrıntıları bulup ekrana döndürür.','Önbellek devreye girdiğinde','Güncel bir kopya varsa veritabanına gitmek gerekmeyebilir. Akışı çizerken bu alternatif yolu da göster. Fiyat veya stok gibi alanlarda kopyanın ne kadar süre geçerli olacağına ayrıca karar ver.','izleme'),
                   article('izleme','İşletim','Gecikmeyi hangi adım oluşturuyor?','Tek bir toplam süre, bekleyişin nerede başladığını açıklamaz. İstek kimliğiyle bağlı zaman aralıkları, uygulama ile veri katmanını ayrı incelemene yardım eder.','Paralel işlemleri ayır','Aynı anda başlayan iki bağımsız işin sürelerini toplamak kullanıcı bekleyişini olduğundan uzun gösterebilir. Önce işlemleri ortak bir zaman çizgisine yerleştir.','istek')])
        icon=''.join(f'<path d="M95 {y}l205 -85 205 85v54l-205 85 -205 -85Z" fill="#162c51" stroke="#55eadc" stroke-width="4"/>' for y in [370,260,150])
    elif sector=='wind':
        d=dict(brand=brand or 'Arelis',name='Rüzgârın gücü.',category='Yenilenebilir enerji',accent='#0f785d',
            lead='Bir kıyı rüzgâr çiftliğini üç boyutlu keşfet. Araziden kanatlara uzanan tasarım kararlarını yakından incele.',
            alt='Kıyı adasında farklı yüksekliklerde üç beyaz rüzgâr türbini',cta=['Saha özeti','#details'],
            navigation=['Saha','Yerleşim','Rotor'],journal='Saha notları',explore='Sahayı gez',
            specs=[['Model','Kıyı sahası'],['Türbin','3 adet'],['Gösterim','Ölçeksiz kavram maketi']],
            chapters=[['01 / Yerleşim','Araziye yukarıdan bak.','Kıyı şeridi boyunca üç türbinin yerleşimini incele. Birbirlerine göre konumları, hâkim rüzgâr yönüyle birlikte değerlendirilir.','Yerleşim notları','saha'],
                      ['02 / Rotor','Kanatlar hareket ediyor.','Kaydırma, kanatların göbek çevresindeki dönüşünü kontrol ediyor. Bu gösterim gerçek rüzgâr hızı veya üretim tahmini içermiyor.','Modeli tanı','#details']],
            posts=[article('saha','Planlama','Türbin maketinde neler görünmez?','Bir maket, konumların birbirine göre nerede olduğunu gösterir. Uzun dönem rüzgâr dağılımını, yol erişimini ve çevresel koşulları ayrıca incelemek gerekir.','Haritaya katman ekle','Önce kıyıyı ve topoğrafyayı işaretle. Ardından ölçüm noktalarını, mevcut yolları ve bağlantı güzergâhlarını ayrı renklerle ekle. Hangi bilginin ölçüme, hangisinin varsayıma dayandığını yaz.','rotor'),
                   article('rotor','Tasarım','Rotor hareketi nasıl okunur?','Göbeğe bağlı üç kanadın dönüşünü izlemek için bir kanadın ucunu seç. Başlangıç konumuna döndüğünde rotor bir tur atmıştır.','Animasyonun sınırı','Bu sayfada hareketi belirleyen parmağın veya faren. Gerçek bir türbinin enerji üretimini yorumlamak için saha ölçümleri ve türbine ait performans verileri gerekir.','saha')])
        icon='<ellipse cx="300" cy="465" rx="220" ry="49" fill="#659564"/><path d="M300 450V212M300 212l-40-158m40 158 164 35m-164-35-121 109" stroke="#427383" stroke-width="23" stroke-linecap="round"/>'
    else:
        d=dict(brand=brand or '',name='',category=sector,accent='#286352',lead='',alt='',cta=['','#details'],
               navigation=[],journal='Yazılar',explore='',specs=[],chapters=[],posts=[])
        icon=''
    d.update(origin='https://'+(sector if icon else 'project')+'.example',media='scene',
             title=(d['name']+' · '+d['brand']) if icon else '',description=d['lead'])
    return d,icon


def init(folder, sector, brand=None):
    key=sector.strip().lower().replace('i̇','i')
    kind=next((k for k,words in ALIASES.items() if key in words),None)
    folder.mkdir(parents=True,exist_ok=False)
    shutil.copyfile(ASSETS/'skin.css',folder/'skin.css')
    if kind=='audio':
        shutil.copyfile(ASSETS/'motion.js',folder/'motion.js')
        d=json.loads((ASSETS/'project.json').read_text(encoding='utf8'))
        if brand:
            for field in ['title','description']:
                d[field]=d[field].replace(d['brand'],brand)
            d['brand']=brand
    else:
        d,icon=project(kind or sector.strip(),brand)
        def blocks(file, pattern):
            chunks=re.split(pattern,(ASSETS/file).read_text(encoding='utf8'),flags=re.M)
            return dict(zip(chunks[1::2],chunks[2::2]))
        scenes=blocks('models.js',r'^// @scene (\w+)\s*$')
        styles=blocks('themes.css',r'^/\* @theme (\w+) \*/\s*$')
        (folder/'theme.css').write_text(styles['shared']+styles.get(kind,''),encoding='utf8')
        (folder/'scene.js').write_text(scenes.get(kind,'// Define window.createScene following the project brief.\n').lstrip(),encoding='utf8')
        if icon:
            poster='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">'+icon+'</svg>'
            (folder/'poster.svg').write_text(poster,encoding='utf8')
        else:
            print('Custom brief. Author a unique scene.js, theme.css, poster.svg and project.json before building.')
    (folder/'project.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print(folder,kind or 'custom')
