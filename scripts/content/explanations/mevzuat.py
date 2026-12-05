# Turizm Mevzuatı — açıklamalar
TESTS = [
    ('905da621', '2025-2026-guz-ara', '2025-2026 Güz Ara Sınavı'),
    ('b817ab2f', '2024-2025-guz-ara', '2024-2025 Güz Ara Sınavı'),
    ('d9f4552a', '2023-2024-guz-ara', '2023-2024 Güz Ara Sınavı'),
    ('500ab638', '2022-2023-guz-ara', '2022-2023 Güz Ara Sınavı'),
    ('fbb8f69e', '2021-2022-guz-ara', '2021-2022 Güz Ara Sınavı'),
]
PATCHES = {
    ('500ab638', 1): {'options': {'E': 'Medeni Hukuk'}},
    ('500ab638', 12): {'options': {'A': 'Gençlik Turizmi'}},
}

KAMU = ("**Kamu hukukunun alt dalları:** anayasa hukuku, idare hukuku, ceza hukuku, vergi hukuku, devletler genel hukuku.\n"
        "**Özel hukukun alt dalları:** medeni hukuk, borçlar hukuku, ticaret hukuku, devletler özel hukuku.\n\n")
BORCLAR = ("Turizm işletmeleri, seyahat acenteleri, tur operatörleri ve turistler arasındaki ilişkiler **sözleşmelere** dayanır (paket tur, konaklama, devre tatil sözleşmeleri). Sözleşmeler **borçlar hukukunun** konusudur; bu yüzden turizm hukuku en yakından **borçlar hukukuyla** ilişkilidir.")
AMAC = ("Bir seyahatin turizm hareketi sayılıp sayılmayacağına genellikle **seyahatin amacına** bakılarak karar verilir: dinlenme, eğlenme, kültür, sağlık gibi amaçlar turizmdir; ancak çalışmak veya sürekli yerleşmek amacıyla yapılan seyahatler turizm sayılmaz.")
YABANCI_TURIST = ("Uluslararası Seyahat Konferansı'na göre başka bir ülkeden gelip o ülkede **24 saatten fazla** kalan ya da **en az bir geceleme** yapan kişi **yabancı turisttir**.\n\n24 saatten az kalan ve geceleme yapmayan kişi ise **günübirlikçidir (ekskürsiyonist)**.")
UNWTO = ("**BM Dünya Turizm Örgütü (UNWTO)**: **sürdürülebilir, sorumlu ve evrensel olarak erişilebilir** turizmin tanıtımından sorumludur. **Küresel Turizm Etik Kuralları**'nın uygulanmasını teşvik eder ve turizmi Sürdürülebilir Kalkınma Hedeflerine (yoksulluğun azaltılması vb.) ulaşmada bir araç olarak destekler.")
BAKANLIK = ("Kültür ve Turizm Bakanlığı'nın görevleri: turizme elverişli imkânları değerlendirmek, tarihî ve kültürel varlıkları korumak, tanıtım hizmetlerini yürütmek, yatırımları yönlendirmek.\n\n"
            "**Seyahat acentesi üyelerinin mesleki gelişimine destek** olmak Bakanlığın değil, bir meslek kuruluşu olan **TÜRSAB'ın** görevidir.")
KRUVAZIYER = ("**Kruvaziyer turizmi**: \"yüzen otel\" niteliğindeki gemilerde **konaklama, yeme-içme, eğlence ve spor** gibi hizmetlerin bir paket olarak sunulduğu, birden çok limanı kapsayan lüks bir tatil türüdür.")
INANC = ("Türkiye'de Hristiyanlık için önemli yerler: **Meryem Ana Evi** (Efes/Selçuk), **Alaşehir (Philadelphia) Kilisesi** (Yedi Kilise'den biri), **Pisidia Antiokheia'sı** (Aziz Pavlus'un ziyaret ettiği kent) ve **Ayasofya**.\n\n"
         "**Göbeklitepe** ise yaklaşık 12.000 yıllık **Neolitik** bir tapınak alanıdır; Hristiyanlıkla ilgisi yoktur.")
FIYAT = ("Turizm Teşvik Kanunu'na göre belgeli işletmeler fiyat tarifelerini müşteriye bildirmek zorundadır: yeme-içme ve eğlence tesisleri fiyatları liste hâlinde sunar, onaylı tarifeler istendiğinde verilir ve listelerde şikâyet mercilerinin iletişim bilgileri bulunur.\n\n"
         "Bu yüzden \"konaklama işletmelerinin oda fiyatlarını müşteriye **bildirme zorunluluğu yoktur**\" ifadesi **yanlıştır**.")
TTYD = ("**Türkiye Turizm Yatırımcıları Derneği (TTYD)**: kamu ve özel sektör eliyle yapılacak turizm yatırımlarını gerçekleştirecek **girişimci, yatırımcı ve yöneticileri bir araya getirir**; yatırımcıların ekonomik çıkarlarını korur ve turizm plan ve programlarına destek verir.")
TATIL_MELEGI = ("**TÜRSAB Tatil Meleği** projesi, **belgesiz (kaçak) seyahat acenteliği** faaliyetlerini ve bunun yarattığı **haksız rekabeti** önlemek amacıyla hazırlanmıştır.")
TURIST_TANIM = ("Turistik faaliyetlere katılanların **sosyoekonomik durumlarına** göre turizm türleri: **sosyal turizm** (dar gelirlilerin devlet/işveren desteğiyle katıldığı) ve **lüks turizm** (yüksek gelirlilerin).\n\nKongre, kültür ve mağara turizmi ise **amaca/ilgi alanına** göre yapılan sınıflandırmadır.")
HUKUK_OZ = ("Turizm hukukunun genel özellikleri: turistleri ve sektör kuruluşlarını ilgilendirir, ekonomik kurallarını piyasa belirler, **uluslararası nitelik** taşır, **dinamiktir ve kolay değiştirilebilir**, ve hem kamu hem özel hukuk kurallarını içeren **karma** bir hukuk dalıdır.\n\n")
HUKUK_GENEL = ("Hukukun özellikleri: **herkes için bağlayıcıdır**, kişiler arası, kişi-toplum ve devletler arası ilişkileri düzenler, toplumdaki **egemen güç** tarafından belirlenir ve **kamu gücüyle desteklenmiş maddi bir yaptırıma** sahiptir.\n\n")
DUNYA_TURK = ("Ziyaret edilen yere göre turizm türleri:\n• **İç turizm:** vatandaşların kendi ülkelerinde yaptığı turizm\n• **Dış aktif turizm:** yabancıların **ülkemize gelmesi** (döviz girişi sağlar)\n• **Dış pasif turizm:** vatandaşların **yurt dışına gitmesi** (döviz çıkışı)\n\n")
TURING_AMAC = ("**TÜROB'un** amaçları: üyelerini temsil etmek, turizmle ilgili kurumlarla eşgüdüm sağlamak, bilimsel ve pratik çalışmalar yapmak, turistik tesislerin gelişimini sağlamak.\n\n"
               "**Yol haritaları yapmak ve yollara uluslararası yol işaretleri koymak** ise **Türkiye Turing ve Otomobil Kurumu'nun (TURİNG)** faaliyetidir.")
SAGLIK = ("Verilen özellikler **sağlık turizmini** tanımlar: özellikle üçüncü yaş grubu tarafından tercih edilir, aracı kuruluşu A grubu seyahat acenteleri olabilir, tesislerin **sağlık turizmi yetki belgesi** alması zorunludur ve **kaplıca (termal) turizmi** alt dallarındandır.")
BM_TUKETICI = ("BM Tüketici Hakları Evrensel Beyannamesi'ne göre turistin karşılanması gereken ihtiyaçlar: temel ihtiyaçların (barınma, temiz su, ulaşım) karşılanması, **sağlık ve güvenliğin korunması**, **ekonomik çıkarların korunması** ve **zararların tazmini**.\n\n"
               "\"Yabancı turistin o ülke vatandaşının sahip olduğu **tüm haklardan** yararlandırılması\" bu ihtiyaçlar arasında sayılmaz.")

E = {
 '91a2a5': KAMU + "**Medeni hukuk** özel hukukun dalıdır, kamu hukukunun alt dalı gösterilemez.",
 'cd60a6': KAMU + "**Medeni hukuk** özel hukukun dalıdır.",
 'a1377d': KAMU + "**Ticaret hukuku** özel hukukun dalıdır.",
 '813e12': "**Karma hukuk dalları** hem kamu hem özel hukuk kurallarını içerir: **iş hukuku**, **tüketici hukuku**, **turizm hukuku**, sağlık hukuku, sosyal güvenlik hukuku.\n\n**Medeni hukuk** ise tamamen **özel hukuk** dalıdır.",
 'eae5db': AMAC, 'e9c934': AMAC,
 '5adccd': BORCLAR, 'ed4d46': BORCLAR,
 '817980': "**Paket tur sözleşmeleri**, taraflar arasında borç ilişkisi doğuran sözleşmelerdir ve özel hukukun **borçlar hukuku** dalının kapsamındadır.",
 '8c3549': "**Egemenlik (tabiiyet/ast-üst) teorisi**: hukuki ilişkinin tarafları **eşit statüde** ise kural **özel hukuk**, taraflardan biri (devlet) **üstün konumda** ise **kamu hukuku** kuralıdır.\n\nMenfaat teorisinde ölçüt korunan menfaatin kamuya mı kişiye mi ait olduğudur.",
 'fb8f15': "Sözleşme serbestliği, kuralların **emredici mi yoksa tamamlayıcı/yorumlayıcı mı** olduğuyla ilgilidir. Bu ayrım **kuralların mahiyeti teorisi** kapsamında ele alınır: özel hukukta taraflar emredici kurallara aykırı olmamak şartıyla serbestçe sözleşme yapabilir.",
 'ebc21a': YABANCI_TURIST, 'ec0331': YABANCI_TURIST,
 '433ac3': "Uluslararası Turizm Birliği'nde (**AIT**) Türkiye'yi asil üye olarak **Türkiye Turing ve Otomobil Kurumu (TURİNG)** temsil eder.",
 '3a8a89': UNWTO, '5090d5': UNWTO,
 'c523fd': BAKANLIK,
 '128d92': "**TÜRSAB (Türkiye Seyahat Acentaları Birliği)**: seyahat acentelerinin **mesleki dayanışmasını sağlamak**, meslek ahlakını korumak ve faaliyetlerinden doğan sorumluluklarını gidermek amacıyla kanunla kurulmuş meslek kuruluşudur. Tüm acentelerin üye olması zorunludur.",
 'c97d02': TTYD, '1669cc': TTYD, '7a6226': TTYD,
 '15359b': "**Türkiye Turizm Yatırımcıları Derneği (TTYD)**; turizm master planı, bölgesel teşvik, yatırım arazilerinin tahsisinde şeffaf sistem ve sürdürülebilir turizm projelerini **ilk kez gündeme getiren** ulusal turizm örgütüdür.",
 'd1a117': "**Üçüncü yaş turizmi**: genellikle **emekli** ve ileri yaştaki kişilerin katıldığı, sezon dışında da yapılabilen turizm türüdür. Emekli bir Alman'ın termal otelde tatil yapması buna örnektir (ayrıca Türkiye açısından dış aktif turizmdir).",
 '3611b2': "Yaşa göre turizm türleri: **gençlik turizmi** (yaklaşık 15-25 yaş), **yetişkin turizmi** (çalışan, orta yaş grubu) ve **üçüncü yaş turizmi** (emekliler, 60+ yaş).\n\n46 yaşındaki çalışan bir kişinin katıldığı turizm **yetişkin turizmidir**.",
 'db2590': KRUVAZIYER, 'cfa81e': KRUVAZIYER,
 '01f5b3': "**Klimatizm (iklim tedavisi)**: açık ve temiz havanın şifa verici etkisinden yararlanmak için **dağ istasyonlarında ve deniz kenarlarında** uygulanan tedavi yöntemidir.\n\n**Termalizm** ve **balneoterapi** ise termal su ve kaplıcalarla yapılan tedavilerdir.",
 '4cd9f0': INANC, '13aed8': INANC,
 '9ac85e': FIYAT,
 '2ae83a': "1982 Anayasası'nda turistin de yararlandığı temel haklardan biri **kişi hürriyeti ve güvenliğidir** (md. 19).\n\nSözleşmeden dönme, hizmetin yeniden görülmesi, paket tur ve uzun süreli tatil sözleşmeleri **Tüketicinin Korunması Hakkında Kanun** kapsamındaki haklardır, anayasal hak değildir.",
 'efc83f': "Ders kitabında, yabancı hastalara ve turistlere kamu ve özel sağlık kuruluşlarında sunulacak sağlık hizmetlerinin devlet tarafından düzenlenmesi, turistin **sosyal güvenlik hakkı** kapsamında ele alınır.",
 '530eb6': "Türkiye'de suç işleyen bir turiste **Türk Ceza Kanunu** uygulanır (ülkesellik ilkesi): Türkiye'de işlenen suçlara, failin vatandaşlığına bakılmaksızın Türk kanunları uygulanır.",
 '4cc636': "Tüketicinin Korunması Hakkında Kanun'a göre **ayıplı hizmet**: sözleşmede kararlaştırılana ya da reklam, ilan, web sitesi gibi tanıtımlarda bildirilen nitelik veya niceliğe **aykırı** olan hizmettir.\n\nKonaklama bir **hizmet** olduğu için \"ayıplı mal\" değil \"ayıplı hizmet\" söz konusudur.",
 '68f1c3': "TKHK'ya göre ayıplı hizmette tüketicinin **seçimlik hakları**: **sözleşmeden dönme**, hizmetin yeniden görülmesi, ayıp oranında bedel indirimi ve ücretsiz onarım. Ayrıca tazminat da isteyebilir.",
 '1f60d0': "**Değişim sözleşmesi**: devre tatil sahibine, kendi hakkından başkalarının geçici olarak yararlanmasına izin vermesi karşılığında **başka yerlerde konaklama** veya diğer hizmetlere erişim imkânı veren bir **sisteme katılma** hakkı tanır (ör. devre mülk takas sistemleri).",
 'a360b8': "**Devre tatil sözleşmesi**: **bir yıldan uzun** süre için kurulan ve tüketiciye bu süre boyunca **birden fazla dönem** için gecelik konaklama imkânı veren sözleşmedir.",
 '8eda83': "Turizmin stratejik önemini artıran unsurlar: **döviz girdisi** sağlayarak kalkınmaya katkı, **istihdam** yaratması ve **uluslararası iletişimi** güçlendirerek barışa katkı.\n\nTurizmde **sabit sermaye yatırımları yüksektir** (otel, altyapı); bu yüzden IV yanlıştır, cevap **I, II ve III**'tür.",
 '05c743': "Av turizmi kapsamında gelen yabancı turistlerin seyahat acentesi aracılığıyla yasal olarak avlanabilmesi için **Doğa Koruma ve Milli Parklar Genel Müdürlüğü**'nden **geçici (yabancı) avcılık belgesi** alması zorunludur.",
 '701c8b': HUKUK_GENEL + "Bu yüzden \"kamu gücüyle desteklenmiş maddi yaptırımının **bulunmaması**\" hukukun özelliği değildir; ahlak ve görgü kurallarını hukuktan ayıran tam da bu yaptırım farkıdır.",
 'dbd289': HUKUK_GENEL + "Hukuk egemen güç tarafından konulduğu için **siyasal mekanizmadan bağımsız değildir**.",
 '3f505c': DUNYA_TURK + "ABD'den Antalya'ya gelen turist Türkiye açısından **dış aktif turizmdir**.",
 'd9ce00': DUNYA_TURK + "Türk vatandaşlarının Paris'e gitmesi Türkiye açısından **dış pasif turizmdir**.",
 '60b989': DUNYA_TURK + "Bir **Fransız turistin Kapadokya'ya gelmesi** Türkiye için **dış aktif turizmdir**. Alman'ın kendi ülkesinde ve Türk ailenin Antalya'da tatili iç turizm; Türk vatandaşlarının yurt dışına gitmesi dış pasif turizmdir.",
 '58e954': "Turizm istatistiklerinde **transit yolcular** turist sayılmaz: ülkede konaklamadan yalnızca geçiş yaparlar.\n\nYurt dışında yaşayıp ülkesine tatile gelen vatandaşlar ve konaklama tesislerinden yararlanan gemi/uçak personeli ise istatistiklere dahil edilebilir.",
 '93521c': "**Bireysel turizm**: turistlerin seyahatlerini bir acente/paket tur olmadan, **konaklama ve ulaşımı kendileri ayarlayarak** yaptığı turizm türüdür.\n\nKitle turizminde ise çoğunlukla paket turlar kullanılır.",
 '29badc': BM_TUKETICI,
 'b6c976': "Avrupa Birliği turist haklarını **tüketici politikasıyla bütünleştirmiş**; bilgilendirme (otel standart enformasyonu), güvenlik (otel yangın güvenliği), paket turlar ve erişilebilirlik gibi alanlarda **kapsamlı hukuki düzenlemeler** yapmıştır.",
 'ada40a': "AB'nin üye ülkelere otellerde **sembollere dayalı** bilgilendirme sistemi önermesi, **otellerde standart enformasyon oluşturulması** uygulamasıdır. Amaç turistlerin hizmet düzeyini önceden tahmin edebilmesi ve denetimin kolaylaşmasıdır.",
 '5d601a': "TURİNG'in kültür ve sanat alanındaki çalışmalarına örnek **\"Büyük Usta Mimar Sinan Projesi\"** ile yeni bir turizm rotası oluşturulmasıdır.\n\nOtomobil yarışları, trafik işaretleri ve kurtarma-çekici hizmetleri kurumun **otomobil ve yol** alanındaki faaliyetleridir.",
 'ebe0f8': "Turist Rehberliği Meslek Kanunu'na göre **aynı yıl içinde iki kez kınama cezası** alan rehbere meslekten **geçici men** cezası verilebilir.\n\nDiğer seçenekler tek başına daha hafif disiplin cezalarına (uyarı, kınama) konu olan davranışlardır.",
 'b21dc7': "Seyahat Acentaları Yönetmeliği'ndeki **zorunlu sigortanın** amacı, paket tur kapsamındaki hizmetlerin **acentenin iflası da dahil** olmak üzere taahhüt edildiği gibi verilmemesi durumunda **tüketiciyi korumaktır**.",
 'f391ca': "Seyahat acentesi broşürlerinde yer alması zorunlu bilgiler: yolculuğun başlangıç-bitiş tarihi, yolculuk yeri, izlenecek güzergâh, konaklama ve **yemek planı**, ulaşım araçları, fiyat.\n\n**Yolculukta kullanılacak giysiler** zorunlu bilgiler arasında değildir.",
 '50035f': "1982'de yürürlüğe giren **2634 sayılı Turizm Teşvik Kanunu** ile yatırımlara teşvikler, arazi tahsisi ve kredi kolaylıkları sağlandı; Türkiye'de turizmde **arz ve talep yönünden hızlı bir gelişme** süreci başladı.",
 '736b75': "Paket turda seyahat **sonrası** karşılaşılan sorunlar: **işletme kusurlarının giderilmemesi**, şikâyetlerin sonuçsuz kalması, tazminat alınamaması.\n\nİptal cezaları, çifte rezervasyon, tur operatörünün iflası ve tatil süresindeki yanlışlık ise seyahat **öncesi veya sırasında** ortaya çıkan sorunlardır.",
 '26748b': "Paket turda seyahat **sonrası** karşılaşılan sorunlardan biri **şikâyet makamının olmamasıdır**: tüketici yaşadığı sorun için başvuracağı bir merci bulamaz.\n\nAşırı cezalar, fiyat, otelin konumu ve hizmet değişikliği ise seyahat öncesi veya sırasındaki sorunlardır.",
 '681215': "Turizm kavramını **ilk tanımlayan** kişi **Guyer-Feuler**'dir (1905). Turizmi, değişen hava ve çevre ihtiyacı, doğa güzelliklerinden zevk alma isteği gibi nedenlere dayanan çağımıza özgü bir olay olarak tanımlamıştır.",
 '467502': TURIST_TANIM, '1fead9': TURIST_TANIM,
 'fc5071': "**Hak**: hukuk düzeninin kişilere tanıdığı ve **hukuk kuralları tarafından korunan yetkilerdir**.",
 '6717e4': HUKUK_OZ + "Bu yüzden \"turizm hukuku **özel hukuk dalıdır**\" ifadesi yanlıştır; turizm hukuku **karma** bir hukuk dalıdır.",
 'df5bd1': HUKUK_OZ + "IV (sadece özel hukuk) ve V (kolay değiştirilemez) yanlıştır; doğru olanlar **I, II ve III**'tür.",
 '51f04e': HUKUK_OZ + "IV (sadece özel hukuk) ve V (evrensel kural içeremez) yanlıştır; doğru olanlar **I, II ve III**'tür.",
 'e03be1': TATIL_MELEGI, 'c9c18b': TATIL_MELEGI,
 '4630e1': "**IATA (Uluslararası Hava Taşımacılığı Birliği)**: güvenli, düzenli ve ekonomik hava taşımacılığını geliştirmek ve havayolu işletmeleri arasında **işbirliğini** artırmak amacıyla kurulmuştur.",
 '2e08af': SAGLIK,
 '70ab6f': "2634 sayılı Turizm Teşvik Kanunu'nun 10. maddesine göre belgeli işletmelerin fiyat tarifelerinin hazırlanması ve onaylanmasına dair genel ilkeler **Kültür ve Turizm Bakanlığı** tarafından belirlenir.",
 '8a5661': TURING_AMAC,
 '2393f8': "Türkiye'nin ilk turizm broşürlerini, afişlerini ve kara yolu haritalarını bastıran, ilk tercüman-rehberlik sınavlarını yapan kurum **Türkiye Turing ve Otomobil Kurumu (TURİNG)**'dur (1923).",
 'af57b8': "Anayasa'nın 104. maddesine göre **temel haklar, kişi hakları ve ödevleri** ile **siyasi haklar** Cumhurbaşkanlığı kararnamesiyle düzenlenemez.\n\n**Yerleşme ve seyahat hürriyeti** bir **kişi hakkıdır** (md. 23), bu yüzden kararname çıkarılamaz. Eğitim, sendika, çalışma ve sosyal güvenlik hakları ise sosyal ve ekonomik haklardır.",
 'a5ed18': "Anayasa'nın 90. maddesine göre usulüne uygun onaylanıp yürürlüğe konulmuş uluslararası anlaşmalar **kanun hükmündedir**, Anayasa hükmüne eş değer **değildir**.\n\nAnlaşmalar TBMM'nin uygun bulma kanunuyla Cumhurbaşkanınca onaylanır ve Resmî Gazete'de yayımlanarak yürürlüğe girer.",
 '248b07': "Verilen özellikler **kitle turizmini** tanımlar: 20. yüzyılın ilk yarısında başladı, 1960'lardan sonra işçi ve orta gelirlilerle yaygınlaştı, Almanya ve İskandinav ülkelerinde gelişti, **paket turlar** tercih edilir. Doğal kaynaklara verdiği zarar nedeniyle **alternatif turizm** türleri ortaya çıktı.",
 '885dd5': "Ders kitabına göre Deniz Turizmi Yönetmeliği; deniz turizmi tesislerine belge verilmesini, işletmelerin yönetim-personel-fiziki şartlarını ve deniz araçlarının seyir, kalış süresi ve kabotaj esaslarını düzenler.\n\nÖzel yatların **kendi karasularında** uyacakları kuralları belirlemek bu yönetmeliğin kapsamında değildir.",
 '911e1c': "Türk Borçlar Kanunu'na (md. 147) göre otel, motel, pansiyon, tatil köyü gibi yerlerdeki **konaklama bedelleri** ile lokanta ve benzeri yerlerdeki **yeme-içme bedelleri** **5 yıllık** zamanaşımına tabidir.",
 'ecc8f9': "Mevzuata göre seyahat acentesi; yalnızca tek bir otelde konaklama ve otele ulaşımı içerenler hariç, paket turlarda **her 45 kişiye kadar en az bir rehber** bulundurmak zorundadır.",
 '972038': "TKHK'ya göre ayıplı hizmetten sorumluluk, ayıp daha sonra ortaya çıksa bile **hizmetin yerine getirildiği (ifa edildiği) tarihten** itibaren **iki yıllık** zamanaşımına tabidir. Ayıp ağır kusur veya hile ile gizlenmişse zamanaşımı uygulanmaz.",
 '3e34b1': "Kıyı Kanunu'na göre kıyılarda, imar planı kararıyla ancak **kıyıyı kullanmayı gerektiren** yapılara izin verilebilir: iskele, liman, **yat limanı**, **gemi söküm yeri**, **enerji iletim hattı**, **pompaj istasyonu** gibi.\n\n**Sağlık tesisi** kıyıda olmayı gerektiren bir yapı olmadığından izin verilebilecek yapılar arasında değildir.",
}
