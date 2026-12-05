// İçerik doğrulama: node scripts/validate.mjs
// Her testin JSON yapısını, cevap anahtarını ve benzersiz kimlikleri kontrol eder.
import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const DATA = join(import.meta.dirname, '..', 'public', 'data');
const errors = [];
const warnings = [];
const err = (m) => errors.push(m);
const warn = (m) => warnings.push(m);
const STATUSES = ['active', 'archived', 'deleted'];

const index = JSON.parse(readFileSync(join(DATA, 'index.json'), 'utf8'));
const courseIds = new Set();
let testCount = 0, questionCount = 0;

for (const c of index.courses) {
  const where = `Ders "${c.id}"`;
  if (!/^[a-z0-9-]+$/.test(c.id || '')) err(`${where}: id sadece küçük harf, rakam ve tire içermeli`);
  if (courseIds.has(c.id)) err(`${where}: id tekrar ediyor`);
  courseIds.add(c.id);
  if (!c.name) err(`${where}: name eksik`);
  if (c.status && !STATUSES.includes(c.status)) err(`${where}: geçersiz status "${c.status}"`);
  const testIds = new Set();
  for (const t of c.tests || []) {
    const tw = `${where} / test "${t.id}"`;
    if (!/^[a-z0-9-]+$/.test(t.id || '')) err(`${tw}: id sadece küçük harf, rakam ve tire içermeli`);
    if (testIds.has(t.id)) err(`${tw}: id tekrar ediyor`);
    testIds.add(t.id);
    if (t.status && !STATUSES.includes(t.status)) err(`${tw}: geçersiz status "${t.status}"`);
    const file = join(DATA, t.file || '');
    if (!t.file || !existsSync(file)) { err(`${tw}: dosya bulunamadı (${t.file})`); continue; }
    let data;
    try { data = JSON.parse(readFileSync(file, 'utf8')); } catch (e) { err(`${tw}: JSON hatalı — ${e.message}`); continue; }
    testCount++;
    const qs = data.questions || [];
    if (t.questionCount && t.questionCount !== qs.length) err(`${tw}: questionCount ${t.questionCount} ama dosyada ${qs.length} soru var`);
    if (qs.length !== 20 && c.id !== 'ornek-ders') warn(`${tw}: ${qs.length} soru var (beklenen 20)`);
    const qids = new Set();
    qs.forEach((q, i) => {
      const qw = `${tw} / soru ${q.id ?? i + 1}`;
      questionCount++;
      const id = String(q.id ?? i + 1);
      if (qids.has(id)) err(`${qw}: soru id tekrar ediyor`);
      qids.add(id);
      if (!q.text?.trim()) err(`${qw}: soru metni boş`);
      const keys = Object.keys(q.options || {});
      if (keys.length < 2) err(`${qw}: en az 2 şık olmalı`);
      if (keys.some((k) => !/^[A-F]$/.test(k))) err(`${qw}: şık harfleri A-F olmalı`);
      if (keys.some((k) => !String(q.options[k]).trim())) err(`${qw}: boş şık var`);
      if (!keys.includes(q.answer)) err(`${qw}: cevap "${q.answer}" şıklarda yok`);
      if (!q.explanation?.trim()) warn(`${qw}: açıklama yok`);
    });
  }
}

warnings.forEach((w) => console.warn('⚠️  ' + w));
errors.forEach((e) => console.error('❌ ' + e));
console.log(`\n${index.courses.length} ders, ${testCount} test, ${questionCount} soru kontrol edildi.`);
if (errors.length) { console.error(`${errors.length} hata bulundu.`); process.exit(1); }
console.log('✅ İçerik geçerli.');
