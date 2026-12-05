# AÖF Hazırlık

Açık öğretim sınavlarına hazırlık için mobil uyumlu test uygulaması (PWA).

**Uygulama:** https://bpullu.github.io/aof-hazirlik/
Kurulum gerektirmez; telefonda tarayıcıdan açılır, istenirse "Ana Ekrana Ekle" ile uygulama gibi kullanılır.

## Özellikler

- **Dersler → Testler** yapısı; birden fazla ders ve her derste birden fazla test
- Sorular tek tek ve büyük yazıyla gelir; kaydırarak veya butonlarla soru değiştirilir
- Test bitince **doğru / yanlış / boş** sayısı ve puan
- **Yanlışlarımı Gör**: yanlış cevaplanan sorular, verilen cevap ve doğru cevapla birlikte
- Her soru için isteğe bağlı **kısa açıklama** (💡 Açıklamayı Göster)
- Aynı test istendiği kadar tekrar çözülebilir; sadece yanlışları tekrar çözme seçeneği
- **Geçmiş** sayfası: tüm denemeler, ders filtresi, ortalama puan
- Ders ve testleri **arşive kaldırma / silme / geri alma**
- Yarım kalan testler otomatik kaydedilir, kaldığın yerden devam edilir
- Aynı cihazda birden fazla kişi için profil
- Yazı boyutu ayarı (Normal / Büyük / Çok büyük)
- Gündüz teması, sıcak renkler; çevrimdışı çalışma desteği

## Veriler nerede saklanır?

| Veri | Yer |
|---|---|
| Dersler, testler, sorular, cevap anahtarı, açıklamalar | `public/data/` (repoda, herkes için ortak) |
| Sonuçlar, geçmiş, yarım kalan testler, arşiv/silme tercihleri, profil | Kullanıcının kendi cihazı (tarayıcı `localStorage`) |

Bu yüzden uygulamayı paylaştığın herkes kendi sonuçlarını kendi telefonunda görür; kimse başkasının sonuçlarını görmez.
Uygulama içinden arşivleme/silme **kişiye özeldir**. Bir dersi/testi **herkes için** arşivlemek veya kaldırmak için
`public/data/index.json` içindeki `status` alanı `"archived"` / `"deleted"` yapılır (ya da kayıt tamamen silinir).

## Yerelde çalıştırma

```bash
npm start          # http://localhost:5173
npm run validate   # içerik kontrolü
```

## Yayınlama (GitHub Pages)

1. Repo → **Settings → Pages → Build and deployment → Source: GitHub Actions**
2. `main` dalına her push'ta `.github/workflows/deploy.yml` içeriği doğrular ve `public/` klasörünü yayınlar.
3. Adres: `https://<kullanıcı-adı>.github.io/<repo-adı>/`

## İçerik ekleme

Ayrıntılar için [CLAUDE.md](CLAUDE.md). Özetle:

1. `public/data/tests/<ders-id>/<test-id>.json` dosyasını oluştur
2. `public/data/index.json` içinde ilgili dersin `tests` listesine ekle
3. `npm run validate` ile kontrol et, commit + push
