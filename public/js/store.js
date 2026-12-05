// Cihazda (localStorage) tutulan kişisel veriler: profiller, geçmiş, yarım kalan testler, arşiv/silme tercihleri.
const NS = 'aof';

function read(key, fallback) {
  try {
    const v = localStorage.getItem(key);
    return v == null ? fallback : JSON.parse(v);
  } catch {
    return fallback;
  }
}
function write(key, value) {
  localStorage.setItem(key, JSON.stringify(value));
}

export const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 7);

/* ---------- Profiller (aynı cihazı birden fazla kişi kullanabilir) ---------- */
export const profiles = {
  list: () => read(`${NS}:profiles`, []),
  current() {
    const id = read(`${NS}:current`, null);
    const list = this.list();
    return list.find((p) => p.id === id) || list[0] || null;
  },
  add(name) {
    const p = { id: uid(), name: name.trim(), createdAt: Date.now() };
    write(`${NS}:profiles`, [...this.list(), p]);
    write(`${NS}:current`, p.id);
    return p;
  },
  switchTo(id) {
    write(`${NS}:current`, id);
  },
  rename(id, name) {
    write(`${NS}:profiles`, this.list().map((p) => (p.id === id ? { ...p, name: name.trim() } : p)));
  },
  remove(id) {
    write(`${NS}:profiles`, this.list().filter((p) => p.id !== id));
    for (const k of Object.keys(localStorage)) {
      if (k.startsWith(`${NS}:p:${id}:`)) localStorage.removeItem(k);
    }
    const next = this.list()[0];
    write(`${NS}:current`, next ? next.id : null);
  },
};

const pk = (k) => `${NS}:p:${profiles.current()?.id || 'anon'}:${k}`;

/* ---------- Çözülen testler (geçmiş) ---------- */
export const attempts = {
  all: () => read(pk('attempts'), []),
  get(id) {
    return this.all().find((a) => a.id === id) || null;
  },
  add(a) {
    write(pk('attempts'), [a, ...this.all()]);
  },
  remove(id) {
    write(pk('attempts'), this.all().filter((a) => a.id !== id));
  },
  forTest(courseId, testId) {
    return this.all().filter((a) => a.courseId === courseId && a.testId === testId);
  },
  forCourse(courseId) {
    return this.all().filter((a) => a.courseId === courseId);
  },
  clear() {
    write(pk('attempts'), []);
  },
};

/* ---------- Yarım kalan testler ---------- */
export const progress = {
  all: () => read(pk('progress'), {}),
  get(courseId, testId) {
    return this.all()[`${courseId}/${testId}`] || null;
  },
  set(courseId, testId, value) {
    const all = this.all();
    all[`${courseId}/${testId}`] = value;
    write(pk('progress'), all);
  },
  clear(courseId, testId) {
    const all = this.all();
    delete all[`${courseId}/${testId}`];
    write(pk('progress'), all);
  },
};

/* ---------- Arşiv / silme (kişiye özel) ---------- */
// Değerler: 'active' | 'archived' | 'deleted'. Yoksa içerik dosyasındaki durum geçerlidir.
export const visibility = {
  get: () => read(pk('visibility'), { courses: {}, tests: {} }),
  course(id) {
    return this.get().courses[id] || null;
  },
  test(courseId, testId) {
    return this.get().tests[`${courseId}/${testId}`] || null;
  },
  setCourse(id, state) {
    const v = this.get();
    if (state) v.courses[id] = state; else delete v.courses[id];
    write(pk('visibility'), v);
  },
  setTest(courseId, testId, state) {
    const v = this.get();
    const k = `${courseId}/${testId}`;
    if (state) v.tests[k] = state; else delete v.tests[k];
    write(pk('visibility'), v);
  },
};

/* ---------- Ayarlar (cihaz geneli) ---------- */
export const settings = {
  get: () => ({ fontScale: 1, ...read(`${NS}:settings`, {}) }),
  set(patch) {
    write(`${NS}:settings`, { ...this.get(), ...patch });
  },
};
