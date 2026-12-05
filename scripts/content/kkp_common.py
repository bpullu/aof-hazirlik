# KKP soruları için ortak açıklama metinleri (birden fazla sınavda tekrar eden sorular)
E = {}
E['tarihsel'] = ("KKP'nin tarihsel gelişimi şu sırayla ilerler: **Stok Takip Yönetimi ilave edilmiş uygulamalar → MİP (Malzeme İhtiyaç Planlama) → Kapalı Çevrim MİP → ÜKP (Üretim Kaynakları Planlaması, MRP II) → KKP (ERP)**.\n\n"
  "\"**Açık Çevrim MİP**\" diye bir aşama bu gelişim sürecinde yer almaz; MİP'e geri bildirim (kapasite, satın alma vb.) eklenmesiyle oluşan aşamanın adı **Kapalı Çevrim** MİP'tir.")
E['ucuncu_devrim'] = ("**Üçüncü sanayi devrimi** (dijital devrim) 1960'lı yıllardan itibaren elektronik, bilgi teknolojileri ve otomasyon sistemlerinin üretime girmesiyle ilişkilendirilir.\n\n"
  "Birinci devrim buhar gücü ve mekanikleşme, ikinci devrim elektrik ve seri üretim, dördüncü devrim (Endüstri 4.0) ise nesnelerin interneti, siber-fiziksel sistemler ve akıllı fabrikalarla ilgilidir.")
E['esneklik'] = ("Soruda anlatılan özellik **esnekliktir**: KKP sisteminin modüler yapısı sayesinde değişen koşullara göre modül eklenip çıkarılarak uyarlanabilmesi.\n\n"
  "Özelleştirme, sistemin işletmeye özgü ihtiyaçlara göre ayarlanmasıdır; entegrasyon ise farklı birimlerin tek sistemde birleştirilmesidir. İpucu: \"değişen şartlara göre ekleme/eksiltme\" = **esneklik**.")
E['kkp_tanim'] = ("İşletmedeki tüm iş süreçlerini (finans, üretim, satış, depo-stok, tedarik zinciri, insan kaynakları vb.) **tek bir çatı altında, ortak bir veri tabanıyla** toplayan ve yöneten bilgi sistemi **Kurumsal Kaynak Planlama (KKP / ERP)** sistemidir.\n\n"
  "MİP ve ÜKP yalnızca malzeme ve üretim kaynaklarına odaklanır; stok takip sistemi ise sadece stokla ilgilidir.")
E['r3'] = ("**R/3**, Alman yazılım firması **SAP** tarafından geliştirilmiş, istemci/sunucu (3 katmanlı) mimariye sahip KKP yazılımıdır ve **1992** yılında piyasaya sunulmuştur.\n\n"
  "SAP 1972'de kurulmuş, R/3'ün yerini günümüzde SAP S/4HANA almıştır.")
E['r3_yil'] = E['r3']
E['uc_katman'] = ("Üç katmanlı (sunum – uygulama – veri) mimarinin geleneksel istemci/sunucu yapısına göre avantajları: **ölçeklenebilirlik, esneklik, güvenilirlik, sürdürülebilirlik** (bakım kolaylığı) ve güvenliktir.\n\n"
  "**Karmaşıklık** bir avantaj değildir; aksine katman sayısı arttıkça sistem daha karmaşık hâle gelir.")
E['veritabani'] = ("Belirli bir konuda **dizgeli (sistematik) biçimde düzenlenmiş** ve bilgisayar ortamında saklanan veri topluluğuna **veri tabanı** denir.\n\n"
  "KKP sistemlerinde tüm modüller **ortak bir veri tabanını** kullanır; bu sayede veri tekrarları önlenir ve bilgi bütünlüğü sağlanır.")
E['sunucu'] = ("İstemci/sunucu modelinde, gelen bir iş isteğini (talebi) **yerine getirmekle yükümlü** olan ya da bu rolü üstlenen birime **sunucu (server)** denir.\n\n"
  "**İstemci (client)** ise isteği gönderen taraftır. TCP/IP bir iletişim protokolüdür, MİP ve KKP ise yazılım/sistem türleridir.")
E['saas'] = ("Bulut bilişim hizmet modelleri alttan üste: **IaaS** (Hizmet olarak altyapı) → **PaaS** (Hizmet olarak platform) → **SaaS** (Hizmet olarak yazılım).\n\n"
  "En üst düzeyde, son kullanıcıya internet üzerinden **doğrudan** hizmet veren katman **SaaS – Hizmet olarak yazılımdır** (ör. e-posta, web tabanlı KKP).")
E['kkp_turleri'] = ("Piyasadaki KKP türleri: **Bulut KKP**, **Servis için yazılım (SaaS) KKP** ve **Şirket içi (on-premise) KKP**.\n\n"
  "\"Şirket dışı KKP\" diye bir tür yoktur. Şirket içi KKP, yazılımın işletmenin kendi sunucularına kurulduğu geleneksel modeldir.")
E['sirket_ici'] = E['kkp_turleri']
E['ik'] = ("**İnsan kaynakları** bileşeni; personel planlama, işe alım, **bordro**, harcırah, zaman (puantaj) yönetimi, performans ve **eğitim** gibi çalışanlarla ilgili süreçleri kapsar.\n\n"
  "Mali işler muhasebe ve finansı; satış-pazarlama müşteri ve siparişleri; operasyon yönetimi-lojistik ise üretim, stok ve tedarik süreçlerini kapsar.")
E['bilesenler'] = ("KKP sisteminin temel bileşenleri: **Satış-pazarlama, Operasyon yönetimi-lojistik, İnsan kaynakları ve Mali işler**.\n\n"
  "**Kültür** bir KKP bileşeni değildir; örgüt kültürü KKP projesinin başarısını etkileyen bir faktördür ama sistemin modülü/bileşeni sayılmaz.")
E['mantiksal'] = ("KKP sisteminin **mantıksal mimarisi** üç ögeden oluşur: **etkileşim** (kullanıcıyla iletişim/sunum ögesi), **veri tabanı** ögesi ve **iş mantığı** ögesi.\n\n"
  "\"İletişim\", mantıksal mimarinin ögeleri arasında sayılmaz.")
E['dogru_yazilim'] = ("Doğru yazılımın seçiminde işletmenin yerine getirmesi gereken aşamalar: **satıcıların araştırılması**, **bilgi/öneri istek formunun geliştirilmesi**, **satıcı listesinin oluşturulması** ve **satıcı sunumlarının değerlendirilmesi**.\n\n"
  "Danışman seçimi ayrı bir süreç aşamasıdır; stok devir hızı ya da Gantt şeması gibi işler bu aşamalar arasında yer almaz.")
E['son_asama'] = ("KKP yazılım seçimi süreci adım adım ilerler: **proje ekibinin oluşturulması → gereksinim analizi → satın alma seçeneğine karşılık yazılım geliştirme analizi → yazılımın seçimi → danışman seçilmesi → yazılım ve danışmanlık sözleşmesinin yapılması**.\n\n"
  "Sürecin **son aşaması** yazılım ve danışmanlık **sözleşmesinin yapılmasıdır**.")
E['ucuncu_asama'] = ("KKP yazılım seçimi süreci: **1) Proje ekibinin oluşturulması → 2) Gereksinim analizi → 3) Satın alma seçeneğine karşılık yazılım geliştirme analizi → yazılımın seçimi → danışman seçilmesi → sözleşme**.\n\n"
  "Üçüncü aşamada işletme, hazır bir paket **satın almak** ile yazılımı **kendisi geliştirmek** arasında maliyet-fayda karşılaştırması yapar.")
E['ilk_endise'] = ("İşletmelerin KKP satın alırken ya da uygularken genellikle **ilk endişe duydukları** seçim kriteri **maliyettir**.\n\n"
  "Maliyet yalnızca lisans bedeli değildir; donanım, danışmanlık, eğitim, bakım, destek ve güncelleme giderlerini de içerir.")
E['kriter_sayisi'] = ("Ders kitabına göre KKP sisteminin seçim kriterleri **8 faktörden** oluşur.\n\n"
  "Bu faktörler arasında örneğin **fonksiyonellik**, **tedarikçi güvenilirliği**, **maliyet**, örgüt yapısına uyum, özelleştirme kolaylığı ve vizyon gibi kriterler bulunur.")
E['top10'] = ("2022 verilerine göre KKP tedarikçi sıralamasında ilk ona giren yazılımlar arasında **Oracle NetSuite, SAP S/4HANA, Microsoft Dynamics 365, Sage X3 ve Odoo** gibi ürünler yer alır.\n\n"
  "Sorudaki doğru cevap, bu listede bulunmayan yazılımdır.")
E['mikro_9000'] = ("Mikro ERP'nin **9000 serisini** diğer serilerden ayıran temel özellik **sınırsız kullanıcı** (lisans karşılığı) desteğidir.\n\n"
  "Stok, satış, satın alma, hizmet ve masraf yönetimi gibi modüller diğer serilerde de bulunduğu için ayırt edici değildir.")
E['vera'] = ("V-Era ERP'nin **temel** modülleri arasında **stok yönetimi** yer alır.\n\n"
  "Danışmanlık, reklamcılık, ağır sanayi ve lojistik gibi seçenekler temel ERP modülü değil, sektör ya da hizmet alanı adlarıdır.")
E['logo_mikro'] = ("Ders kitabına göre Logo'nun **mikro işletmeler** için sunduğu KKP çözümü **Logo Start 3**'tür.\n\n"
  "Logo Tiger 3, Tiger Wings, Netsis Wings ve J-Platform daha büyük ölçekli işletmelere yönelik çözümlerdir.")
E['abas'] = ("1980'de Almanya'nın Karlsruhe şehrinde kurulan ERP yazılım firması **abas**'tır (sınav kitapçığında \"abA.Ş. ERP\" olarak yazılmış; doğrusu \"abas ERP\").\n\n"
  "SAP 1972'de kurulmuştur (R/3 ürünü 1992). Workcube yerli bir firmadır; IFS İsveç, Microsoft Dynamics ise ABD kökenlidir.")
E['en_kullanisli'] = ("En kullanışlı KKP yazılımında olması gerekenler: **güçlü teknik altyapı, iyi fiyat-performans dengesi, yerel destek** ve **geniş bir iş ortağı ağı**.\n\n"
  "**Katı bir yazılım dili** istenmez; tersine sistem esnek, kolay uyarlanabilir ve geliştirilebilir olmalıdır.")
E['workcube'] = ("Workcube'ün satış dağıtım çözümü **Catalyst ERP-SD**; ürün ve stok, müşteri ve tedarikçi, satış, promosyon, fatura, fiyat yönetimi, sevkiyat ve lojistik gibi satış-dağıtım süreçlerine yönelik modüller içerir.\n\n"
  "Doğru cevaptaki modül ders kitabında ERP-SD'nin modülleri arasında sayılmaz.")
