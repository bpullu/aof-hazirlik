# Bilişim Sistemleri — açıklamalar (PDF'ler görüntü tabanlı; sorular scripts/content/manual/bilisim-sistemleri/*.txt'den)
TESTS = [
    ('e46478d4', '2025-2026-guz-ara', '2025-2026 Güz Ara Sınavı'),
    ('9e04177e', '2024-2025-guz-ara', '2024-2025 Güz Ara Sınavı'),
    ('6987db9b', '2023-2024-guz-ara', '2023-2024 Güz Ara Sınavı'),
    ('3390f939', '2022-2023-guz-ara', '2022-2023 Güz Ara Sınavı'),
]

SERVIS = ("**Servis (hizmet) sistemleri** fiziksel bir ürün üretmez, **hizmet** üretir: kargo işletmeleri, postaneler, hastaneler, bankalar gibi.\n\n"
          "**Üretim sistemleri** ise fiziksel ürün üretir (ör. ilaç firması).")
OTOMATIK_VERI = ("Otomatik veri toplama cihazları, veriyi insan eliyle girmeden otomatik olarak okur: **barkod okuyucular**, **RFID**, **GPS** ile araç izleme, **akıllı kartlar**, **biyometrik tanımlama** cihazları.\n\n")
SIBERNETIK = ("**Sibernetik (güdümbilim)**: canlı ya da cansız tüm sistemlerin **kendi kendini denetlemesi ve yönetmesiyle** (geri besleme, kontrol, iletişim) ilgilenen bilim dalıdır. Norbert Wiener tarafından geliştirilmiştir.")
REKABET_UST = ("**Rekabet üstünlüğü**: işletmenin kendi endüstrisindeki rakiplerinden daha yüksek performans göstermesi, yani **endüstri ortalamasının üzerinde kârlılık** elde etmesidir.")
GUVENLIK_MON = ("**Sistem güvenlik monitörleri**: bilgisayar sistemlerinin ve ağların kullanımını **izleyen**, onları yetkisiz kullanım, dolandırıcılık ve bozulmaya karşı **koruyan** programlardır.\n\n"
                "Virüs koruma programları yalnızca kötü amaçlı yazılımlara karşı korur.")
JIT = ("**Tam zamanında üretim (JIT)** ya da **sıfır envanterli üretim**: malzemelerin yalnızca üretimde **gerektiği kadar** ve **gerektiği anda** bulundurulmasına dayalı tekniktir. Böylece stok maliyetleri en aza iner.")
DEGISIM_ENGEL = ("Değişimin önündeki engeller iki düzeyde incelenir:\n"
                 "• **Bireysel düzey**: seçici algılama, bilişsel önyargılar, belirsizlik ve güvensizlik, alışkanlıklar.\n"
                 "• **Grup (örgüt) düzeyi**: **normlar**, grup bağlılığı, alt birim yönelimindeki farklılıklar, kültür, yapı.")
KARAR = ("Kararlar yapısına göre:\n• **Yapısal**: rutin, kuralları belli kararlar; matematiksel hesap yeterlidir (ör. stoka bakarak sipariş vermek).\n"
         "• **Yarı yapısal**: kısmen kurala bağlı.\n• **Yapısal olmayan**: hesaplamanın yanında **sezgi, birikim ve deneyim** gerektiren, belirsizliği yüksek stratejik kararlar.")
CEREZ = ("**Çerez (cookie)**: web sitesinin kullanıcının bilgisayarına bıraktığı, kullanıcı aktiviteleri hakkında bilgi içeren **küçük bir dosyadır**. İlk olarak 1994'te, bir kullanıcının **siteye daha önce girip girmediğini** kontrol etmek için kullanılmıştır. Oturum bilgilerini saklayarak gezinmeyi kolaylaştırır.")
ETIK_SORUM = ("Bilişim sistemi uzmanları ve kullanıcılarının etik sorumlulukları: **mesleki yetkinliklerini artırmak**, **dürüst davranmak**, yüksek kişisel performans standartları belirlemek, **işlerini sorumluluk bilinciyle yapmak**, kamusal sağlık, gizlilik ve genel refahı gözetmek.\n\n")
ANALITIK_MIY = ("Müşteri ilişkileri yönetimi (MİY/CRM) türleri:\n• **Operasyonel MİY**: satış, pazarlama ve servis süreçlerinin otomasyonu.\n"
                "• **Analitik MİY**: müşteri verilerinin **toplanması, depolanması ve analiz edilmesi**.\n• **İşbirlikçi MİY**: müşteriyle doğrudan iletişim ve etkileşim kanalları (web, e-posta, çağrı merkezi, yüz yüze).")

E = {
    # 2025-2026
    '920a05': "**Oracle**, dünyada yaygın kullanılan bir **veri tabanı yönetim sistemidir** (VTYS). Diğer örnekler: MySQL, SQL Server, PostgreSQL.\n\nLinux, Windows ve Ubuntu **işletim sistemi**, WAN ise geniş alan **ağıdır**.",
    '4413c5': KARAR + "\n\nUzun vadeli ülke kalkınma yatırımı **yapısal olmayan** karardır.",
    '4b5c2b': KARAR + "\n\nBu yüzden boşluklar sırasıyla **yapısal - yapısal olmayan** olur.",
    'd2c000': "**Enformatik (bilişim bilimi)**: bilginin saklanması, erişimi, işlenmesi, aktarılması ve kullanılması yöntemlerini, toplum ve insanlık yararını gözeterek inceleyen **uygulamalı bilim dalıdır**.",
    '06443f': "**Uzman sistem**: bir alandaki uzman kişinin bilgi ve deneyimini taklit ederek **çıkarsama ve tahmin** yapan, gerektiğinde sorunu **teşhis eden** yapay zekâ tabanlı sistemdir (ör. tıbbi teşhis sistemleri).",
    'ddcfe5': SIBERNETIK,
    '2738d2': "Porter'ın beş rekabet gücüne karşı işletmelerin bilişim sistemleriyle izleyebileceği stratejiler: **düşük maliyet liderliği**, **farklılaştırma**, **odaklanma** (pazar nişi), **müşteri ve tedarikçi bağlılığını** güçlendirme.\n\n"
              "**Tedarikçilerin pazarlık gücü** bir strateji değil, beş rekabet gücünden **biridir**.",
    '137119': "I. Doğru: organize etme, amaca ulaşmak için yapılacak işlerin dikey, yatay ve mekânsal olarak **farklılaştırılmasıdır**.\n"
              "II. Yanlış: organizasyon yalnızca insan-makine düzeni değil, **insanların** ortak amaç için bir araya geldiği sosyal yapıdır.\n"
              "III. Doğru: üniversite, dernek gibi kuruluşların her biri bir **organizasyondur**.",
    '19434e': DEGISIM_ENGEL + "\n\nSeçeneklerde grup düzeyindeki engel **normlardır**.",
    '30c059': DEGISIM_ENGEL + "\n\nEkonomik, küresel, rekabetçi ve etik güçler ise değişimi **zorlayan** dış güçlerdir; engel değildir. Bu yüzden cevap **seçici algılamadır**.",
    '70e3b4': DEGISIM_ENGEL + "\n\n**Rekabetçi güçler** değişimin önündeki engel değil, değişimi **başlatan/zorlayan** dış güçlerdir.",
    '31b784': "Senaryoda işletmenin **tedarikçilerle** (başka örgütlerle) elektronik bağlantı kurarak yakın ortaklık geliştirmesi anlatılıyor. Bu, bilişim teknolojilerinin sağladığı **gelişmiş örgütler arası ilişkiler** bileşenidir.",
    'df5330': REKABET_UST,
    'd203ed': REKABET_UST,
    'aa9ea6': GUVENLIK_MON,
    '7e13f2': GUVENLIK_MON,
    '27512e': "**RSA**, en yaygın kullanılan **açık anahtarlı (asimetrik) şifreleme** standartlarından biridir.\n\nDSL bir internet bağlantı teknolojisi, DDoS bir saldırı türü, ISP internet servis sağlayıcısı, HTML ise web sayfası işaretleme dilidir.",
    '88ed83': "**Solucanlar (worm)**, virüslerden farklı olarak bir dosyaya ya da programa **bulaşmaya ihtiyaç duymaz**; kendi başına çalışır. İnternet/ağ üzerinden yayılır ve kendilerini belleğe kaydedip **kopyalarlar**.\n\nI. ifade virüsleri tanımlar; doğrular **II ve III**'tür.",
    '9cc9d0': CEREZ + "\n\nKullanıcı hakkında bilgi toplayıp **üçüncü taraflara bildiren programlar** ise çerez değil, **casus yazılımlardır (spyware)**.",
    '83a54d': CEREZ,
    '169e33': CEREZ,
    'c5a77d': ETIK_SORUM + "**Yazılımları izinsiz kopyalamak ve dağıtmak** telif haklarını ihlal eden etik dışı bir davranıştır.",
    '2c1550': ETIK_SORUM + "**Şifreleri ele geçirmek** etik dışı (ve yasa dışı) bir davranıştır.",
    'e1c310': ANALITIK_MIY + "\n\nTemas noktaları üzerinden doğrudan iletişim **işbirlikçi MİY**'dir.",
    '22114d': ANALITIK_MIY + "\n\nI. ifade işbirlikçi, III. ifade operasyonel MİY'i tanımlar. Analitik MİY ile ilgili olan **yalnız II**'dir.",
    '8110a5': ANALITIK_MIY + "\n\nMüşteri verilerini isabetli şekilde **incelemek** analitik MİY kapsamındadır.",
    '2daa03': JIT,
    '890cb4': JIT,
    '036cd0': "Tedarik zincirinin bileşenleri: **tedarikçiler** → üreticiler → distribütörler → perakendeciler → müşteriler.\n\n**Tedarikçiler** üreticilere hammadde sağlar, zincirin **ilk çıkış noktasıdır** ve talepteki belirsizliklerden (kamçı etkisi) ilk onlar etkilenir.",
    'd884b5': "Tedarik zinciri gelişim süreci: geleneksel → yalın → çevik/bütünleşik → **müşteri bazlı yalın-çevik** tedarik zinciri.\n\nİnternet tabanlı bilgi sistemleri en son aşama olan **müşteri bazlı yalın-çevik tedarik zinciri** döneminde faaliyete geçmiştir.",
    '31b3a0': "Tedarik zinciri yönetiminin **kapasite kullanım avantajı**: işletme, pazardaki dalgalanmalara karşı kendi kapasitesini büyütmek yerine **tedarikçilerinin kapasitesini kullanarak** esnek davranabilir.",
    # 2024-2025
    'c99a50': SERVIS,
    'b81153': SERVIS,
    'e63a53': "Günümüzde karar vermenin zorlaşma nedenleri: artan **belirsizlik**, sistemlerin **karmaşıklığı**, küreselleşmeyle artan **rekabet**, hata yapmanın yüksek maliyeti ve **değerlendirilmesi gereken alternatif sayısının artması**.\n\nAlternatif sayısı **azalmıyor**, artıyor; bu yüzden B yanlıştır.",
    '0e4127': OTOMATIK_VERI + "**Basılı kitap** bir veri toplama cihazı değildir.",
    'd5cc7d': OTOMATIK_VERI + "**Taşınabilir USB** bellek bir depolama aracıdır; otomatik veri toplama cihazı değildir.",
    '7b5467': "**Cracker**: sistemlere zarar vermek amacıyla izinsiz giren, web sitelerini **çökertmeye** veya işlemez hâle getirmeye çalışan kişidir.\n\n**Hacker** ise sistemlerin açıklarını bulan, her zaman kötü niyetli olmayan kişidir. **Phreaker** telefon sistemlerini kötüye kullanır.",
    'eb1086': "Bilişim teknolojisi yeniliğine karşı örgütsel direnci etkileyen faktörler: **örgüt kültürü**, **örgüt yapısı**, **yeniliğin türü** ve **yenilikten etkilenen görevler**.\n\n**Sanal organizasyonlar** bu faktörlerden değildir.",
    'a8130b': "Porter'ın değer zincirindeki **temel (birincil) faaliyetler**: **tedarik (girdi) lojistiği**, **operasyonlar** (üretim), **sevkiyat (çıktı) lojistiği**, **pazarlama ve satış**, **servis**.\n\n**Düşük maliyet liderliği** bir faaliyet değil, rekabet **stratejisidir**.",
    '46e347': "**Eşzamanlı mühendislik**: ürün tasarımı ve üretim süreçlerinin birbiri ardına değil, **aynı anda (senkron)** ve **çok fonksiyonlu ekiplerce** yürütüldüğü yaklaşımdır. Ürünün pazara çıkış süresini kısaltır.",
    'c00439': "**Patent**: bir buluşun sahibine, genellikle **20 yıl** süreyle koruma sağlayan haktır. Temel kavramları **orijinallik, yenilik ve buluştur**.\n\n**Telif hakları** ise eser sahibinin fikir ve sanat eserlerini korur.",
    '76d12c': "**Casus yazılım (spyware)**: son kullanıcılar hakkında özel bilgi toplar (I) ve kullanıcı internette gezinirken girdiği adreslerden bilgi elde edip bunu **başkasına iletir** (II).\n\nKendini kopyalayıp çoğaltmak (III) **virüs ve solucanların** özelliğidir. Cevap **I ve II**.",
    '3f9c97': "**Hesap verebilirlik**: çalışanların yetki ve sorumluluklarının belirlenmesi, bir olumsuzlukta **kimin, kime karşı sorumlu olduğunun** bilinmesi ve bu sorumluluğun üstlenilmesidir.",
    'e2a6f3': "Eğitim ihtiyaçları, eğitim planları ve kayıtları, işe alım kriterleri, mülakat sonuçları ve özgeçmişler personelle ilgili bilgilerdir. Bunlar ERP'nin **İnsan Kaynakları Modülü**'nde yönetilir.",
    '62a946': "Tedarik zinciri yönetiminin faydaları: **teslim performansının iyileşmesi**, gecikme ve beklemelerin azalması, **hizmet kalitesinin artması**, **toplam lojistik maliyetlerinin azalması** ve **envanterin (stokların) azaltılması**.\n\nEnvanterin **artırılması** bir fayda değildir.",
    '360bfc': "**Çevik tedarik zinciri**, değişken talebe hızlı uyum sağlamayı hedefler. **Yaşam döngüsü kısa yenilikçi ürünler** (moda, teknoloji) için uygundur.\n\nDeğer katmayan adımların ortadan kaldırılması ve sürekli iyileşme ise **yalın** tedarik zincirinin özellikleridir.",
    # 2023-2024
    'cd9b0d': "**Açık sistem**: çevresiyle etkileşim içinde olan, **çevresel değişikliklere göre pozisyon alan** (uyum sağlayan) sistemdir.\n\n**Kapalı sistem** ise çevresiyle etkileşime girmez.",
    '03868c': "**Karar destek sistemi (KDS)**: yöneticilere, parametrelere göre **senaryolar üreterek** (\"ya şöyle olursa?\" analizi) ve **matematiksel modellerle** yarı yapısal ve yapısal olmayan kararlarda destek olan bilişim sistemidir.",
    '235707': "**Değer zinciri** (Porter): pazara sunulan ürün ya da hizmete **değer katan** ve **rekabet avantajı** sağlayan, birbirini izleyen faaliyetlerin bütünüdür. Temel ve destek faaliyetlerden oluşur.",
    'd94a89': "Yönetim sürecinin klasik aşamaları sırasıyla: **Planlama → Organize etme → Yöneltme → Denetim (kontrol)**.\n\nÖnce amaç ve yol belirlenir, sonra kaynaklar düzenlenir, çalışanlar yönlendirilir ve en son sonuçlar kontrol edilir.",
    'd3ea48': "**İş stratejisi**: değişen bir çevrede pazarın ihtiyaçlarını ve paydaş beklentilerini karşılamak için **kaynakları düzenleyerek** işletmenin avantaj elde etmesini sağlayan **uzun vadeli yön ve kapsamdır**.\n\nKısa-orta vadeli plan ya da sadece kriz yönetimi değildir.",
    '115830': "Değer zincirinde **destek faaliyetler**: **firma altyapısı** (muhasebe, finans, yönetim), **insan kaynakları yönetimi**, **teknoloji geliştirme (Ar-Ge)** ve **satın alma (tedarik)**.\n\n**Müşteri ilişkileri** (pazarlama, satış, servis) ise **temel** faaliyetlerdendir. Cevap **I ve II**.",
    '305661': "**Adil kullanım doktrini (fair use)**: telif hakkıyla korunan bir materyalin, izin alınmadan belirli durumlarda (eğitim, eleştiri, araştırma, yeni bir eser yaratma) **sınırlı olarak kullanılmasına izin veren** düzenlemedir.",
    'df3107': "İş etiğine ilişkin temel görüşler (yaklaşımlar): **faydacı yaklaşım**, **haklar teorisine dayanan yaklaşım**, **adalet yaklaşımı** ve **toplumsal sözleşme yaklaşımı**.\n\n**Değerler eğitimi yaklaşımı** bu temel görüşlerden değildir.",
    '001caf': "**Norm**: yargılama ve değerlendirmenin yapıldığı **ölçüt**, uyulması gereken **kuraldır**. Toplumsal davranışları düzenleyen yazılı ya da yazısız kurallar normdur.",
    'fe39ef': "**Faaliyet bazlı muhasebe (maliyetleme)**: maliyetleri faaliyetlere göre izleyerek bir ürün, hizmet ya da hasta grubunun **gerçek maliyetini** hesaplar. Bu yüzden kliniğe yatan hastaların maliyetini analiz etmek için uygundur.",
    'd4237c': "**Kurumsal kaynak planlaması (ERP)**: işletmenin tüm fonksiyonlarını (satın alma, üretim, satış, finans, insan kaynakları) **tek bir entegre sistemde** birleştirir. Böylece bilgi, mal ve para akışı eş zamanlı ve kusursuz yürütülür.",
    'a1f98c': "Müşteri ilişkileri yönetimi süreç modelinin bileşenleri: **strateji geliştirme**, **değer yaratma**, **çok kanallı entegrasyon**, **bilgi yönetimi** ve **performans değerlendirme** süreçleri.\n\n**Teknoloji üretme süreci** bu modelde yer almaz.",
    '03bb9b': "Satın alma, üretim, satış, depo, muhasebe ve insan kaynakları gibi fonksiyonların **tek bir iş akışında birleştirilmesi** ERP'nin **entegrasyon** özelliğidir. Veri bir kez girilir ve tüm birimler aynı veriyi kullanır.",
}

E.update({
    # 2022-2023
    'ed5458': "Bilginin niteliklerinden biri **sade ve ekonomik olmasıdır**: gereğinden fazla bilgi (bilgi yığını) karar vericinin asıl gerekli bilgiye ulaşmasını zorlaştırır. Bu yüzden bilgi öz, sade ve elde edilmesi ekonomik olmalıdır.",
    'b604b8': SERVIS + "\n\n**Postane** hizmet ürettiği için bir **servis sistemidir**; \"üretim sistemidir\" ifadesi yanlıştır.",
    '9b833f': "Bilgi üretim süreçlerinden **durum bilgisi üretme** sürecinde, toplanan veriler **betimsel istatistik** yöntemleriyle (ortalama, yüzde, tablo, grafik) özetlenerek mevcut durumu anlatan **özet bilgi** türetilir.",
    '38411b': "Günümüzde karar vermeyi zorlaştıran nedenler: alternatif sayısının **artması**, belirsizliğin artması, sistemlerin karmaşıklaşması, hata maliyetinin yükselmesi ve küreselleşmeyle rekabetin **artması**.\n\nRekabet **azalmıyor**, artıyor; bu yüzden B ifadesi bir neden değildir.",
    'e33e01': "Porter'ın **beş rekabet gücü**: **sektördeki rekabetin şiddeti**, **yeni girenlerin tehdidi**, **ikame ürünlerin tehdidi**, **alıcıların pazarlık gücü** ve **tedarikçilerin pazarlık gücü**.\n\n**Düşük maliyet liderliği** bir rekabet faktörü değil, Porter'ın genel rekabet **stratejilerinden** biridir.",
    '5b7ff3': "Değer zincirinde **destek faaliyetler**: firma altyapısı, insan kaynakları yönetimi, **teknoloji geliştirme (Ar-Ge)** ve satın alma.\n\nSatış, satış sonrası hizmet, üretim ve tedarik lojistiği ise **temel (birincil)** faaliyetlerdir.",
    '81ff22': "E-iş stratejileri; iş ortaklarıyla elektronik işbirliği, örgüt içi elektronik işlemler, e-öğrenme ve müşterilere elektronik hizmet gibi eylemleri kapsar.\n\n**İşlerin dikey, yatay ve mekânsal olarak farklılaştırılması** ise **organize etme** (örgütleme) işlevinin tanımıdır.",
    '5fbbaf': "**Kışkırtıcı posta (flaming)**: aşırı eleştirel, onur kırıcı, saygısız bir dille yazılmış e-posta ya da forum mesajlarının kullanıcı gruplarına gönderilmesidir.\n\n**Posta bombardımanı** ise bir adrese çok sayıda e-posta gönderilerek sistemin kilitlenmesidir.",
    'fecceb': "I. Başka işletmelere üretme/pazarlama yetkisi veren anlaşma **lisans anlaşmasıdır**.\nII. Genellikle 20 yıllık koruma **patentin** özelliğidir.\nIII. Edebi, müzikal, sanatsal eserlerin yazarlarını koruyan yasalar **telif hakları yasasıdır**.\n\nTelif hakkıyla ilgili doğru ifade **yalnız III**'tür.",
    '59acd9': "Etik sorunlar ağırlığına göre sınıflandırılabilir:\n• **Küçük**: birkaç kâğıt almak, iş saatinde oyun oynamak.\n• **Orta**: **başka birinin e-postasını okumak** gibi mahremiyet ihlalleri.\n• **Büyük**: zimmete para geçirmek, işletme kayıtlarını rakiplere satmak.",
    'dd9629': "İş etiğine ilişkin temel yaklaşımlar: **faydacı yaklaşım**, **haklar teorisine dayanan yaklaşım**, **adalet yaklaşımı** ve **toplumsal sözleşme yaklaşımı**.\n\n**Stratejik yaklaşım** bunlardan biri değildir.",
    '2e8ef2': "**Casus yazılım (spyware)**: kullanıcının internette gezindiği adreslerden ve bilgisayarından bilgi toplayıp bu bilgileri **başka birine ileten** zararlı yazılımdır.\n\nÇerezler küçük bilgi dosyalarıdır; solucan ve virüsler ise kendini çoğaltan zararlı yazılımlardır.",
    '2b29b8': "Dünya (Global) Tedarik Zinciri Forumu'nun temel süreçlerinden **talep yönetimi süreci**, müşterilerin **neyi, ne miktarda ve ne zaman** satın alacağını **tahmin etmeye** ve bunu üretim/tedarik kapasitesiyle dengelemeye odaklanır.",
    'f5265f': ANALITIK_MIY + "\n\nSatış, pazarlama ve servis gibi **ön büro faaliyetlerinin otomasyonuna** odaklanan tür **operasyonel MİY**'dir.",
    'c30bfc': "ERP'nin **malzeme yönetimi modülü**: ürün ağacı/reçete verisi, satın alma miktarları, depolama ve **envanter (stok) kayıtlarının** tutulup izlenmesinde kullanılır.",
    'c30e25': "ERP'nin gelişim sürecindeki öncülleri: **MRP** (malzeme ihtiyaç planlaması) → **CRP** (kapasite ihtiyaç planlaması) → **MRP II** (üretim kaynakları planlaması) → **DRP** (dağıtım kaynakları planlaması) → **ERP**.\n\n**Tedarik zinciri yönetimi (TZY)** ERP'nin öncülü değil, onunla birlikte/sonra gelişen ayrı bir yaklaşımdır.",
    '17343b': "Tedarik zinciri **tedarikçilerle başlar** (hammadde), üreticiler, distribütörler ve perakendecilerden geçerek **müşterilerle son bulur**.",
})
