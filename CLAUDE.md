# AÖF Hazırlık — Çalışma Notları

Statik, derleme adımı olmayan bir PWA (vanilla JS, ES modülleri). Uygulama `public/` altında; GitHub Pages ile yayınlanır.
Kullanıcı (proje sahibi) Türkçe konuşur; arayüz metinleri ve içerik Türkçedir.

## Yapı

```
public/
  index.html, manifest.webmanifest, sw.js
  css/app.css            # tema (gündüz, sıcak tonlar), büyük dokunma alanları
  js/app.js              # hash router + tüm ekranlar
  js/store.js            # localStorage: profiller, denemeler, yarım testler, arşiv/silme, ayarlar
  js/data.js             # data/ JSON'larını yükler, durum (active/archived/deleted) hesaplar
  js/ui.js               # sheet, dialog, toast, metin biçimlendirme
  data/index.json        # ders + test kataloğu
  data/tests/<ders-id>/<test-id>.json
scripts/validate.mjs     # içerik doğrulama (CI'da da çalışır)
kaynak/                  # (git'e girmez) kullanıcının gönderdiği PDF'ler için çalışma klasörü
```

## Kullanıcı PDF gönderdiğinde içerik ekleme iş akışı

1. PDF'leri `kaynak/` altına koy (git'e girmez). Metni çıkar (`pdftotext -layout` ya da pdf skill'i).
   Taranmış PDF ise OCR gerekir; soruları elle kontrol et.
2. Her test 20 soru. Soruları, şıkları (A–E) ve **cevap anahtarını** PDF'ten birebir aktar.
   Cevap anahtarı PDF'te yoksa uydurma — kullanıcıya sor.
3. Her soru için `explanation` yaz:
   - 2–5 cümle, sade Türkçe. Önce doğru cevabın **neden** doğru olduğu, gerekirse çeldiricilerin neden yanlış olduğu.
   - Kullanıcı konu PDF'i (ünite kitabı) gönderdiyse **önce onu referans al**; ek olarak internetten (güvenilir kaynaklar) doğrula.
   - Kaynak belirtmek istersen `source` alanına kısa not yaz (örn. "Ünite 3 kitabı, s. 45").
   - Biçimlendirme: `**kalın**`, `__altı çizili__`, satır sonu için `\n`.
4. Soru metinlerinde "değildir / yanlıştır" gibi olumsuz ifadeleri `**değildir**` şeklinde kalın yap.
   Öncüllü sorularda (I., II., III.) her öncülü `\n` ile yeni satıra koy.
5. Görsel gerekiyorsa `public/data/img/...` altına koy, soruya `"image": "img/....png"` ekle.
6. `index.json`'a testi ekle, `questionCount`'u doğru yaz, `node scripts/validate.mjs` çalıştır.
7. "Örnek Ders (Deneme)" (`ornek-ders`) gerçek içerik geldiğinde kaldırılabilir (kullanıcıya sorarak).

### Kimlik (id) kuralları
- Sadece küçük harf, rakam, tire: `ataturk-ilkeleri-1`, `unite-3-test-1`.
- Yayına alındıktan sonra ders/test/soru id'lerini **değiştirme**: kullanıcıların geçmişi bu id'lere bağlı.
  Bir soruyu düzeltmek serbest; soruyu silip yenisini eklerken yeni id ver.

### Test dosyası şeması
```json
{
  "id": "unite-1",
  "courseId": "ders-id",
  "title": "Ünite 1 — Test 1",
  "questions": [
    {
      "id": 1,
      "text": "Soru metni",
      "options": { "A": "...", "B": "...", "C": "...", "D": "...", "E": "..." },
      "answer": "C",
      "explanation": "Kısa açıklama",
      "source": "opsiyonel",
      "image": "opsiyonel, data/ altına göreli yol"
    }
  ]
}
```

### index.json ders kaydı
```json
{ "id": "ders-id", "name": "Ders Adı", "short": "DA", "description": "opsiyonel",
  "status": "active", "tests": [ { "id": "unite-1", "title": "...", "file": "tests/ders-id/unite-1.json", "questionCount": 20, "status": "active" } ] }
```
`status`: `active` | `archived` (herkeste Arşiv'de görünür) | `deleted` (herkesten gizlenir).
Kullanıcı uygulama içinden kişisel olarak da arşivleyip silebilir; bu localStorage'da tutulur ve dosyadaki durumu ezer.

## Kontrol
- `node scripts/validate.mjs` hatasız geçmeli.
- Arayüz değişikliğinde telefonda (390×844 gibi) ekran görüntüsüyle kontrol et; yazılar küçülmemeli, yatay kaydırma olmamalı.
- `sw.js` önce ağı dener; yeni dosya eklenirse `SHELL` listesini ve gerekirse `CACHE` sürümünü güncelle.

## Eklenen içerik
- **Kurumsal Kaynak Planlama Sistemleri** (`kurumsal-kaynak-planlama`): 2022-23, 2023-24, 2024-25, 2025-26 güz ara sınavları (A kitapçığı).
  Kaynak üreteç: `scripts/content/kkp_build.py` (+ ortak açıklamalar `kkp_common.py`). PDF'teki cevap anahtarı
  betikte `KEYS` olarak tutulur ve üretimde çapraz kontrol edilir. Düzeltme yaparken betiği düzenleyip
  `python3 -I scripts/content/kkp_build.py` ile JSON'ları yeniden üret.
- PDF'lerde B kitapçığı varsa A ile aynı soruların karışık sırasıdır; yalnızca A eklenir (B anahtarı A'yı doğrulamak için kullanılabilir).
- Sınav PDF'leri görüntü tabanlıdır (metin katmanı yok): `pdftoppm -r 110 -png` ile sayfalara çevirip görsel olarak oku.

## Metin tabanlı sınav PDF'leri (Turizm dersleri) — otomatik hat
Bu PDF'lerde metin katmanı var ama üzerinde gri filigran bulunur. Adımlar:
1. `python3 -I scripts/content/parse_exam.py kaynak/<ders>/<x>.pdf > scripts/content/parsed/<ders-id>/<x>.json`
   (`pdf_extract.py`: yalnızca siyah karakterleri alır, sütunları ayırır, altı çizili kelimeleri `__…__` yapar;
   cevap anahtarı "1 2 … 10" satırları + harf satırlarından okunur; iptal edilen soru atlanır; yalnız A kitapçığı).
   Parser'ın kaçırdığı/yanlış okuduğu yerleri (görsel soru, boş anahtar hücresi) parsed JSON'da elle düzelt.
2. `python3 -I scripts/content/dump_unique.py scripts/content/parsed/<ders-id>` → tekrar eden soruları birleştirip
   `[qid] soru || şıklar => cevap` listeler. qid = md5(normalize(soru) | normalize(doğru şık))[:6].
3. `scripts/content/explanations/<mod>.py`: `TESTS` (kaynak → test id, başlık), `E` (qid → açıklama), opsiyonel `PATCHES`
   (`(kaynak, soru no) → {'options': {...}}` vb.).
4. `python3 -I scripts/content/build_course.py <ders-id>` → test JSON'larını ve index.json'daki ders kaydını yazar,
   eksik açıklamaları listeler. Metin temizlikleri (`fmt`) ve bitişik kelime ayırma bu betikte.
5. `node scripts/validate.mjs`.

Eklenenler: Turizm Ekonomisi (6 test), Konaklama İşletmeciliği (5), Turizm Mevzuatı (5), Turizmde Otomasyon Sistemleri (5),
İstatistik (2), Bilişim Sistemleri (3).

**Görüntü tabanlı (taranmış) PDF'ler** (İstatistik, Bilişim Sistemleri): sayfaları `pdftoppm -r 110 -png` ile görsel okuyup
`scripts/content/manual/<ders-id>/<kaynak>.txt` dosyasına yaz (biçim `manual_to_parsed.py` başında), sonra
`python3 -I scripts/content/manual_to_parsed.py <txt> > scripts/content/parsed/<ders-id>/<kaynak>.json` ve yukarıdaki 3–5. adımlar.
Tablolu sorularda tabloyu `X → n` satırları olarak yaz; İstatistik PDF'lerinin sonundaki formül/tablo sayfaları aktarılmaz.
Aynı PDF iki kez gönderildiyse (md5 aynı) bir kez eklenir.
Bilinen notlar: Konaklama 2021-22'de bir soru iptal (19 soru); Otomasyon 2023-24 s.20'nin resmî cevabı "Üstbilgi yönetimi".
