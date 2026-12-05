// İçerik (dersler, testler, sorular) data/ klasöründeki JSON dosyalarından okunur.
import { visibility } from './store.js';

let indexPromise = null;
const testCache = new Map();

export function loadIndex() {
  if (!indexPromise) {
    indexPromise = fetch('data/index.json', { cache: 'no-cache' })
      .then((r) => {
        if (!r.ok) throw new Error('İçerik yüklenemedi');
        return r.json();
      })
      .catch((e) => {
        indexPromise = null;
        throw e;
      });
  }
  return indexPromise;
}

export async function loadTest(course, test) {
  const key = `${course.id}/${test.id}`;
  if (!testCache.has(key)) {
    const r = await fetch(`data/${test.file}`, { cache: 'no-cache' });
    if (!r.ok) throw new Error('Test yüklenemedi');
    const data = await r.json();
    data.questions.forEach((q, i) => {
      if (q.id == null) q.id = i + 1;
      q.id = String(q.id);
    });
    testCache.set(key, data);
  }
  return testCache.get(key);
}

export function findCourse(index, courseId) {
  return index.courses.find((c) => c.id === courseId) || null;
}
export function findTest(course, testId) {
  return course?.tests.find((t) => t.id === testId) || null;
}

/** Kişinin kendi tercihi > içerik dosyasındaki durum > aktif */
export function courseStatus(course) {
  if (course.status === 'deleted') return 'removed';
  return visibility.course(course.id) || course.status || 'active';
}
export function testStatus(course, test) {
  if (test.status === 'deleted') return 'removed';
  return visibility.test(course.id, test.id) || test.status || 'active';
}

export function activeTests(course) {
  return course.tests.filter((t) => testStatus(course, t) === 'active');
}
