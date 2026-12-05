# Turizmde Otomasyon Sistemleri — açıklamalar
TESTS = [
    ('98901325', '2025-2026-guz-ara', '2025-2026 Güz Ara Sınavı'),
    ('35c97518', '2024-2025-guz-ara', '2024-2025 Güz Ara Sınavı'),
    ('11e5d057', '2023-2024-guz-ara', '2023-2024 Güz Ara Sınavı'),
    ('241ca5fc', '2022-2023-guz-ara', '2022-2023 Güz Ara Sınavı'),
    ('af30c9a6', '2021-2022-guz-ara', '2021-2022 Güz Ara Sınavı'),
]

AKILLI_BOYUT = ("Akıllı sistemlerin hizmet kalitesine etki eden boyutları, hizmet kalitesi (SERVQUAL) boyutlarına dayanır: **somutlaştırma (fiziksel özellikler)**, güvenilirlik, heveslilik/yanıt verebilirlik, güven ve empati.\n\n"
                "İklimlendirme, sadakat, kaynak ve sorumluluk bu boyutlar arasında yer almaz.")
YBS = ("**Yönetim bilgi sistemi (YBS)**: yöneticilerin **sorun çözme ve karar alma** süreçlerinde ihtiyaç duyduğu bilgileri doğru zamanda ve doğru biçimde sağlayan sistemdir.\n\n"
       "Muhasebe, pazarlama gibi bilgi sistemleri ise YBS'nin alt sistemleridir.")
OYS = ("**Otel (konaklama) yönetim sistemi**: konaklama işletmelerinde rezervasyon, resepsiyon, ön kasa, kat hizmetleri, muhasebe gibi yönetim süreçlerinin yürütülmesinde kullanılan yazılımlardır (ör. Opera, Elektra, Otello).")
HARCAMA = ("**Harcama döngüsü** (satın alma → ödeme) belgeleri: **satın alma emri**, teslim alma raporu, satıcı faturası, **mahsup fişi**, ödeme fişi, **çek kayıtları**.\n\n"
           "Kredi kullanım oranı, ücret bordrosu, mamul reçeteleri gibi belgeler bu döngüye ait değildir.")
YENILIKCI = ("Bilgi ekonomisinin **yenilikçilik** özelliği: işe yaramayan araçların ve süreçlerin **yaratıcılık** kullanılarak yeniden çözümlenmesi, sürekli yenilik yapılması gerekliliğidir.\n\n"
             "Diğer özellikler: dijitalleşme, sanallaşma, bütünleşme, aracısızlaşma, yakınlaşma, üret-tüketici, küreselleşme.")
BANKET = ("Banket organizasyonunda ilk anlaşma aşamasında sisteme girilen bilgiler: organizasyonun **tarihi**, başlangıç-bitiş saatleri, **cinsi**, garanti edilen kuver sayısı, **masa planı**, **akış programı**, menü vb.\n\n"
          "**Konaklama gün sayısı** banket organizasyonunun değil, konaklamanın bilgisidir.")
KIOSK = ("**Kiosk**: tesis içinde sabit duran, dokunmatik ekranlı multimedya noktalarıdır. Misafirler buradan danışma/konsiyerj hizmeti alabilir, akıllı kartlarına puan yükleyebilir ve tesis içi hizmetlere rezervasyon yapabilir.")
KURESEL = ("**Küreselleşme**: ürünlerin, fikirlerin, kültürlerin ve dünya görüşlerinin alışverişinden doğan **uluslararası bütünleşme** sürecidir.")
BORDRO = ("**Ücret bordrosu**: işverenlerin ödedikleri ücretlere ilişkin olarak tutmak **zorunda** oldukları belgedir; insan kaynakları (personel) döngüsünde kullanılır.")
SATIS_NOKTASI = ("**Satış noktaları (POS) yönetim sistemleri**: ağırlama işletmelerinde sipariş alma, satış, ödeme ve faturalandırma gibi günlük işlemlerin **daha pratik ve hızlı** yürütülmesini sağlar.")
HASILAT = ("**Hasılat (gelir) döngüsü** satışla başlar, tahsilatla biter. Kullanılan belgeler: müşteri siparişi, **onaylı fiyat listesi**, **sevk irsaliyesi**, **satış faturası**, özet satış raporu, aylık müşteri borç raporu.\n\n"
           "Çek kayıtları ve teslim alma raporu **harcama döngüsüne**, mamul talep formu **üretim döngüsüne** aittir; F/K oranı ise bir finansal orandır.")
MBS_ILKE = ("Muhasebe bilgi sisteminin oluşturulmasında dikkate alınan ilkeler: **uygun maliyet**, **raporlama**, **insan etkeni**, **örgüt yapısı**, veri biriktirme ve işleme, esneklik ve kontrol ilkeleri.")
DONEM = ("Bilgi teknolojilerinin gelişim süreci dört dönemde incelenir: **veri (bilgi) işleme dönemi**, **mikro dönem**, **ağ dönemi** ve **büyük veri dönemi**.")
TEK_IS = ("Yapılan işlere göre donanımlar ikiye ayrılır:\n• **Tek bir iş için kullanılanlar**: plaka tanıma, araç takip, otomatik kapılar, deprem tanıma sistemleri.\n• **Birden çok iş yapabilenler**: sunucu ve terminal bilgisayarlar, güvenlik ve kamera sistemleri gibi çok amaçlı donanımlar.")
GARSON = ("**Garson asistanları**: garson, barmen gibi servis personelinin kullandığı mobil uygulamalardır. Müşterinin tüketim tercihleri gibi bilgileri personele iletir, siparişin hızlı alınmasını sağlar.")
ELEKTRA_OPEX = ("**Elektra OPEX** modülü, işletmenin envanterindeki cihazların **teknik servis ve bakım** süreçlerini yönetir: cihaz listeleri, kullanım kılavuzları, bakım talimatları ve garanti bilgileri bu modülde takip edilir.")
IK_PERF = ("**İK performans yönetimi** modülü ile iş tanımları yapılır, personel bilgileri ve performansı takip edilir, eğitim programları oluşturulur.\n\nBordro modülü ise ücret hesaplamalarıyla ilgilidir.")
MALIYET = ("**Maliyet**: hedeflenen bir sonuca (ör. bir ürün ya da hizmet üretimi) ulaşmak için katlanılan fedakârlıkların **toplam parasal değeridir**.")
SPA_UYE = ("SPA, spor ve güzellik merkezi yönetim sistemlerinde **üyelik yönetimi**; üyelerin kişisel bilgileri, giriş-çıkış kayıtları, geliş analizleri ve toplu e-posta/SMS gibi iletişim işlevlerini kapsar.")
SATINALMA = ("Satın alma, tedarik zinciri ve stok yönetimi sürecinin aşamaları: **ihtiyaçların tespiti**, **iç istek**, **tedarikçi belirleme**, **satın alma sözleşmesi**, mal kabul ve stok takibi.")

E = {
    '10dd20': "Otel yönetim sistemlerinin amaçları: yönetime zamanında ve kapsamlı rapor sunmak, gereksiz belge ve işlem sayısını azaltmak, müşteri hizmetlerini geliştirmek ve faaliyetler üzerinde daha iyi denetim sağlamak.\n\n"
              "Sistem **işletmenin** kontrolünü güçlendirir; **tüketiciye** müşteri döngüsünü izleme ve denetleme imkânı sağlamak bir amaç değildir.",
    '96061e': AKILLI_BOYUT,
    '19e542': AKILLI_BOYUT,
    '161464': "**Bilgi toplumu**: entelektüel sermayenin (bilgi, beceri) fiziksel kaynakların (toprak, makine) önüne geçtiği; teknolojinin bilginin **üretilmesi ve paylaşılması** için kullanıldığı toplumdur.\n\nTarım ve sanayi toplumlarından sonra gelen değişim dalgasıdır.",
    '1afa44': "**Takip işlemleri**: müşterilere yönelik özel uygulamalar (doğum günü, özel istekler, VIP uygulamaları vb.) hakkında departmanlar arasında iletişim sağlamak için listeler hazırlanmasıdır.",
    '105f0e': YBS,
    '371690': "Satış noktasında (POS) kullanılan bilgi teknolojileriyle stoklarda barkod kullanma, kasa takibi ve stok bağlantısı, misafir harcama limitlerini kontrol etme ve adisyonu otomatik olarak oda hesabına aktarma yapılabilir.\n\n"
              "**Personel performansını belirlemek** satış noktası uygulaması değildir; insan kaynakları sürecinin konusudur.",
    '6b0974': OYS,
    '8a2741': HASILAT + "\n\n**Pazarlama listesi** bu döngünün belgelerinden değildir.",
    'd8df24': YENILIKCI,
    '005ae2': YENILIKCI,
    '5d4637': GARSON,
    '0054aa': BANKET,
    '0b46eb': BANKET,
    'd256e8': "Yiyecek içecek ve eğlence yönetim sistemleri: satın alma-tedarik zinciri-stok yönetimi, **satış noktaları (POS)**, **etkinlik, toplantı ve banket** yönetimi, **SPA, spor** vb. merkezler için yönetim sistemleri.\n\n"
              "**Kat hizmetleri yönetim sistemi** ise konaklama (ön büro) yönetim sistemlerinin bir parçasıdır.",
    '8838ea': "Otello Hospitality ERP ile giriş-çıkış (check-in/out), emniyet kimlik bildirimi, kayıp-bulundu takibi, gün sonu işlemleri gibi **konaklama işletmesi** işlemleri yürütülür.\n\n"
              "**Paket tur işlemleri** bir otel yönetim sisteminin değil, seyahat acentesi/tur operatörü yazılımlarının konusudur.",
    '25b13f': HARCAMA,
    'adfcde': HARCAMA,
    'ed3f83': "Bilgi teknolojilerinin bugün ulaştığı noktayı temsil eden kavramlar: **bulut bilişim**, **nesnelerin interneti**, **yapay zekâ**, **artırılmış gerçeklik**, büyük veri.\n\n"
              "**Kaydi para** (banka hesaplarındaki para) bir bankacılık/ekonomi kavramıdır, bilgi teknolojisi kavramı değildir.",
    'c9f492': "Bir bilgisayar sisteminde temel olarak **giriş birimleri**, **merkezi işlem birimi (CPU)**, **çıkış birimleri**, bellek/depolama ve **iletişim birimleri** bulunur.\n\n**Kopyalama birimi** diye bir temel birim yoktur.",
    'ac3571': "Günümüzde artan rekabet koşullarında en değerli üretim faktörü **bilgi** kabul edilir. Klasik üretim faktörleri (toprak, emek, sermaye, girişimci) bilgi ile birlikte kullanıldığında değer kazanır.",
    '200b8f': "**İş zekâsı (Business Intelligence) modülü**: konaklama yönetim sistemindeki verilerden **raporların ve grafiklerin** üretildiği, yöneticilere analiz ve karar desteği sağlayan modüldür.",
    'da3231': "**Cari hesap**: işletmenin **müşterileri ve tedarikçileri** ile arasında geçen tüm alacak-borç işlemlerinin toplandığı hesaptır.",
    '14ba3b': "Resmî cevap anahtarında bu sorunun cevabı **E (Üstbilgi yönetimi)** olarak verilmiştir.\n\n"
              "Not: Entelektüel sermayenin yönetimi genel literatürde çoğunlukla \"bilgi yönetimi\" olarak da anılır. Sınavda bu soru çıkarsa anahtardaki cevabı (**üstbilgi yönetimi**) esas alın.",
    '80f87c': "Bilgisayarı oluşturan donanım parçaları: **giriş donanımları**, **çıkış donanımları**, **iç donanımlar** (anakart, işlemci, bellek vb.) ve **dış donanımlar**.\n\n\"Veri işleme donanımları\" bu sınıflandırmada yer almaz.",
    'bd41be': IK_PERF,
    '66cb54': "Elektra otel yönetim sistemi modüler bir yapıya sahiptir: **iSafe**, **sadakat yönetimi**, **POS yönetimi**, **üyelik yönetimi**, OPEX, kanal yönetimi, ElektraPhone, Kimlikokur gibi modüller bulunur.\n\n"
              "**Kayıt kartı** bir modül değil, check-in sırasında doldurulan belgedir.",
    '1792a9': "**Yapay zekâ**: bir bilgisayarın ya da bilgisayar kontrolündeki bir robotun, çeşitli faaliyetleri **zeki canlılara benzer şekilde** yerine getirme kabiliyetidir.\n\nB nesnelerin internetini, D artırılmış gerçekliği, E bulut bilişimi tanımlar.",
    '68028d': "Konaklama yönetim sistemlerindeki muhasebe modülleri kâr-zarar analizi, finansal planlama, stok ve maliyet analizleri, e-fatura işlemleri gibi **mali** işlevleri yürütür.\n\n**Oda değişimleri** resepsiyon (ön büro) işlemidir.",
    '04829e': "Bilgi güvenliğini ihlal eden olaylar: **oltalama (phishing)**, **taşınır cihaz kaybı**, **bilgi sızdırma**, **port tarama**, kötü amaçlı yazılımlar vb.\n\n**Yetkilendirme** ise bilgi güvenliğini **sağlayan** bir önlemdir.",
    '2086b2': ELEKTRA_OPEX,
    'daee2d': TEK_IS,
    'af41c8': TEK_IS + "\n\nBu yüzden **güvenlik ve kamera sistemleri** tek bir iş için kullanılan donanımlardan sayılmaz.",
    'a94dc9': "**Konaklama yönetim sistemi**: konaklama tesislerinde rezervasyon, resepsiyon, ön kasa, kat hizmetleri gibi **operasyonel süreçlerin** yürütülmesinde kullanılan bilgi-iletişim teknolojilerinin genel adıdır.",
    '071389': "Veri → bilgi → bilgelik hiyerarşisinde **bilgi (enformasyon)**: verilerin karar alma sürecine destek olacak şekilde **işlenmiş, yorumlanmış ve yapılandırılmış** hâlidir.\n\n**Veri** ise işlenmemiş ham gerçeklerdir.",
    'd9723b': SATINALMA + "\n\nRaporlama bu aşamalardan biri olarak sayılmaz; bu yüzden cevap **II ve III**'tür.",
    'd21b81': SATINALMA + "\n\n**Üye cari hesabı oluşturma** bu sürecin aşaması değildir (üyelik yönetiminin konusudur).",
    '01fbdc': "Bilgisayarlı muhasebede kayıt ve rapor sisteminin aşamaları: **kanıtlayıcı belgeler** → **muhasebe fişleri** → **muhasebe defterleri** → **muhasebe raporları**.\n\n\"İletişim fişleri\" diye bir aşama yoktur.",
    '067e9d': BANKET + "\n\n**Çalışacak servis personeliyle ilgili özel bilgiler** ilk anlaşma aşamasında sisteme girilmek zorunda değildir.",
    '9b8249': "**Personel performans denetimi uygulamaları**: servis personelinin kullandığı mobil cihazlar üzerinden müşterilerin **sipariş verme ve servis bekleme sürelerinin** takip edilmesini ve yoğunluklara anında müdahale edilmesini sağlar.\n\nGarson asistanları ise daha çok sipariş alma ve müşteri tercihlerini personele iletme işlevi görür.",
    '8bafd1': "Bilgisayar destekli üretim planlamada veri ve bilgi akışı: siparişlere **numara verilir**, siparişler **açık üretim emirleri dosyasına** eklenir, siparişleri karşılamaya ve gereken malzemeye ilişkin **raporlar** oluşturulur.\n\n**Rakiplere bilgilendirme geçmek** bu süreçte yer almaz.",
    '55584b': SPA_UYE + "\n\nVerilen dört öğenin tamamı üyelik yönetiminde bulunur.",
    'e2d5b5': SATIS_NOKTASI,
    '34f4f2': SATIS_NOKTASI + "\n\nPOS da aynı kavramın kısaltmasıdır, ancak soru \"noktalar\" dediği için anahtarda cevap **satış noktaları** olarak verilmiştir.",
    '46728b': MALIYET,
    '8051d5': "**Maddi duran varlıklar**: işletmenin faaliyetlerinde **sürekli** (bir yıldan uzun süre) kullanmak amacıyla edindiği fiziki varlıklardır (bina, makine, taşıt, demirbaş vb.).\n\nDönen varlıklar ise kısa sürede nakde dönüşecek varlıklardır.",
    '3addc1': "Salon düzenlemelerinde kullanılan uzun masa düzenleri: **I düzeni**, **T düzeni**, **U düzeni**, **E düzeni**.\n\n**Y düzeni** bu düzenler arasında yer almaz.",
    '8dcbb9': KIOSK,
    '2454ff': "Bilgisayarda elde edilen dosyaların çıkışını göstermek **çıkış birimlerinin** işidir: monitör, yazıcı, **datashow (projeksiyon)** gibi.\n\nTarayıcı, fare, mikrofon ve klavye **giriş birimleridir**.",
    '9cbad8': "Windows, Windows Server, macOS, Android ve Linux **işletim sistemi yazılımlarıdır**. Bilgisayar donanımını yönetir ve uygulama yazılımlarının çalışmasını sağlarlar.",
    'f3e9ed': DONEM + "\n\n**Geçiş dönemi** bu dönemler arasında yer almaz.",
    'b31b6d': DONEM + "\n\n**İcat dönemi** bu dönemler arasında yer almaz.",
    '65c396': "Otello Hospitality ERP'de **ön büro modülü** altında misafirle doğrudan ilgili alt modüller bulunur; **SPA ve güzellik merkezi modülü** bunlardan biridir.\n\nİnsan kaynakları, stok-satın alma ve muhasebe ise arka büro (back office) modülleridir.",
    'db4959': "**Raporlama ilkesi**: muhasebe bilgi sisteminin, mali tabloları ve diğer raporları **düzenli olarak ve gerçeği yansıtacak** şekilde hazırlaması gerektiğini ifade eder.",
    '5ba7a1': "Opera OYS'de **ön kasa (cashiering)** işlevi altında faturalandırma, ödeme alma, döviz bozdurma, harcama girişleri ve transferleri, harcama makbuzları gibi işlemler yapılır.",
    'b0c023': "POS sisteminin donanımları: **el terminalleri**, **sabit terminaller**, **sipariş yazıcıları**, makbuz yazıcıları ve iletişim birimi.\n\n**Rezervasyon terminali** POS donanımı değildir.",
    '1d73ba': "Sanayi toplumunu şekillendiren teknolojik unsurlar: kas gücünü ikame eden **makineler**, mekanik teknoloji devrimi, montaj hattına dayalı üretim ve **görsel ve yazılı kitle iletişim araçları**.\n\nBilgisayarlar, bilgi teknolojileri ve internet ise **bilgi toplumunun** unsurlarıdır.",
    '7d2651': "Bilgi toplumunu şekillendiren teknolojik unsurlar: **beyin gücünü takviye eden bilgisayarlar**, bilgi teknolojileri devrimi, bilgi ve yönetim teknolojilerine dayalı üretim teknikleri.\n\nMakineler, mekanik teknoloji ve montaj hattı **sanayi toplumuna** aittir.",
    '1a2a91': "**Aracısızlaşma**: dijital iletişim ağları sayesinde üretici ile tüketici arasındaki aracıların ortadan kalkması, tüketicinin üreticiye **doğrudan** ulaşabilmesidir.",
    '8fa367': "Bilgi yönetim sürecinin aşamaları: bilginin **üretilmesi (elde edilmesi)**, **depolanması**, **paylaşılması** ve **kullanılması**.\n\n\"Bilginin aranması\" ayrı bir aşama olarak sayılmaz.",
    'e8415f': HASILAT,
    '2f0dd8': HASILAT,
    'd1daa7': "Maddi duran varlık sayılabilmesi için varlığın: **maddi bir yapısı** olmalı, faaliyet döneminden **uzun ömürlü** olmalı, işletmenin faaliyetlerinde kullanılmak (ya da kiralanmak) için edinilmiş olmalı ve **işletmeye ait** olmalıdır.\n\n**İstihdam yaratmak için edinilmiş olması** böyle bir koşul değildir.",
    '944152': "Konaklama yönetim sistemlerine entegre edilen üçüncü parti destek sistemleri: **kimlik okuma**, **turnike** ve geçiş kontrol, **e-posta ve toplu SMS**, **internet güvenliği** sistemleri gibi.\n\n**Muhasebe** ise sistemin kendi temel modüllerinden biridir; üçüncü parti destek sistemi sayılmaz.",
    '3691c1': "Kongre, fuar vb. organizasyonlarda kullanılan üçüncü parti destek sistemlerinin işlevleri: geçiş kontrolü ve denetimi, **otomatik kayıt**, raporlama, ziyaret istatistikleri, **simultane tercüme** gibi destek hizmetleri.\n\n**Satış işlemleri** bu destek sistemlerinin temel fonksiyonu değildir.",
    'eb3160': "Kongre, fuar vb. organizasyonlarda kullanılan üçüncü parti destek sistemlerinin işlevleri: **otomatik kayıt**, **pazarlama işlemleri**, **raporlama**, **ziyaret istatistikleri tutma**, geçiş kontrolü.\n\n**Maliyetlendirme** bu sistemlerin temel fonksiyonu değildir.",
    '84a4b6': KURESEL,
    '00cd02': "**Müşteri ilişkileri yönetimi (CRM) sistemleri**: misafir deneyimini artırma, sadakat programları, misafir değerlendirme, mobil uygulamalar ve üyelik sistemleri gibi **müşteriyle uzun süreli ilişki** kurmaya yönelik uygulamaları kapsar.",
    '3ba022': BORDRO,
    'def87e': BORDRO,
    'fc8e44': "Opera OYS'nin temel işlevleri rezervasyon (yeni rezervasyon, grup işlemleri), resepsiyon (oda tahsisi), ön kasa, odalar yönetimi ve hızlı tuşlar gibi diğer işlemlerdir.\n\n**İş zekâsı** Opera'nın temel işlevleri arasında sayılmaz.",
    '8de892': "Konaklama yönetim sistemlerindeki **satış noktası (POS) yönetimi** en çok **yiyecek-içecek satışlarında** (restoran, bar, oda servisi) kullanılır. Bu satışlar doğrudan misafirin oda hesabına aktarılabilir.",
    '09647e': "Muhasebe bilgi sisteminin alt döngüleri: **hasılat (gelir) döngüsü**, **harcama döngüsü**, **üretim döngüsü**, **insan kaynakları (personel) döngüsü** ve **finansman döngüsü**.",
    '3ecc62': "**U şeklinde masa düzeni**, katılımcıların birbirini ve sunum yapan kişiyi rahatça görebildiği bir düzendir. Bu yüzden **az misafirli iş toplantıları**, eğitim ve seminerler için uygundur.",
    'dcf809': "Bilgi yönetiminin temel unsurları: **liderlik**, **kültür**, **teknoloji** ve **ölçüm**.\n\n**Kararlılık** bu unsurlar arasında yer almaz.",
    '5020f1': "SPA, spor, güzellik merkezlerinde kullanılan otomasyon sistemlerinin bileşenleri: **üyelik yönetimi**, **rezervasyon (randevu) yönetimi**, **satış noktaları yönetimi**, **stok yönetimi**.\n\n**Araç yönetimi** bu bileşenlerden biri değildir.",
    '6e649c': MBS_ILKE + "\n\n**İçe dönük olma ilkesi** bu ilkelerden biri değildir.",
    '5c13e7': MBS_ILKE + "\n\nSeçeneklerde yer alanlardan yalnızca **uygun maliyet ilkesi** bu ilkelerdendir.",
    '7867a5': "Bulut teknolojilerinde yazılım ve sunucular internet üzerinden **kiralanarak** kullanılır. Bu yüzden işletmenin pahalı sunucu ve lisans almasına gerek kalmaz; **ilk yatırım maliyeti ortadan kalkar**.\n\nİşgücünü tamamen kaldırmaz ve internet ihtiyacını azaltmaz, aksine artırır.",
    '980037': "**Ön kasa işlemleri**: misafir hesaplarının tutulması, ödeme alma, faturalandırma, **döviz işlemleri**, kasa kapanışı gibi finansal işlemlerdir.\n\nOda temizliği kat hizmetlerinin, rezervasyon kaydı rezervasyon biriminin işidir.",
    '8fe7c9': "Muhasebe bilgi sisteminin yöneticilere en önemli katkısı, **karar alma sürecinde** kullanılacak **maliyet ve finansal verileri** zamanında ve doğru biçimde sunmasıdır.",
    '690d82': "**Sabit terminal**: kasanın bulunduğu noktada duran, tüm menünün görülebildiği bilgisayardır. Sipariş alma, adisyon ve fatura yazdırma, hesap kesme ve tahsilat gibi işlemler burada bir arada yapılır.\n\n**El terminali** ise garsonun masada sipariş aldığı taşınabilir cihazdır.",
    'c02e7c': "Bilginin değerini belirleyen unsurlar: **doğruluk**, **zamana uygunluk**, **eksiksiz olma (tamlık)**, **yerindelik (ilgililik)**, ekonomiklik vb.\n\n**Dışsallık** bir ekonomi kavramıdır; bilginin değerini belirleyen unsurlardan değildir.",
    'd511ed': "**Bilgi**: düşünme, yargılama, akıl yürütme, okuma, araştırma, gözlem ve deney sonucunda elde edilen **düşünsel ürün** ya da öğrenilenlerdir.\n\nVeri ise işlenmemiş ham gerçeklerdir.",
    '49d337': "**Bilgi teknolojileri**: **donanım, yazılım ve iletişim** teknolojilerinden oluşan, bilgisayar temelinde gelişen teknolojilerdir. Bilginin toplanmasını, işlenmesini, saklanmasını ve iletilmesini sağlar.",
    '6eaa4f': "**Kurumsal kaynak planlaması (ERP) sistemi**: bilgi teknolojileriyle işletmenin **tüm kaynaklarını** planlayan ve tüm bilgi gereksinimlerini karşılamayı amaçlayan, **tamamen entegre** bir iş yönetim sistemidir.",
    '9dd367': "**Teletype (teleks) makineleri**, otel işletmelerinde bilinen ilk bilgisayar sistemleridir. Elektromekanik cihazlar olup bir noktadan bir veya birden çok noktaya **yazılı mesaj** gönderip almak için kullanılmıştır.",
    '0a1d28': "**Check-in**: misafirin konaklama işletmesine girişinde yapılan kayıt ve oda tahsisi işlemleridir.\n\n**Check-out** ise ayrılış sırasında hesap kapatma işlemidir.",
    'f90905': "Konaklama yönetim sistemlerinin temel işlevleri: **rezervasyon**, **resepsiyon**, ön kasa, kat hizmetleri, **muhasebe** ve **gün sonu** işlemleri.\n\n**Paket tur oluşturma** seyahat acentelerinin işidir.",
    '615947': "Ağırlama işletmeleri için satış noktaları (POS) yönetim sistemi sunan yazılımlara örnekler: **Protel**, **Talya Bilişim**, **Akınsoft**, **Simpra**.\n\n**Webinar** bir POS yazılımı değil, internet üzerinden yapılan **çevrim içi seminer** demektir.",
}
