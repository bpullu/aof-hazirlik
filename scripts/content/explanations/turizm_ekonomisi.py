# Turizm Ekonomisi — açıklamalar (anahtar: dump_unique.py kimliği)
TESTS = [
    ('08cd3c83', '2025-2026-guz-ara', '2025-2026 Güz Ara Sınavı'),
    ('16551e2a', '2024-2025-guz-ara', '2024-2025 Güz Ara Sınavı'),
    ('072631a1', '2023-2024-bahar-ara', '2023-2024 Bahar Ara Sınavı'),
    ('91460049', '2023-2024-guz-ara', '2023-2024 Güz Ara Sınavı'),
    ('bf3aca9d', '2022-2023-guz-ara', '2022-2023 Güz Ara Sınavı'),
    ('f281a6c4', '2021-2022-bahar-ara', '2021-2022 Bahar Ara Sınavı'),
]
PATCHES = {
    ('08cd3c83', 7): {'options': {'B': 'Es = ∞'}},
}

POT = ("**Potansiyel talep**: turizm ürününü satın almaya **istekli olduğu hâlde** boş zaman yokluğu, gelir yetersizliği gibi nedenlerle **satın alamayanların** oluşturduğu taleptir.\n\n"
       "Karıştırılan kavram: **Çarpıtılmış talep**, ürün hakkında yeterli bilgisi olmayan ama bilgilendirilirse satın alabilecek kişilerin talebidir.")
CARP = ("**Çarpıtılmış talep**: bölgede sunulan turizm ürünü hakkında **yeterli bilgisi olmayan**, ancak **bilgilendirildiğinde** satın alabilecek kişilerin oluşturduğu taleptir.\n\n"
        "**Potansiyel talep** ise istekli olduğu hâlde zaman/gelir yetersizliği gibi nedenlerle satın alamayanların talebidir; **gerçek talep** fiilen turizme katılanlardır.")
SOSYAL = ("Turizm talebini etkileyen faktörler gruplanır:\n• **Ekonomik:** gelir, gelir dağılımı, fiyatlar, döviz kurları, faiz\n• **Sosyal:** kentleşme düzeyi, meslek, kültür, eğitim, zevk ve tercihler\n• **Pazarlama/psikolojik:** reklam, tanıtım, imaj\n• **Fiziksel/coğrafi:** uzaklık, iklim, ulaşım\n\n")
FIRSAT = ("**Fırsat maliyeti**: bir seçimi yaptığımızda **vazgeçtiğimiz en iyi alternatifin değeridir**. Turizme yatırım yapınca sanayiye yatırım yapmaktan ve oradan elde edilecek gelirden vazgeçmek buna örnektir.")
VERIM = ("**Verimlilik**: emek, sermaye, doğal kaynak gibi **bir birim girdi başına düşen** mal ve hizmet miktarıdır (çıktı / girdi).\n\n"
         "Ekonomik etkinlik ise kıt kaynakların refahı en yükseğe çıkaracak şekilde kullanılması ve adil dağıtılmasıdır.")
FAYDA = ("**Fayda**: malların **ihtiyaçları tatmin etme** özelliğidir.\n\nDeğer, bir malın başka mallarla değiştirilebilme gücü; fiyat ise değerin parayla ifadesidir.")
ORTULU = ("**Örtülü maliyet**: işletmenin üretimde kullandığı **kendi kaynaklarının** (kendi binası, sahibinin emeği, kendi sermayesi) alternatif maliyetidir; doğrudan ödeme yapılmaz.\n\n"
          "**Açık maliyet**, başkalarına yapılan doğrudan ödemelerdir (kira, ücret, hammadde). **Ekonomik maliyet = açık + örtülü maliyet**.")
MARSHALL = ("Ders kitabında **azalan marjinal fayda** ilkesi **Alfred Marshall** ile ilişkilendirilir.\n\nBu ilkeye göre bir maldan tüketilen her ek birimin sağladığı ek fayda giderek azalır. (İlkenin ilk formülasyonu Gossen'e de atfedilir, ancak sınavda beklenen cevap Marshall'dır.)")
KALKINMA = ("**Ekonomik kalkınma**: üretim ve kişi başı gelir artışının **yanında** ekonomik, sosyal ve kültürel yapının da **değişmesi ve yenileşmesi** sürecidir.\n\n"
            "**Ekonomik büyüme** ise yalnızca üretim ve millî gelirdeki nicel artıştır. Kalkınma büyümeden daha geniş bir kavramdır.")
ODEMELER = ("Ödemeler dengesinde **hizmetler (görünmeyen kalemler)**; turizm gelir-giderleri, taşımacılık, sigorta, **faiz gelir ve giderleri** gibi fiziksel mal hareketi içermeyen işlemleri kapsar.\n\n"
            "Doğrudan yatırımlar, portföy yatırımları ve uzun/kısa vadeli sermaye hareketleri ise **sermaye hesabında** yer alır.")
ARZ_KANUNU = ("**Arz kanunu**: diğer faktörler sabitken, bir ürünün **fiyatı arttıkça arz edilen miktar da artar** (pozitif ilişki). Bu yüzden arz eğrisi pozitif eğimlidir.")
MIKRO = ("**Mikroekonomi**: bireylerin, hanehalklarının ve firmaların üretim, tüketim, bölüşüm, tasarruf gibi alanlardaki **davranışlarını** inceler.\n\n**Makroekonomi** ise ekonominin bütününü (millî gelir, enflasyon, işsizlik, büyüme) ele alır.")
LORENZ = ("**Lorenz eğrisi**, gelir dağılımındaki **eşitsizliğin derecesini** gösterir. Eğri tam eşitlik doğrusundan ne kadar uzaksa eşitsizlik o kadar fazladır (Gini katsayısı bu eğriden hesaplanır).\n\nLaffer eğrisi vergi oranı-vergi geliri ilişkisini, kayıtsızlık eğrisi tüketici tercihlerini gösterir.")
MIO = ("**Marjinal ikame oranı (MRS)**: tüketicinin **aynı fayda düzeyinde kalarak** bir maldan bir birim fazla tüketmek için diğer maldan vazgeçmesi gereken miktardır; **kayıtsızlık eğrisinin eğimini** ölçer.")
ORT_URUN = ("**Ortalama ürün (AP)**: toplam ürünün değişken faktör miktarına bölünmesiyle bulunur; **bir birim değişken faktöre düşen** üretim miktarıdır (AP = TP / L).\n\n**Marjinal ürün** ise değişken faktördeki bir birimlik artışın toplam üretimde yarattığı değişimdir.")
MARJ_MAL = ("**Marjinal maliyet (MC)**: üretimi **bir birim artırmanın** toplam maliyette yarattığı değişmedir (MC = ΔTC / ΔQ).")
FAIZ = ("Üretim faktörlerinin getirileri: **emek → ücret**, **sermaye → faiz**, **toprak (doğal kaynak) → rant**, **girişimci → kâr**.\n\n")
OLUMSUZ_MAKRO = ("Turizmin **olumsuz makroekonomik etkileri**: **enflasyonist etki**, **ithalat etkisi** (turistlerin talep ettiği ithal mallar), **fırsat maliyeti etkisi** ve **yabancı işgücü etkisi**.\n\n")
BUTCE = ("**Bütçe doğrusu**: tüketicinin **tüm gelirini harcadığında** satın alabileceği mal bileşimlerinin geometrik yeridir. Eğimi **malların fiyatlarının oranına** (Px / Py) eşittir.\n\n")
EKON_ETKINLIK = ("**Ekonomik etkinlik**: kıt kaynakların **toplum refahını en yükseğe çıkaracak** şekilde üretime koşulması ve üretilenlerin bireyler arasında **adaletli dağıtılmasıdır**.")

E = {
 '8df9f2': POT, '9f9e75': POT,
 '308ed9': CARP, '78e016': CARP,
 'e8072d': "**İkame mallar**, birbirinin yerine kullanılabilen mallardır (tereyağı-margarin, çay-kahve). Birinin fiyatı artınca diğerine talep artar.\n\n**Tamamlayıcı mallar** ise birlikte kullanılır (otomobil-benzin).",
 'ba3529': "**Tereyağı ve margarin** birbirinin yerine kullanılabildiği için **ikame mallardır**.\n\nOtomobil-benzin, soba-kömür, gömlek-düğme ve dolmakalem-mürekkep ise birlikte kullanılan **tamamlayıcı mallardır**.",
 '128af6': "**Kırsal turizm**: doğaya dayalı faaliyetler, tarım, kırsal yaşam tarzı, olta balıkçılığı ve gezi gibi **kırsal yaşamla bağlantılı** geniş bir ürün yelpazesine dayanan turizm türüdür.\n\nEkoturizmde ise asıl amaç ekosistemi korumaktır.",
 '9c405b': EKON_ETKINLIK,
 'bbaa0b': "Talebin gelir esnekliğine göre mallar:\n• **0 < Ey < 1 → ihtiyaç (zorunlu) malı**: gelir artınca talep artar ama daha az oranda\n• **Ey > 1 → lüks mal**\n• **Ey < 0 → düşük mal**: gelir artınca talep azalır",
 '9e773f': "Talebinin gelir esnekliği **sıfırdan küçük (Ey < 0)** olan mallar **düşük mallardır**: gelir arttıkça bu mallara olan talep **azalır**.\n\n0 < Ey < 1 ihtiyaç malı, Ey > 1 lüks maldır.",
 '296891': "Talebin gelir esnekliği **birden büyükse (Ey > 1)** mal **lüks maldır**: gelir arttığında talep, gelirden daha hızlı artar. Turizm ürünleri çoğunlukla bu gruptadır.\n\n0 < Ey < 1 ihtiyaç malı, Ey < 0 düşük maldır.",
 '4612ef': FAYDA, '46b222': FAYDA,
 '9605b6': "Fiyat ne olursa olsun arz edilen miktar değişmiyorsa arz **tam inelastiktir** ve arzın fiyat esnekliği **E = 0**'dır; arz eğrisi dikey bir doğrudur.\n\nE = ∞ tam elastik (yatay arz), E = 1 birim esnek arzdır.",
 'ec5447': "Miktardaki yüzde değişim fiyattaki yüzde değişimden **küçükse** arz **inelastiktir (esnek değildir)** ve **Es < 1**'dir.\n\nEs > 1 esnek arz, Es = 1 birim esnek, Es = 0 tam inelastik, Es = ∞ tam esnek arzdır.",
 '29b984': ARZ_KANUNU, '323a00': ARZ_KANUNU,
 'cf9f92': SOSYAL + "Bu soruda seçeneklerdeki sosyal faktör **kentleşme düzeyidir**. Tanıtım ve imaj pazarlama, uzaklık fiziksel faktördür.",
 '31f598': SOSYAL + "Seçeneklerdeki sosyal faktör **kentleşme düzeyidir**; gelir dağılımı ve fiyat ekonomik, reklam pazarlama, uzaklık fiziksel faktördür.",
 'e99df5': SOSYAL + "Seçeneklerdeki sosyal faktör **meslektir**; döviz kurları ve gelir dağılımı ekonomik, reklam ve imaj pazarlama faktörüdür.",
 '3d6354': SOSYAL + "Seçeneklerdeki sosyal faktör **zevk ve tercihlerdir**; millî gelir, gelir dağılımı ve döviz kurları ekonomik, ulaşım fiziksel faktördür.",
 'a10419': SOSYAL + "Seçeneklerdeki sosyal faktör **kültürdür**; gelir dağılımı, döviz kurları ve fiyatlar ekonomik, reklam pazarlama faktörüdür.",
 '8e7800': OLUMSUZ_MAKRO + "**Gelir etkisi** ise olumludur: turizm harcamaları ülkede gelir yaratır ve çarpan etkisiyle ekonomiye yayılır.",
 '9b49af': OLUMSUZ_MAKRO + "**Deflasyonist etki** bu listede yer almaz; turizm talebi fiyatları düşürmez, aksine yükseltme (enflasyonist) eğilimindedir.",
 '87f82f': OLUMSUZ_MAKRO + "Seçeneklerden **yabancı işgücü etkisi** olumsuzdur. Fiziksel alt/üst yapı, kurumsal altyapı ve istihdam etkileri ise olumludur.",
 'a05f5c': FIRSAT, '19d1c9': FIRSAT, '49ff80': FIRSAT,
 '9aae20': "**Açık maliyetler**: işletmenin, **firma sahipleri dışındaki** kişi ve firmalara kaynaklarını kullandığı için yaptığı **doğrudan ödemelerdir** (kira, personel ücreti, malzeme).\n\n**Örtülü maliyetler** ise işletmenin kendi kaynaklarının alternatif maliyetidir.",
 '087a41': ORTULU, 'a759c3': ORTULU,
 '31098d': "**Ekonomik maliyet = açık maliyetler + örtülü maliyetler**.\n\nAçık maliyet başkalarına yapılan doğrudan ödemeler, örtülü maliyet ise işletmenin kendi kaynaklarının alternatif maliyetidir. Ekonomik kâr hesaplanırken ikisi birlikte dikkate alınır.",
 '69d344': "**Arz (maliyet) enflasyonu**: enerji, hammadde fiyatları ve ücretler arttığı için **maliyetlerin yükselmesi**, kârlılığın düşmesi ve **toplam arzın azalması** sonucu ortaya çıkan sürekli fiyat artışıdır.\n\n**Talep enflasyonunda** ise neden, toplam talebin toplam arzı aşmasıdır.",
 '8acb75': "**Enflasyon**: fiyatlar genel düzeyinin **sürekli** yükselmesidir. Toplam talebin toplam arzı aşması sonucu oluşan türüne **talep enflasyonu** denir.\n\nDeflasyon fiyatların genel düzeyinin düşmesi, stagflasyon durgunluk + enflasyon, stagnasyon ise ekonomik durgunluktur.",
 'f1d676': KALKINMA, 'e855ac': KALKINMA,
 '4611bd': "**Ekonomik büyüme**: belirli bir dönemde (genellikle 1 yıl) üretim kapasitesindeki artışa bağlı olarak mal-hizmet üretiminde ve **millî gelirde meydana gelen artıştır**.\n\nEkonomik kalkınma ise büyümeye ek olarak sosyal ve kültürel yapının da değişmesini kapsar.",
 'a66ec6': "Millî gelir üç yöntemle hesaplanır: **üretim (katma değer) yöntemi**, **gelir yöntemi** ve **harcama yöntemi**.\n\nYatırım ve tasarruf yöntemi diye millî gelir hesaplama yöntemi yoktur; bu yüzden cevap **I ve II**'dir.",
 '9ae7dc': BUTCE + "Bu yüzden \"eğim malların **üretim miktarının** oranına denktir\" ifadesi **yanlıştır**. Bir malın fiyatı değişince doğrunun bir ucu kayar; gelir artarsa doğru eğimi değişmeden sağa kayar.",
 'b8a6fb': BUTCE + "Kayıtsızlık eğrisi ise tüketiciye **aynı faydayı** sağlayan mal bileşimlerini gösterir.",
 'eec9c2': "Firma kârını **marjinal gelir = marjinal maliyet (MR = MC)** olduğu noktada maksimize eder.\n\nMR > MC iken ek üretim kârı artırır; MR < MC olunca ek üretim kârı azaltır. Bu yüzden en yüksek kâr eşitlik noktasındadır.",
 'b76486': ORT_URUN,
 '7f2131': MARJ_MAL,
 '5c34f1': FAIZ + "Girişimcinin üretim faktörlerini bir araya getirerek elde ettiği pay **kârdır**.",
 '7df766': FAIZ + "Sermayenin üretime katılması karşılığında aldığı getiri **faizdir**.",
 '339b1a': "**Turizm**: insanların sürekli yaşadıkları yerlerden **geçici süreyle**, gezmek, görmek, dinlenmek, eğlenmek gibi amaçlarla yaptıkları seyahatler ve bu seyahatlerden doğan olaylardır.",
 'e76a91': "Turizm talebini etkileyen özellikler arasında insanların bulundukları yerden ayrılma isteği, iklim ve coğrafya gibi çevresel faktörler, ekonomik-siyasi-sosyal faktörler ve faiz oranları sayılır.\n\n\"Bireysel gelirin harcanabilir kısmının **düşük** olması\" turizm talebinin bir özelliği değildir; turizm talebi aksine **harcanabilir gelirin yüksek** olmasıyla artar.",
 '497e5b': "**Wellness (esenlik) turizmi**: fiziksel, zihinsel, duygusal, mesleki, entelektüel ve ruhsal gibi yaşamın tüm bileşenlerini **iyileştirmeyi ve dengelemeyi** amaçlar (spa, yoga, meditasyon vb.).\n\n**Medikal turizm** ise bir hastalığın tedavisi için yapılan seyahattir.",
 'b42a39': "**İktisat (ekonomi)**: sınırsız ihtiyaçlar karşısında **kıt kaynakların etkin kullanımını** inceleyen bilim dalıdır.",
 '7e8d25': "Dünya Turizm Örgütü'ne göre **turizm ürünü**; doğal, kültürel ve insan yapımı kaynaklar, turistik yerler, tesisler, hizmetler ve faaliyetler gibi **somut ve somut olmayan unsurların** bir ilgi merkezi etrafındaki bileşimidir. Hedef pazarlama karmasının çekirdeğini oluşturur.",
 'ed37be': MARSHALL, '4852a7': MARSHALL,
 'd96a7c': "**Konjonktürel işsizlik**: ekonominin **genişleme ve daralma** dönemlerine (iş çevrimlerine) bağlı olarak ortaya çıkan işsizliktir; özellikle durgunluk dönemlerinde artar.\n\nYapısal işsizlik teknoloji/ekonomik yapı değişiminden, mevsimsel işsizlik mevsim koşullarından kaynaklanır.",
 '683275': "**Fiziksel altyapı**: bir destinasyonda yaşayanların ve turistlerin yararlandığı **enerji, ulaştırma, su ve kanalizasyon, otopark, spor tesisleri, kongre-kültür merkezleri ve haberleşme** sistemleridir.\n\nOteller, restoranlar gibi turizme özgü tesisler ise **üst yapıdır**.",
 'e50a2d': "**Azalan marjinal fayda**: bir maldan tüketilen **her ek birimin sağladığı ek fayda bir öncekinden azdır**. Örneğin susadığınızda ilk bardak su çok, üçüncü bardak daha az fayda sağlar.",
 'dd779c': "Marjinal fayda eğrisinin **negatif eğimli** olması, tüketim arttıkça her ek birimin faydasının azalması, yani **azalan marjinal fayda** ilkesinin yansımasıdır.",
 '0c558b': "Ders kitabına göre \"dış ticaret gelir ve giderleri\", ödemeler dengesinde cari işlemler hesabının **hizmetler** kalemi altında yer alır.\n\nHizmetler (görünmeyen kalemler) turizm, taşımacılık, sigorta, faiz gelir ve giderleri gibi fiziksel mal hareketi içermeyen işlemleri kapsar.",
 'c92633': "**Tam rekabet piyasası**: **çok sayıda alıcı ve satıcının** bulunduğu, ürünün homojen olduğu, giriş-çıkışın serbest olduğu piyasadır; hiçbir firma tek başına fiyatı etkileyemez.\n\nMonopolde tek satıcı, oligopolde az sayıda satıcı, monopsonda tek alıcı vardır.",
 'bc76db': "**Monopol** piyasaları çoğu zaman **yasal kısıtlarla** oluşur: devlet tekeli, patent, imtiyaz/ruhsat gibi yasal engeller piyasaya başka firmaların girmesini önler ve tek satıcı oluşur.",
 '9528da': "**Toplam sabit maliyet (TFC)**: üretim miktarından bağımsızdır; **üretim yapılsa da yapılmasa da** katlanılır (kira, sigorta, amortisman).\n\nDeğişken maliyet ise üretim miktarına bağlı olarak değişir (hammadde, enerji).",
 'fbe71c': "**Macera turizmi**: belirli coğrafi özellik ve manzaraya sahip destinasyonlarda yapılan; **fiziksel güç, kültürel etkileşim ve doğayla etkileşim** unsurlarını içeren turizm türüdür (rafting, dağcılık, yamaç paraşütü).",
 '300655': "**Teknoloji düzeyinin artması** üretim maliyetlerini düşürür; her fiyat düzeyinde daha fazla ürün arz edilebilir. Bu nedenle **arz eğrisi sağa kayar** (arz artar).",
 'c8d3fa': VERIM, 'afdab6': VERIM,
 'cca953': LORENZ,
 'cd86e5': "Talep eğrisini **sağa kaydıran** (talebi artıran) etkenler: **gelirin artması**, nüfusun artması, zevk ve tercihlerin ürün lehine değişmesi, rakip (ikame) ürünlerin fiyatının artması.\n\nDiğer seçenekler (tercihlerin aleyhe değişmesi, rakip fiyatın düşmesi, nüfusun azalması, faizin artması) talebi azaltır.",
 '61b385': "Talep eğrisini **sağa kaydıran** etkenler: gelirin artması, **nüfusun artması**, tercihlerin ürün lehine değişmesi, rakip ürün fiyatlarının artması, olumlu beklentiler.\n\nGelirin azalması, rakip fiyatların düşmesi, faizin artması ve olumsuz beklentiler talebi azaltıp eğriyi sola kaydırır.",
 '295c11': "**Kültür turizmi**: bir toplumun ya da bölgenin tarihî, bilimsel, sanatsal, dinî ve yaşam biçimlerini veya kalıntılarını **yerinde görme ve deneyimleme** güdüsüyle yapılan turizm faaliyetleridir.",
 '8b3be1': "**Serbest mallar**: doğada bol bulunan, **hiçbir çaba ve bedel ödemeden** elde edilebilen mallardır (hava, güneş ışığı).\n\n**Ekonomik mallar** ise kıt olan ve elde edilmesi için bedel ödenen mallardır.",
 '18ecb1': "Kayıtsızlık eğrileri **negatif eğimlidir**: bir maldan fazla tüketmek için diğerinden vazgeçmek gerekir. Bu yüzden \"**pozitif eğimlidir**\" ifadesi **yanlıştır**.\n\nDiğer özellikler: orijine göre dış bükeydir, birbirini kesmez ve daha sağdaki eğri daha yüksek faydayı gösterir.",
 'd3c622': MIO,
 '257a9b': "Turizm ürününü oluşturan unsurlar: çekicilikler, ulaşılabilirlik, imaj, turizm işletmeleri ve **etkinlikler**. **Spor organizasyonları**, festivaller ve kongreler gibi organizasyonlar **etkinlikler** unsurunda yer alır.",
 'dfe5e3': "Döviz talebi artınca döviz **pahalanır**; bu da ev sahibi ülkenin parasının yabancı paralar karşısında **değer kaybetmesi**, yani değerinin **düşmesi** demektir.",
 'ba919e': "**Ekoturizm**: ziyaretçinin temel hedefinin **ekosistemin bütünlüğünü korumak** ve yerel halkın refahını artırmak olduğu, doğaya dayalı sorumlu turizm türüdür.\n\nKırsal turizm ise daha çok kırsal yaşam ve tarımsal faaliyetlere odaklanır.",
 '250bc6': "**Hostel**: bilgi edinme ve dinlenme amacıyla seyahat eden **öğrencilerin ve az gelirlilerin** konakladığı, genellikle ortak odalı **ucuz** konaklama tesisidir.",
 '05a95d': "**Toplam hasılat (TR) = fiyat (P) × satılan miktar (Q)**.\n\nKâr ise toplam hasılattan toplam maliyetin çıkarılmasıyla bulunur (Kâr = TR − TC).",
 '0a6364': "Neo-klasik iktisada göre tüketici **rasyoneldir** ve sınırlı geliriyle **faydasını maksimum** yapmaya çalışır.\n\nKârı maksimize etmek ise **üreticinin (firmanın)** amacıdır.",
 '817117': "**Gizli işsizlik**: kişi çalışıyor gibi görünür ama **emeğinin marjinal verimliliği sıfırdır**; üretime hiç katkısı yoktur. Özellikle tarımda, gerekenden fazla aile bireyinin aynı tarlada çalışması tipik örnektir.",
 '5dacfa': "Tüm üretim faktörleri **aynı oranda** artırıldığında üretim:\n• **daha fazla** oranda artıyorsa → **ölçeğe göre artan getiri**\n• aynı oranda artıyorsa → ölçeğe göre sabit getiri\n• daha az oranda artıyorsa → ölçeğe göre azalan getiri",
 'bd5b91': ODEMELER, '4dabc2': ODEMELER,
 '8c4f4a': "**Friksiyonel (geçici) işsizlik**: işgücüne **yeni katılan gençler** ile mevcut işini bırakıp **yeni iş arayanların** oluşturduğu, iş arama sürecinden kaynaklanan kısa süreli işsizliktir.",
 'd58f9c': "Brüt büyüme hızı **sıfırdan büyükse** ekonomi büyüyordur, buna **ekonomik genişleme** denir.\n\nSıfıra eşitse **nötr büyüme**, sıfırdan küçükse **ekonomik daralma** söz konusudur.",
 'bd3ac7': "Büyüme hızı **sıfıra eşitse** buna **nötr büyüme** denir.\n\nSıfırdan büyükse ekonomik genişleme, sıfırdan küçükse ekonomik daralmadır.",
 '2c9b25': MIKRO,
 '2a85af': "Döviz talebi artınca döviz pahalanır ve ülke parası değer kaybeder. Bu durumda ülke **yabancı turistler için ucuzlar** ve **turizm talebi artar**.",
 '7a8a32': "**Fiziki verimlilik**, girdilerin ve üretimin **miktar (fiziksel birim) yönüyle** hesaplandığı verimliliktir (ör. kişi başına üretilen adet).\n\nGirdi ve çıktılar parasal değerle ölçülürse **nakdi (parasal) verimlilik** söz konusudur.",
 'a8c1de': "Piyasa dengesi **arzın talebe eşit olduğu (S = D)** noktada oluşur; bu noktadaki fiyat denge fiyatı, miktar denge miktarıdır.\n\nS > D arz fazlası, S < D talep fazlasıdır.",
 'ae8951': "Turizmin olumlu ekonomik etkilerinden biri **ödemeler dengesi etkisidir**: yabancı turistlerin harcamaları döviz girişi sağlar ve ödemeler dengesine olumlu katkı yapar.\n\nEnflasyon, mevsimsellik ve fırsat maliyeti etkileri ise olumsuz etkilerdir.",
 '3322a4': "**Turizm ekonomisi**: turistik olayların nedenlerini, kapsamını, gelişme koşullarını, sonuçlarını ve neden-sonuç ilişkilerini **ekonomik açıdan, bilimsel yöntemlerle** inceleyerek turizmin bağlı olduğu kanun ve ilkeleri ortaya koyan disiplindir.",
 'e9c934': "**Hindistan**, binlerce yıllık **Ayurveda** gibi geleneksel tedavi yöntemleri sayesinde dünyanın **en eski medikal turizm merkezlerinden** biri kabul edilir. Günümüzde de uygun maliyetli tedavi imkânlarıyla önemli bir medikal turizm destinasyonudur.",
 'fffe93': "Tam rekabette uzun dönem dengesinde firma, **uzun dönem ortalama maliyetin en düşük** olduğu ölçekte üretim yapar: **MC = ATC = LRAC** (ve P = MR = MC).\n\nBu noktada firmalar yalnızca normal kâr elde eder.",
 '8d56ed': "**Fayda fonksiyonu**, tüketicinin faydasının (U, utility) tükettiği mal miktarlarına bağlı olduğunu gösterir: **U = f(qa, qb)**.\n\nU harfi faydayı (utility), qa ve qb ise A ve B mallarının tüketim miktarlarını gösterir.",
 '452165': "**Girişimcilik**: toprak (doğal kaynak), emek ve sermayeyi **bir araya getirip organize ederek** mal ve hizmet üretme çabasıdır. Girişimcinin bu faaliyet karşılığındaki getirisi **kârdır**.",
 '2fa1cc': "Sahillerde turist güvenliği için sivil kıyafetli kolluk kuvveti görevlendirilmesi, devletin turizm için **güvenlik, yönetim ve düzenleme** yapılarını geliştirmesidir; bu, turizmin **kurumsal altyapıya etkisi** kapsamındadır.",
}
