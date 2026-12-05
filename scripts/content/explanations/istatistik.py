# İstatistik — açıklamalar (PDF'ler görüntü tabanlı; sorular scripts/content/manual/istatistik/*.txt'den)
TESTS = [
    ('c29c4153', '2025-2026-guz-ara', '2025-2026 Güz Ara Sınavı'),
    ('81f9c551', '2024-2025-guz-ara', '2024-2025 Güz Ara Sınavı'),
]

OZBILGI = ("Bilgi hiyerarşisi: **veri** (ham gözlem) → işlenince **bilgi** → bilgi yorumlanınca **özbilgi** (bilgelik/hikmet).\n\n"
           "Özbilgi, bilginin anlamlandırılıp yorumlanmasıyla ulaşılan en üst düzeydir.")
MEDYAN = ("**Medyan**, seri küçükten büyüğe sıralandığında **tam ortada** kalan değerdir. Gözlem sayısı tekse ortadaki değer, çiftse ortadaki iki değerin ortalaması alınır.")
MOD = ("**Mod (tepe değer)**, seride **en çok tekrar eden** (frekansı en yüksek) değerdir.")

E = {
    # 2025-2026
    'cc9ce5': "**Araştırma evreni**: araştırmacının birimlerine **fiilen ulaşabildiği** evrendir. Kuramsal (hedef) evrenin tamamına çoğu zaman ulaşılamaz; bu yüzden çalışmalar ulaşılabilen araştırma evreni üzerinde yürütülür.",
    '21c555': "İstatistik birimi, **sayılabilen ya da ölçülebilen** canlı, cansız varlık veya olaylardır. Bu yüzden \"sayılamayan ve ölçülemeyen nesne ve olaylar birim olabilir\" ifadesi **yanlıştır**.\n\n"
              "Birimin maddi bir varlığı olması gerekmez (ör. trafik kazası, doğum gibi olaylar). Maddi varlığı olan birimler **gerçek birim**, olaylar ise **kavramsal birim** olarak adlandırılır.",
    '293196': "Bir topluluğun istatistik evreni olabilmesi için onu oluşturan birimlerin önce **yığın olay** olması gerekir. Yığın olay, tek tek ele alındığında farklılık gösteren ama çok sayıda gözlendiğinde belli bir düzen (eğilim) ortaya koyan olaylardır.",
    'aeaae6': OZBILGI,
    '0066ca': OZBILGI,
    'd2ff0d': "**Bağımlı değişken**, araştırmacının denetiminde olmayan, sonucu ölçülen değişkendir.\n\n**Bağımsız değişken** ise araştırmacının denetiminde olan, değerlerini kendisinin belirleyebildiği (neden) değişkendir.",
    'fdede7': "Notların tekrar sayıları: 40 → **4 kez**, 15, 65, 75 ve 80 → 2'şer kez, diğerleri 1 kez.\n\nEn yüksek frekansa sahip not **40**'tır.",
    'eb2a6b': "Değişken **sıralayıcı (ordinal) ölçekle** ölçüldüyse kategoriler arasında doğal bir sıra vardır (ör. ilkokul–lise–üniversite). Tablonun ilk sütununda kategoriler bu doğal sıraya göre alt alta yazılır.\n\nSınıflayıcı ölçekte ise kategorilerin doğal bir sırası yoktur.",
    '0716d7': "**Dağılma (frekans) serisi**: basit serideki tekrar eden gözlemler bir kez yazılıp yanlarına **tekrar sayıları (frekansları)** konularak oluşturulan seridir. Böylece hangi değerin kaç kez gözlendiği kolayca görülür.",
    '7a3cbb': "**Doğal gözlem**: gözlemci hiçbir durumu kontrol etmez, olayların **kendi doğal akışı içinde** ortaya çıkmasını izler.\n\nKatılımlı gözlemde gözlemci gözlenen grubun içine katılır.",
    '6db69b': "**Rassal (tesadüfi) hata**: birimlerin özelliklerini bazen yüksek bazen düşük gösterir. Yönü rastgele olduğundan gözlem sayısı arttıkça bu hatalar birbirini **denkleştirir (götürür)**.\n\n**Sistematik hata** ise hep aynı yönde etki eder ve denkleşmez.",
    '4f30c4': MOD + "\n\nSeride 7400 **üç kez**, diğer değerler birer kez geçer. Mod = **7400**.",
    '059cab': "**Değişim aralığı** yalnızca en büyük ve en küçük değerin farkıdır (R = Xmax − Xmin); aritmetik ortalama gerekmez.\n\n"
              "**Varyans** ve **standart sapma** gözlemlerin aritmetik ortalamadan farklarıyla hesaplanır. **Değişim katsayısı** = (standart sapma / aritmetik ortalama) × 100'dür. Bu yüzden cevap **II, III ve IV**'tür.",
    '38d4a1': "**Değişkenlik (dağılım) ölçüleri** (değişim aralığı, varyans, standart sapma, değişim katsayısı), gözlem değerlerinin birbirinden ve aritmetik ortalamadan **ne kadar uzaklaştığını** gösterir.\n\nMedyan, mod ve aritmetik ortalama ise **merkezî eğilim** ölçüleridir.",
    '1a49be': MEDYAN + "\n\nSeri sıralı ve 6 gözlemli (çift). Ortadaki iki değer 13 ve 17'dir: (13 + 17) / 2 = **15**.",
    '3bb081': "Frekans serisinde aritmetik ortalama = Σ(Xᵢ·nᵢ) / Σnᵢ.\n\n"
              "Σ(Xᵢ·nᵢ) = 1·2 + 2·5 + 6·8 + 9·10 = 2 + 10 + 48 + 90 = 150\nΣnᵢ = 2 + 5 + 8 + 10 = 25\n\nOrtalama = 150 / 25 = **6**.",
    'be4832': "Sabit esaslı endeks = (ilgili yılın değeri / temel yılın değeri) × 100.\n\n2020 endeksi = (665 / 515) × 100 ≈ **129,1**.\n\nYani 2020'de üretim 2018'e göre yaklaşık %29,1 artmıştır.",
    'ff74df': "**Fisher endeksi**, **Laspeyres** (temel dönem miktarlarıyla tartılı) ve **Paasche** (cari dönem miktarlarıyla tartılı) endekslerinin **geometrik ortalamasıdır**: F = √(L × P).\n\nBu nedenle \"ideal endeks\" olarak da anılır.",
    '970d53': "**Üretici Fiyatları Endeksi (ÜFE)**: yurt içinde üretilip yurt içinde satılan ürünlerin **üretici fiyatlarındaki** aylık/yıllık değişimi ölçer.\n\n**TÜFE** ise tüketicinin satın aldığı mal ve hizmetlerin fiyat değişimini ölçer.",
    'c61958': "**Bileşik endeks**: **birden fazla maddenin** fiyat ve/veya miktarlarındaki oransal değişimi tek bir sayıyla gösterir (ör. Laspeyres, Paasche, Fisher endeksleri).\n\nTek bir maddenin değişimini gösteren endekse **basit endeks** denir.",
    'a7c338': "**Endeks**: bir değişkenin ya da değişkenler grubunun **zamana veya mekâna göre** aldığı değerlerdeki **oransal değişimi** gösteren istatistiksel ölçüdür. Genellikle temel değer 100 kabul edilerek ifade edilir.",
    # 2024-2025
    'f01859': "**Betimleme**: derlenen verilerin düzenlenmesi, tablo, grafik ve şekillerle gösterilmesi ve verilerdeki özelliklerin **profilinin çıkarılmasıdır**. Betimsel istatistiğin konusudur.",
    '65e05d': "**Çözümleme (analiz)** aşamasında derlenen verilerden yola çıkılarak araştırma konusu olan **evren hakkında bilgi üretilir** (tahmin, test, çıkarım).\n\nBetimleme ise verilerin sadece düzenlenip özetlenmesidir.",
    'bbc6f8': "**Tam sayım**, evrendeki **tüm birimlere** tek tek ulaşmayı gerektirir. Bu yüzden ancak **sonlu evrenlerde** uygulanabilir. Sonsuz evrende tüm birimleri saymak mümkün olmadığından örnekleme yapılır.",
    'a9fed5': "**Değişken**: birimden birime farklı değerler alabilen özelliklerdir (ör. boy, yaş, cinsiyet, gelir).\n\n**Parametre** ise evreni tanımlayan sabit bir değerdir (ör. evren ortalaması).",
    'f33e40': "**Gruplama**: bir değişkenin birbirine yakın ölçme düzeylerinin (değerlerinin) bir araya getirilerek sınıflar oluşturulmasıdır (ör. yaşların 20–29, 30–39 gibi gruplara ayrılması).",
    'f89760': "**Birikimli (kümülatif) seriler**, her sınıfın frekansına kendinden **önceki** (\"…den az\" serisi) veya **sonraki** (\"…den çok\" serisi) sınıfların frekanslarının **eklenmesiyle** oluşturulur.",
    '8987ee': "Pasta (daire) grafiğinde her kategorinin oranı **360°** ile çarpılır ve dilimin açısı bulunur. Ör. %25'lik pay 0,25 × 360 = 90°'lik dilimle gösterilir.",
    '0eceb6': "**Trend (genel eğilim)**: zaman serisinin **uzun dönemde** gösterdiği artma ya da azalma yönündeki genel harekettir.\n\n**Konjonktür** ise bir yıldan uzun süreli dalgalanmalardır (ekonomik canlanma-durgunluk gibi).",
    'f8afe7': "Tüm sınıfların aralıkları (genişlikleri) eşit olan gruplandırılmış serilere **eşit aralıklı gruplandırılmış seri** denir (ör. 0–10, 10–20, 20–30 …).",
    '2ec39c': MEDYAN + "\n\nSıralı seri: 8, 13, 15, **20**, 22, 30, 39. 7 gözlem var (tek); ortadaki 4. değer **20**'dir.",
    'ba1c85': "Basit seride aritmetik ortalama = ΣXᵢ / n.\n\n(8 + 10 + 15 + 17) / 4 = 50 / 4 = **12,5**.",
    '6754fa': "Değişim katsayısı (DK) = (standart sapma / aritmetik ortalama) × 100.\n\nDK = (300 / 15.000) × 100 = **2** (%2).",
    '8386cc': "Farklı stratejilerin sonuçlarını karşılaştırırken yalnızca ortalamaya bakmak yetmez. **Değişkenlik ölçüleri** (varyans, standart sapma, değişim katsayısı), sonuçların ne kadar **istikrarlı/riskli** olduğunu gösterir. Yönetici bunlara bakarak en uygun stratejiyi seçer.",
    'c312f1': MOD + "\n\nSeride 112 **dört kez** geçer (100 üç kez, 99, 114 ve 120 ikişer kez). Mod = **112**.",
    'afb7bc': "TÜİK'in hesapladığı **TÜFE** ve **ÜFE**, fiyatlar genel düzeyindeki değişimi ölçer; yani **enflasyon oranını** ifade eder. TÜFE tüketici enflasyonunu, ÜFE üretici enflasyonunu gösterir.",
    '30c997': "Endeks = (kıyaslanan değer / temel değer) × 100.\n\nEndeksin **payında kıyaslanan** (karşılaştırılan dönemin/yerin) değer, **paydasında** ise temel (baz) alınan değer yer alır.",
    'edad85': "Sabit esaslı endekste temel yıl (2011) = 100'dür. 2014'ün endeksi **115** olduğuna göre 2014'teki değer 2011'e göre **%15 artmıştır**.\n\nDiğer yıllarla karşılaştırmada endeks puanlarının farkı doğrudan yüzde değişim değildir (ör. 2013'ten 2014'e artış 25/90 ≈ %27,8'dir).",
    '02efdb': "Bileşik endekslerde **tartı** olarak:\n• temel devre değerleri (miktarlar) kullanılırsa **Laspeyres**,\n• cari (hesaplaması yapılan) devre değerleri kullanılırsa **Paasche** endeksi elde edilir.",
    'f857c2': "**Sabit esaslı endeks**: zaman serisindeki tüm değerler, **belirlenen sabit bir dönemin** (temel yıl) değerine göre oranlanır.\n\n**Değişken esaslı (zincirleme) endekste** ise her dönem bir önceki dönemle karşılaştırılır.",
}
