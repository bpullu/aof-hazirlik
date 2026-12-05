import { profiles, attempts, progress, visibility, settings, uid } from './store.js';
import { loadIndex, loadTest, findCourse, findTest, courseStatus, testStatus, activeTests } from './data.js';
import { esc, rich, sheet, customSheet, confirmDialog, promptDialog, toast, fmtDate, fmtDuration } from './ui.js';

const app = document.getElementById('app');
const tabbar = document.getElementById('tabbar');
const LETTERS = ['A', 'B', 'C', 'D', 'E', 'F'];

/* ============================================================
   Yönlendirme (hash tabanlı — GitHub Pages ile sorunsuz çalışır)
   ============================================================ */
const routes = [
  [/^\/$/, viewHome],
  [/^\/ders\/([^/]+)$/, viewCourse],
  [/^\/test\/([^/]+)\/([^/]+)$/, viewTestIntro],
  [/^\/coz\/([^/]+)\/([^/]+)$/, viewQuiz],
  [/^\/sonuc\/([^/]+)$/, viewResult],
  [/^\/inceleme\/([^/]+)(?:\/(yanlis|bos|tumu))?$/, viewReview],
  [/^\/gecmis$/, viewHistory],
  [/^\/arsiv$/, viewArchive],
  [/^\/ayarlar$/, viewSettings],
];

const go = (path, replace = false) => {
  if (replace) location.replace('#' + path);
  else location.hash = path;
};

let renderToken = 0;
async function router() {
  applyFontScale();
  document.getElementById('overlay').innerHTML = '';
  const path = decodeURIComponent(location.hash.slice(1)) || '/';
  if (!profiles.current()) return viewWelcome();
  const token = ++renderToken;
  for (const [re, view] of routes) {
    const m = path.match(re);
    if (m) {
      app.innerHTML = '<div class="page"><div class="loading"><div class="spinner"></div></div></div>';
      try {
        await view(...m.slice(1), token);
      } catch (e) {
        console.error(e);
        if (token === renderToken) showError(e);
      }
      if (token === renderToken) window.scrollTo(0, 0);
      return;
    }
  }
  go('/', true);
}
const stale = (token) => token !== renderToken;

function showError(e) {
  setTabs(null);
  app.innerHTML = `
    <div class="page">
      <div class="empty"><div class="big">😕</div>
        <p><strong>Bir sorun oluştu.</strong><br>${esc(e.message || e)}</p>
        <p class="small">İnternet bağlantını kontrol edip tekrar dene.</p>
      </div>
      <button class="btn primary" onclick="location.reload()">Yeniden Dene</button>
      <a class="btn" href="#/">Ana Sayfa</a>
    </div>`;
}

function setTabs(active) {
  if (!active) {
    tabbar.hidden = true;
    return;
  }
  const tabs = [
    ['/', '📚', 'Dersler', 'home'],
    ['/gecmis', '🕘', 'Geçmiş', 'history'],
    ['/arsiv', '🗂️', 'Arşiv', 'archive'],
    ['/ayarlar', '⚙️', 'Ayarlar', 'settings'],
  ];
  tabbar.hidden = false;
  tabbar.innerHTML = `<div class="inner">${tabs
    .map(([href, icon, label, key]) => `<a href="#${href}" class="${key === active ? 'active' : ''}"><span class="ti">${icon}</span>${label}</a>`)
    .join('')}</div>`;
}

function applyFontScale() {
  document.documentElement.style.setProperty('--scale', settings.get().fontScale);
}

function topbar(title, backHref, extra = '') {
  return `<div class="topbar">
    ${backHref ? `<a class="icon-btn" href="#${backHref}" aria-label="Geri">‹</a>` : ''}
    <h1>${esc(title)}</h1>${extra}
  </div>`;
}

/* ============================================================
   Hesaplamalar
   ============================================================ */
function score(a) {
  return a.total ? Math.round((a.correct / a.total) * 100) : 0;
}

function testStats(courseId, testId) {
  const list = attempts.forTest(courseId, testId).filter((a) => a.mode === 'full');
  if (!list.length) return null;
  return {
    count: list.length,
    best: Math.max(...list.map(score)),
    last: score(list[0]),
    lastAttempt: list[0],
  };
}

function scoreMessage(p) {
  if (p >= 90) return 'Harika! Konuya çok hâkimsin 🌟';
  if (p >= 70) return 'Çok iyi gidiyorsun 👏';
  if (p >= 50) return 'Fena değil, biraz daha tekrar 💪';
  return 'Yanlışlarını inceleyip tekrar dene 📖';
}

/* ============================================================
   Hoş geldin / profil oluşturma
   ============================================================ */
function viewWelcome() {
  setTabs(null);
  app.innerHTML = `
    <div class="page no-tabs">
      <div class="hero" style="margin-top:20px">
        <p class="hello">AÖF Hazırlık'a hoş geldin! 👋</p>
        <p>Testleri çöz, sonuçlarını gör, yanlışlarından öğren.</p>
      </div>
      <form class="card" id="f">
        <label class="field"><span>Adın nedir?</span>
          <input class="input" name="name" placeholder="Örn. Ayşe" maxlength="40" autocomplete="given-name" required>
        </label>
        <p class="small muted" style="margin-top:-4px">Sonuçların sadece bu cihazda, senin adına saklanır.</p>
        <button class="btn primary" type="submit">Başla</button>
      </form>
    </div>`;
  app.querySelector('#f').addEventListener('submit', (e) => {
    e.preventDefault();
    const name = e.target.name.value.trim();
    if (!name) return;
    profiles.add(name);
    router();
  });
}

/* ============================================================
   Ana sayfa — dersler
   ============================================================ */
async function viewHome(token) {
  const index = await loadIndex();
  if (stale(token)) return;
  setTabs('home');
  const me = profiles.current();
  const courses = index.courses.filter((c) => courseStatus(c) === 'active');
  const archivedCount = index.courses.filter((c) => courseStatus(c) === 'archived').length;

  // Yarım kalan testler
  const inProg = Object.entries(progress.all())
    .map(([key, p]) => {
      const [cid, tid] = key.split('/');
      const c = findCourse(index, cid);
      const t = findTest(c, tid);
      return c && t ? { c, t, p } : null;
    })
    .filter(Boolean);

  app.innerHTML = `
    <div class="page">
      <div class="hero">
        <p class="hello">Merhaba, ${esc(me.name)} 👋</p>
        <p>Bugün hangi dersi çalışalım?</p>
      </div>

      ${
        inProg.length
          ? `<h2 class="section">Yarım kalan testler</h2>
        ${inProg
          .map(({ c, t, p }) => {
            const answered = Object.keys(p.answers).length;
            return `<a class="card card-link" href="#/coz/${c.id}/${t.id}">
              <div class="badge-icon">▶</div>
              <div class="grow">
                <p class="card-title">${esc(t.title)}</p>
                <p class="card-sub">${esc(c.name)} · ${answered}/${p.questionIds.length} cevaplandı</p>
              </div><span class="chev">›</span></a>`;
          })
          .join('')}`
          : ''
      }

      <h2 class="section">Derslerim</h2>
      ${
        courses.length
          ? courses.map(courseCard).join('')
          : `<div class="empty"><div class="big">📭</div><p>Henüz görüntülenecek ders yok.</p></div>`
      }
      ${archivedCount ? `<a class="btn soft mt" href="#/arsiv">🗂️ Arşivdeki dersler (${archivedCount})</a>` : ''}
    </div>`;

  app.querySelectorAll('[data-course-menu]').forEach((b) =>
    b.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      courseMenu(findCourse(index, b.dataset.courseMenu));
    })
  );
}

function courseCard(c) {
  const tests = activeTests(c);
  const solved = tests.filter((t) => testStats(c.id, t.id)).length;
  const pct = tests.length ? Math.round((solved / tests.length) * 100) : 0;
  const initials = (c.short || c.name).slice(0, 2).toLocaleUpperCase('tr-TR');
  return `<a class="card card-link" href="#/ders/${c.id}">
    <div class="badge-icon">${esc(initials)}</div>
    <div class="grow">
      <p class="card-title">${esc(c.name)}</p>
      <p class="card-sub">${tests.length} test · ${solved} tanesi çözüldü</p>
      <div class="progress-mini"><span style="width:${pct}%"></span></div>
    </div>
    <button class="more-btn" data-course-menu="${c.id}" aria-label="Seçenekler">⋮</button>
  </a>`;
}

async function courseMenu(c) {
  const st = courseStatus(c);
  const actions = [];
  if (st !== 'active') actions.push({ label: 'Derslerime geri al', icon: '↩️', value: 'restore' });
  if (st !== 'archived') actions.push({ label: 'Arşive kaldır', icon: '🗂️', value: 'archive' });
  if (st !== 'deleted') actions.push({ label: 'Sil', icon: '🗑️', value: 'delete', danger: true });
  const v = await sheet(c.name, actions);
  if (v === 'restore') {
    visibility.setCourse(c.id, 'active');
    toast('Ders geri alındı');
  } else if (v === 'archive') {
    visibility.setCourse(c.id, 'archived');
    toast('Ders arşive kaldırıldı');
  } else if (v === 'delete') {
    const ok = await confirmDialog({
      title: 'Ders silinsin mi?',
      message: `"${c.name}" listenden kaldırılacak. İstersen Arşiv sayfasındaki "Silinenler" bölümünden geri alabilirsin.`,
      ok: 'Sil',
      danger: true,
    });
    if (!ok) return;
    visibility.setCourse(c.id, 'deleted');
    toast('Ders silindi');
  } else return;
  router();
}

async function testMenu(c, t) {
  const st = testStatus(c, t);
  const actions = [];
  if (st !== 'active') actions.push({ label: 'Testlere geri al', icon: '↩️', value: 'restore' });
  if (st !== 'archived') actions.push({ label: 'Arşive kaldır', icon: '🗂️', value: 'archive' });
  if (st !== 'deleted') actions.push({ label: 'Sil', icon: '🗑️', value: 'delete', danger: true });
  const v = await sheet(t.title, actions);
  if (v === 'restore') {
    visibility.setTest(c.id, t.id, 'active');
    toast('Test geri alındı');
  } else if (v === 'archive') {
    visibility.setTest(c.id, t.id, 'archived');
    toast('Test arşive kaldırıldı');
  } else if (v === 'delete') {
    const ok = await confirmDialog({
      title: 'Test silinsin mi?',
      message: `"${t.title}" listenden kaldırılacak. Arşiv sayfasındaki "Silinenler" bölümünden geri alabilirsin.`,
      ok: 'Sil',
      danger: true,
    });
    if (!ok) return;
    visibility.setTest(c.id, t.id, 'deleted');
    toast('Test silindi');
  } else return;
  router();
}

/* ============================================================
   Ders sayfası — testler
   ============================================================ */
async function viewCourse(courseId, token) {
  const index = await loadIndex();
  if (stale(token)) return;
  const c = findCourse(index, courseId);
  if (!c) return go('/', true);
  setTabs('home');
  const tests = activeTests(c);
  const archived = c.tests.filter((t) => testStatus(c, t) === 'archived').length;

  app.innerHTML = `
    <div class="page">
      ${topbar(c.name, '/', `<button class="icon-btn" id="cm" aria-label="Seçenekler">⋮</button>`)}
      ${c.description ? `<p class="muted" style="margin:0 4px 14px">${esc(c.description)}</p>` : ''}
      ${
        tests.length
          ? tests
              .map((t) => {
                const s = testStats(c.id, t.id);
                const inProg = progress.get(c.id, t.id);
                const sub = s
                  ? `${s.count} kez çözüldü · Son: ${s.last} · En iyi: ${s.best}`
                  : `${t.questionCount || 20} soru · Henüz çözülmedi`;
                return `<a class="card card-link" href="#/test/${c.id}/${t.id}">
                  <div class="badge-icon">${s ? (s.best >= 70 ? '⭐' : '✓') : '📝'}</div>
                  <div class="grow">
                    <p class="card-title">${esc(t.title)}</p>
                    <p class="card-sub">${inProg ? '<strong style="color:var(--primary-ink)">Yarım kaldı · </strong>' : ''}${sub}</p>
                  </div>
                  <button class="more-btn" data-test-menu="${t.id}" aria-label="Seçenekler">⋮</button>
                </a>`;
              })
              .join('')
          : `<div class="empty"><div class="big">📭</div><p>Bu derste aktif test yok.</p></div>`
      }
      ${archived ? `<a class="btn soft mt" href="#/arsiv">🗂️ Arşivdeki testler (${archived})</a>` : ''}
    </div>`;

  app.querySelector('#cm').addEventListener('click', () => courseMenu(c));
  app.querySelectorAll('[data-test-menu]').forEach((b) =>
    b.addEventListener('click', (e) => {
      e.preventDefault();
      e.stopPropagation();
      testMenu(c, findTest(c, b.dataset.testMenu));
    })
  );
}

/* ============================================================
   Test giriş sayfası
   ============================================================ */
async function viewTestIntro(courseId, testId, token) {
  const index = await loadIndex();
  const c = findCourse(index, courseId);
  const t = findTest(c, testId);
  if (!t) return go('/', true);
  const data = await loadTest(c, t);
  if (stale(token)) return;
  setTabs('home');
  const inProg = progress.get(c.id, t.id);
  const past = attempts.forTest(c.id, t.id);
  const s = testStats(c.id, t.id);

  app.innerHTML = `
    <div class="page">
      ${topbar(t.title, `/ders/${c.id}`)}
      <div class="card">
        <p class="card-sub" style="margin-bottom:6px">${esc(c.name)}</p>
        <p class="card-title" style="font-size:1.3rem">${esc(t.title)}</p>
        <div class="row wrap mt">
          <span class="pill sc">📝 ${data.questions.length} soru</span>
          ${s ? `<span class="pill sc">🔁 ${s.count} kez çözüldü</span><span class="pill ok">🏆 En iyi ${s.best}</span>` : ''}
        </div>
        <p class="small muted mt" style="margin-bottom:0">Sorular tek tek gelir. Cevapların test sonunda değerlendirilir.</p>
      </div>

      ${
        inProg
          ? `<button class="btn primary" id="resume">▶ Kaldığın Yerden Devam Et (${Object.keys(inProg.answers).length}/${inProg.questionIds.length})</button>
             <button class="btn" id="start">↻ Baştan Başla</button>`
          : `<button class="btn primary" id="start">▶ Testi Başlat</button>`
      }

      ${
        past.length
          ? `<h2 class="section">Önceki denemeler</h2>
        ${past
          .slice(0, 10)
          .map((a) => attemptRow(a, false))
          .join('')}`
          : ''
      }
    </div>`;

  app.querySelector('#resume')?.addEventListener('click', () => go(`/coz/${c.id}/${t.id}`));
  app.querySelector('#start').addEventListener('click', async () => {
    if (inProg) {
      const ok = await confirmDialog({
        title: 'Baştan başlansın mı?',
        message: 'Yarım kalan cevapların silinecek.',
        ok: 'Baştan Başla',
      });
      if (!ok) return;
    }
    startQuiz(c, t, data.questions.map((q) => q.id), 'full');
  });
}

function startQuiz(c, t, questionIds, mode) {
  progress.set(c.id, t.id, {
    mode,
    questionIds,
    answers: {},
    current: 0,
    startedAt: Date.now(),
  });
  go(`/coz/${c.id}/${t.id}`);
}

/* ============================================================
   Soru çözme ekranı
   ============================================================ */
async function viewQuiz(courseId, testId, token) {
  const index = await loadIndex();
  const c = findCourse(index, courseId);
  const t = findTest(c, testId);
  if (!t) return go('/', true);
  const data = await loadTest(c, t);
  if (stale(token)) return;
  const p = progress.get(c.id, t.id);
  if (!p) return go(`/test/${c.id}/${t.id}`, true);
  setTabs(null);

  const qmap = new Map(data.questions.map((q) => [q.id, q]));
  p.questionIds = p.questionIds.filter((id) => qmap.has(id));
  const total = p.questionIds.length;
  const save = () => progress.set(c.id, t.id, p);

  function render() {
    p.current = Math.min(Math.max(0, p.current), total - 1);
    const q = qmap.get(p.questionIds[p.current]);
    const sel = p.answers[q.id];
    const answered = Object.keys(p.answers).length;
    const isLast = p.current === total - 1;
    const keys = Object.keys(q.options);

    app.innerHTML = `
      <div class="page no-tabs" id="qpage">
        <div class="quiz-head">
          <div class="row">
            <button class="icon-btn" id="exit" aria-label="Testten çık">✕</button>
            <div class="center" style="flex:1">
              <div class="q-counter">Soru ${p.current + 1} <small>/ ${total}</small></div>
              <div class="small muted">${p.mode === 'wrongs' ? 'Yanlışları tekrar · ' : ''}${answered} cevaplandı</div>
            </div>
            <button class="icon-btn" id="pal" aria-label="Soru listesi">▦</button>
          </div>
          <div class="progress"><span style="width:${((p.current + 1) / total) * 100}%"></span></div>
        </div>

        ${q.image ? `<img class="q-img" src="data/${esc(q.image)}" alt="">` : ''}
        <div class="q-text">${rich(q.text)}</div>
        <div class="options">
          ${keys
            .map(
              (k) => `<button class="opt ${sel === k ? 'selected' : ''}" data-k="${k}" aria-pressed="${sel === k}">
                <span class="letter">${k}</span><span class="otext">${rich(q.options[k])}</span></button>`
            )
            .join('')}
        </div>
        <p class="hint">Seçimini kaldırmak için şıkka tekrar dokun · Kaydırarak soru değiştirebilirsin</p>
      </div>
      <div class="quiz-nav"><div class="inner">
        <button class="btn" id="prev" ${p.current === 0 ? 'disabled' : ''}>‹ Önceki</button>
        ${
          isLast
            ? `<button class="btn primary" id="finish">Testi Bitir ✓</button>`
            : `<button class="btn primary" id="next">Sonraki ›</button>`
        }
      </div></div>`;

    app.querySelectorAll('.opt').forEach((b) =>
      b.addEventListener('click', () => {
        const k = b.dataset.k;
        if (p.answers[q.id] === k) delete p.answers[q.id];
        else p.answers[q.id] = k;
        save();
        render();
      })
    );
    app.querySelector('#prev').addEventListener('click', () => move(-1));
    app.querySelector('#next')?.addEventListener('click', () => move(1));
    app.querySelector('#finish')?.addEventListener('click', finish);
    app.querySelector('#pal').addEventListener('click', palette);
    app.querySelector('#exit').addEventListener('click', async () => {
      const ok = await confirmDialog({
        title: 'Testten çıkılsın mı?',
        message: 'Cevapların kaydedildi, daha sonra kaldığın yerden devam edebilirsin.',
        ok: 'Çık',
      });
      if (ok) go(`/test/${c.id}/${t.id}`);
    });
  }

  function move(d) {
    const n = p.current + d;
    if (n < 0 || n >= total) return;
    p.current = n;
    save();
    render();
    window.scrollTo(0, 0);
  }

  function palette() {
    const html = `
      <h3>Sorular</h3>
      <div class="legend"><span><i style="background:var(--primary);border-color:var(--primary)"></i>Cevaplandı</span><span><i></i>Boş</span></div>
      <div class="palette mt">
        ${p.questionIds
          .map(
            (id, i) =>
              `<button data-i="${i}" class="${p.answers[id] ? 'answered' : ''} ${i === p.current ? 'current' : ''}">${i + 1}</button>`
          )
          .join('')}
      </div>
      <button class="btn primary" data-finish>Testi Bitir ✓</button>
      <button class="btn" data-cancel>Kapat</button>`;
    customSheet(html, (el, done) => {
      el.querySelectorAll('[data-i]').forEach((b) =>
        b.addEventListener('click', () => {
          p.current = +b.dataset.i;
          save();
          done();
          render();
          window.scrollTo(0, 0);
        })
      );
      el.querySelector('[data-finish]').addEventListener('click', () => {
        done();
        finish();
      });
    });
  }

  async function finish() {
    const blank = total - Object.keys(p.answers).length;
    const ok = await confirmDialog({
      title: 'Test bitirilsin mi?',
      message: blank ? `${blank} soruyu boş bıraktın. Boş sorular yanlış sayılmaz ama puan getirmez.` : 'Tüm soruları cevapladın.',
      ok: 'Bitir',
      cancel: 'Devam Et',
    });
    if (!ok) return;
    let correct = 0, wrong = 0, empty = 0;
    for (const id of p.questionIds) {
      const a = p.answers[id];
      if (!a) empty++;
      else if (a === qmap.get(id).answer) correct++;
      else wrong++;
    }
    const attempt = {
      id: uid(),
      courseId: c.id,
      testId: t.id,
      courseName: c.name,
      testTitle: t.title,
      mode: p.mode,
      questionIds: p.questionIds,
      answers: p.answers,
      correct,
      wrong,
      blank: empty,
      total,
      startedAt: p.startedAt,
      finishedAt: Date.now(),
    };
    attempts.add(attempt);
    progress.clear(c.id, t.id);
    go(`/sonuc/${attempt.id}`, true);
  }

  // Kaydırma (swipe) ile soru değiştirme
  let sx = 0, sy = 0;
  const onStart = (e) => {
    sx = e.touches[0].clientX;
    sy = e.touches[0].clientY;
  };
  const onEnd = (e) => {
    if (!document.getElementById('qpage') || document.querySelector('.backdrop')) return;
    const dx = e.changedTouches[0].clientX - sx;
    const dy = e.changedTouches[0].clientY - sy;
    if (Math.abs(dx) > 70 && Math.abs(dy) < 50) move(dx < 0 ? 1 : -1);
  };
  app.ontouchstart = onStart;
  app.ontouchend = onEnd;

  render();
}

/* ============================================================
   Sonuç ekranı
   ============================================================ */
async function viewResult(attemptId, token) {
  const a = attempts.get(attemptId);
  if (!a) return go('/gecmis', true);
  setTabs(null);
  const pct = score(a);
  const index = await loadIndex().catch(() => null);
  if (stale(token)) return;
  const c = index && findCourse(index, a.courseId);
  const t = c && findTest(c, a.testId);

  app.innerHTML = `
    <div class="page no-tabs">
      ${topbar('Test Sonucu', '/gecmis')}
      <div class="card center">
        <p class="card-sub">${esc(a.courseName)}</p>
        <p class="card-title">${esc(a.testTitle)}${a.mode === 'wrongs' ? ' · Yanlışlar' : ''}</p>
        <div class="score-ring" style="--p:${pct}"><div class="in"><span class="num">${pct}</span><span class="lbl">puan</span></div></div>
        <p class="result-msg">${scoreMessage(pct)}</p>
        <p class="small muted" style="margin:0">${fmtDate(a.finishedAt)} · ${fmtDuration(a.finishedAt - a.startedAt)}</p>
      </div>
      <div class="stats3">
        <div class="stat ok"><div class="v">${a.correct}</div><div class="k">Doğru</div></div>
        <div class="stat no"><div class="v">${a.wrong}</div><div class="k">Yanlış</div></div>
        <div class="stat bl"><div class="v">${a.blank}</div><div class="k">Boş</div></div>
      </div>

      ${
        a.wrong + a.blank > 0
          ? `<a class="btn primary" href="#/inceleme/${a.id}/${a.wrong ? 'yanlis' : 'bos'}">❌ Yanlışlarımı Gör</a>`
          : `<div class="card center" style="background:var(--correct-bg);border-color:var(--correct-bg)"><strong style="color:var(--correct)">🎉 Hiç yanlışın yok!</strong></div>`
      }
      <a class="btn" href="#/inceleme/${a.id}/tumu">📖 Tüm Soruları İncele</a>
      ${t && a.wrong + a.blank > 0 ? `<button class="btn soft" id="retryWrong">🔁 Yanlış ve Boşları Tekrar Çöz</button>` : ''}
      ${t ? `<button class="btn" id="retry">↻ Testi Tekrar Çöz</button>` : ''}
      <a class="btn" href="#${c ? `/ders/${c.id}` : '/'}">← Derse Dön</a>
    </div>`;

  const ensureNoProgress = async () => {
    if (!progress.get(c.id, t.id)) return true;
    return confirmDialog({ title: 'Yarım kalan deneme var', message: 'Bu testte yarım kalan cevapların silinecek.', ok: 'Devam' });
  };
  app.querySelector('#retry')?.addEventListener('click', async () => {
    if (!(await ensureNoProgress())) return;
    const data = await loadTest(c, t);
    startQuiz(c, t, data.questions.map((q) => q.id), 'full');
  });
  app.querySelector('#retryWrong')?.addEventListener('click', async () => {
    if (!(await ensureNoProgress())) return;
    const data = await loadTest(c, t);
    const key = new Map(data.questions.map((q) => [q.id, q.answer]));
    const ids = a.questionIds.filter((id) => key.has(id) && a.answers[id] !== key.get(id));
    startQuiz(c, t, ids, 'wrongs');
  });
}

/* ============================================================
   İnceleme (yanlışlar / boşlar / tümü)
   ============================================================ */
async function viewReview(attemptId, filter = 'yanlis', token) {
  const a = attempts.get(attemptId);
  if (!a) return go('/gecmis', true);
  const index = await loadIndex();
  const c = findCourse(index, a.courseId);
  const t = findTest(c, a.testId);
  if (!t) {
    if (stale(token)) return;
    setTabs(null);
    app.innerHTML = `<div class="page no-tabs">${topbar('İnceleme', `/sonuc/${a.id}`)}
      <div class="empty"><div class="big">📭</div><p>Bu testin soruları artık mevcut değil.</p></div></div>`;
    return;
  }
  const data = await loadTest(c, t);
  if (stale(token)) return;
  setTabs(null);
  const qmap = new Map(data.questions.map((q) => [q.id, q]));
  const items = a.questionIds
    .map((id, i) => ({ q: qmap.get(id), no: i + 1, ans: a.answers[id] }))
    .filter((x) => x.q)
    .map((x) => ({ ...x, state: !x.ans ? 'bos' : x.ans === x.q.answer ? 'dogru' : 'yanlis' }));

  const counts = {
    yanlis: items.filter((x) => x.state === 'yanlis').length,
    bos: items.filter((x) => x.state === 'bos').length,
    tumu: items.length,
  };
  const shown = filter === 'tumu' ? items : items.filter((x) => x.state === filter);
  const chip = (key, label) =>
    `<a class="chip ${filter === key ? 'active' : ''}" href="#/inceleme/${a.id}/${key}" style="text-decoration:none">${label} (${counts[key]})</a>`;

  app.innerHTML = `
    <div class="page no-tabs">
      ${topbar(filter === 'yanlis' ? 'Yanlışlarım' : filter === 'bos' ? 'Boş Bıraktıklarım' : 'Tüm Sorular', `/sonuc/${a.id}`)}
      <div class="chips">${chip('yanlis', '❌ Yanlış')}${chip('bos', '⚪ Boş')}${chip('tumu', '📋 Tümü')}</div>
      ${
        shown.length
          ? shown.map(reviewCard).join('')
          : `<div class="empty"><div class="big">🎉</div><p>Bu bölümde soru yok.</p></div>`
      }
      <a class="btn mt" href="#/sonuc/${a.id}">← Sonuca Dön</a>
    </div>`;

  app.querySelectorAll('[data-explain]').forEach((b) =>
    b.addEventListener('click', () => {
      const box = b.nextElementSibling;
      box.hidden = !box.hidden;
      b.textContent = box.hidden ? '💡 Açıklamayı Göster' : '🙈 Açıklamayı Gizle';
    })
  );
}

function reviewCard({ q, no, ans, state }) {
  const stateLabel = {
    dogru: '<span class="pill ok">✓ Doğru</span>',
    yanlis: '<span class="pill no">✗ Yanlış</span>',
    bos: '<span class="pill bl">○ Boş</span>',
  }[state];
  return `<div class="card review-item">
    <div class="q-no">Soru ${no} ${stateLabel}</div>
    ${q.image ? `<img class="q-img" src="data/${esc(q.image)}" alt="">` : ''}
    <div class="q-text">${rich(q.text)}</div>
    <div class="options">
      ${Object.keys(q.options)
        .map((k) => {
          const isCorrect = k === q.answer;
          const isMine = k === ans;
          const cls = isCorrect ? 'correct' : isMine ? 'wrong' : '';
          const tag = isCorrect ? (isMine ? '✓ Senin cevabın · Doğru' : '✓ Doğru cevap') : isMine ? '✗ Senin cevabın' : '';
          return `<button class="opt ${cls}" disabled><span class="letter">${k}</span>
            <span class="otext">${rich(q.options[k])}${tag ? `<span class="tag">${tag}</span>` : ''}</span></button>`;
        })
        .join('')}
    </div>
    ${
      q.explanation
        ? `<button class="explain-btn" data-explain>💡 Açıklamayı Göster</button>
           <div class="explain" hidden>${rich(q.explanation)}${q.source ? `<span class="src">Kaynak: ${esc(q.source)}</span>` : ''}</div>`
        : ''
    }
  </div>`;
}

/* ============================================================
   Geçmiş
   ============================================================ */
function attemptRow(a, showCourse = true) {
  const pct = score(a);
  return `<a class="card card-link" href="#/sonuc/${a.id}">
    <div class="badge-icon" style="font-size:1.15rem">${pct}</div>
    <div class="grow">
      ${showCourse ? `<p class="card-sub">${esc(a.courseName)}</p>` : ''}
      <p class="card-title" style="font-size:1rem">${esc(a.testTitle)}${a.mode === 'wrongs' ? ' · Yanlışlar' : ''}</p>
      <p class="card-sub small">${fmtDate(a.finishedAt)}</p>
      <div class="row wrap" style="gap:6px;margin-top:6px">
        <span class="pill ok">${a.correct} D</span><span class="pill no">${a.wrong} Y</span><span class="pill bl">${a.blank} B</span>
      </div>
    </div><span class="chev">›</span></a>`;
}

async function viewHistory(token) {
  const index = await loadIndex().catch(() => ({ courses: [] }));
  if (stale(token)) return;
  setTabs('history');
  const all = attempts.all();
  const filter = sessionStorage.getItem('historyFilter') || '';
  const list = filter ? all.filter((a) => a.courseId === filter) : all;
  const courseIds = [...new Set(all.map((a) => a.courseId))];
  const full = list.filter((a) => a.mode === 'full');
  const avg = full.length ? Math.round(full.reduce((s, a) => s + score(a), 0) / full.length) : 0;
  const totals = list.reduce((s, a) => ({ c: s.c + a.correct, w: s.w + a.wrong }), { c: 0, w: 0 });

  app.innerHTML = `
    <div class="page">
      ${topbar('Geçmiş', null)}
      ${
        all.length
          ? `
        ${
          courseIds.length > 1
            ? `<select class="input" id="flt" style="margin-bottom:12px">
                <option value="">Tüm dersler</option>
                ${courseIds
                  .map((id) => {
                    const name = findCourse(index, id)?.name || all.find((a) => a.courseId === id).courseName;
                    return `<option value="${esc(id)}" ${id === filter ? 'selected' : ''}>${esc(name)}</option>`;
                  })
                  .join('')}
              </select>`
            : ''
        }
        <div class="stats3">
          <div class="stat bl" style="background:var(--primary-soft);color:var(--primary-ink)"><div class="v">${list.length}</div><div class="k">Deneme</div></div>
          <div class="stat ok"><div class="v">${totals.c}</div><div class="k">Toplam doğru</div></div>
          <div class="stat no"><div class="v">${totals.w}</div><div class="k">Toplam yanlış</div></div>
        </div>
        ${full.length ? `<p class="center muted" style="margin-top:-6px">Ortalama puan: <strong style="color:var(--primary-ink)">${avg}</strong></p>` : ''}
        ${list.map((a) => attemptRow(a)).join('')}`
          : `<div class="empty"><div class="big">🕘</div><p>Henüz çözülmüş test yok.<br>İlk testini çözdüğünde sonuçların burada görünecek.</p>
             <a class="btn primary mt" href="#/">Derslere Git</a></div>`
      }
    </div>`;
  app.querySelector('#flt')?.addEventListener('change', (e) => {
    sessionStorage.setItem('historyFilter', e.target.value);
    router();
  });
}

/* ============================================================
   Arşiv ve silinenler
   ============================================================ */
async function viewArchive(token) {
  const index = await loadIndex();
  if (stale(token)) return;
  setTabs('archive');
  const byState = (state) => ({
    courses: index.courses.filter((c) => courseStatus(c) === state),
    tests: index.courses
      .filter((c) => courseStatus(c) === 'active')
      .flatMap((c) => c.tests.filter((t) => testStatus(c, t) === state).map((t) => ({ c, t }))),
  });
  const arch = byState('archived');
  const del = byState('deleted');

  const block = (s) => `
    ${s.courses
      .map(
        (c) => `<div class="card card-link"><div class="badge-icon">📚</div>
          <div class="grow"><p class="card-title">${esc(c.name)}</p><p class="card-sub">Ders · ${c.tests.length} test</p></div>
          <button class="more-btn" data-c="${c.id}" aria-label="Seçenekler">⋮</button></div>`
      )
      .join('')}
    ${s.tests
      .map(
        ({ c, t }) => `<div class="card card-link"><div class="badge-icon">📝</div>
          <div class="grow"><p class="card-title">${esc(t.title)}</p><p class="card-sub">${esc(c.name)}</p></div>
          <button class="more-btn" data-c="${c.id}" data-t="${t.id}" aria-label="Seçenekler">⋮</button></div>`
      )
      .join('')}`;
  const emptyState = (s) => !s.courses.length && !s.tests.length;

  app.innerHTML = `
    <div class="page">
      ${topbar('Arşiv', null)}
      <p class="muted" style="margin:0 4px 6px">Arşive kaldırdığın dersler ve testler burada durur. ⋮ menüsünden geri alabilirsin.</p>
      <h2 class="section">🗂️ Arşivdekiler</h2>
      ${emptyState(arch) ? `<div class="empty small" style="padding:18px">Arşiv boş.</div>` : block(arch)}
      <h2 class="section">🗑️ Silinenler</h2>
      ${emptyState(del) ? `<div class="empty small" style="padding:18px">Silinen öğe yok.</div>` : block(del)}
    </div>`;

  app.querySelectorAll('[data-c]').forEach((b) =>
    b.addEventListener('click', () => {
      const c = findCourse(index, b.dataset.c);
      if (b.dataset.t) testMenu(c, findTest(c, b.dataset.t));
      else courseMenu(c);
    })
  );
}

/* ============================================================
   Ayarlar
   ============================================================ */
async function viewSettings() {
  setTabs('settings');
  const me = profiles.current();
  const list = profiles.list();
  const fs = settings.get().fontScale;
  const sizes = [
    [1, 'Normal'],
    [1.12, 'Büyük'],
    [1.25, 'Çok büyük'],
  ];

  app.innerHTML = `
    <div class="page">
      ${topbar('Ayarlar', null)}

      <h2 class="section">Yazı boyutu</h2>
      <div class="card">
        <div class="seg">${sizes
          .map(([v, l]) => `<button data-fs="${v}" class="${Math.abs(fs - v) < 0.01 ? 'active' : ''}">${l}</button>`)
          .join('')}</div>
        <p class="small muted" style="margin:10px 0 0">Örnek: Aşağıdakilerden hangisi doğrudur?</p>
      </div>

      <h2 class="section">Profil</h2>
      <div class="card">
        <div class="row"><div class="badge-icon">${esc(me.name.slice(0, 1).toLocaleUpperCase('tr-TR'))}</div>
          <div class="grow" style="flex:1"><p class="card-title">${esc(me.name)}</p><p class="card-sub">${attempts.all().length} deneme kaydı</p></div>
          <button class="btn soft" id="rename" style="width:auto;min-height:46px">Düzenle</button>
        </div>
      </div>
      ${list
        .filter((p) => p.id !== me.id)
        .map(
          (p) => `<button class="card card-link" data-switch="${p.id}"><div class="badge-icon">${esc(p.name.slice(0, 1).toLocaleUpperCase('tr-TR'))}</div>
            <div class="grow"><p class="card-title">${esc(p.name)}</p><p class="card-sub">Bu profile geç</p></div><span class="chev">›</span></button>`
        )
        .join('')}
      <button class="btn" id="addProfile">➕ Yeni kişi ekle (aynı cihaz)</button>

      <h2 class="section">Veriler</h2>
      <button class="btn danger" id="clearHistory">🧹 Geçmişimi temizle</button>
      ${list.length > 1 ? `<button class="btn danger" id="removeProfile">Profilimi sil</button>` : ''}

      <h2 class="section">Telefona uygulama olarak ekle</h2>
      <div class="card small">
        <p style="margin:0 0 6px"><strong>iPhone (Safari):</strong> Paylaş <span aria-hidden="true">⬆️</span> → "Ana Ekrana Ekle"</p>
        <p style="margin:0"><strong>Android (Chrome):</strong> Menü ⋮ → "Ana ekrana ekle" / "Uygulamayı yükle"</p>
      </div>
      <p class="center small muted mt">Sonuçların yalnızca bu cihazda saklanır.</p>
    </div>`;

  app.querySelectorAll('[data-fs]').forEach((b) =>
    b.addEventListener('click', () => {
      settings.set({ fontScale: +b.dataset.fs });
      router();
    })
  );
  app.querySelector('#rename').addEventListener('click', async () => {
    const v = await promptDialog({ title: 'Adını düzenle', value: me.name });
    if (v) {
      profiles.rename(me.id, v);
      router();
    }
  });
  app.querySelectorAll('[data-switch]').forEach((b) =>
    b.addEventListener('click', () => {
      profiles.switchTo(b.dataset.switch);
      toast('Profil değiştirildi');
      go('/');
    })
  );
  app.querySelector('#addProfile').addEventListener('click', async () => {
    const v = await promptDialog({ title: 'Yeni kişinin adı', placeholder: 'Örn. Mehmet', ok: 'Ekle' });
    if (v) {
      profiles.add(v);
      toast(`${v} profili oluşturuldu`);
      go('/');
    }
  });
  app.querySelector('#clearHistory').addEventListener('click', async () => {
    const ok = await confirmDialog({
      title: 'Geçmiş temizlensin mi?',
      message: 'Tüm test sonuçların kalıcı olarak silinecek.',
      ok: 'Temizle',
      danger: true,
    });
    if (ok) {
      attempts.clear();
      toast('Geçmiş temizlendi');
      router();
    }
  });
  app.querySelector('#removeProfile')?.addEventListener('click', async () => {
    const ok = await confirmDialog({
      title: `${me.name} profili silinsin mi?`,
      message: 'Bu profile ait tüm sonuçlar silinecek.',
      ok: 'Sil',
      danger: true,
    });
    if (ok) {
      profiles.remove(me.id);
      go('/');
      router();
    }
  });
}

/* ============================================================ */
window.addEventListener('hashchange', router);
router();

if ('serviceWorker' in navigator && location.protocol === 'https:') {
  navigator.serviceWorker.register('sw.js').catch(() => {});
}
