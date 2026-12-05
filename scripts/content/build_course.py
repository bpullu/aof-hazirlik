# Ayrıştırılmış sınavları (scripts/content/parsed/<ders>/*.json) + açıklamaları
# (scripts/content/explanations/<ders>.py) birleştirip public/data altına yazar ve index.json'u günceller.
# Kullanım: python3 -I scripts/content/build_course.py <ders-id>
import json, os, re, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '..')
sys.path.insert(0, HERE)
from dump_unique import qid

COURSES = {
 'turizm-ekonomisi': ('Turizm Ekonomisi', 'TE', 'turizm_ekonomisi'),
 'konaklama-isletmeciligi': ('Konaklama İşletmeciliği', 'Kİ', 'konaklama'),
 'turizm-mevzuati': ('Turizm Mevzuatı', 'TM', 'mevzuat'),
 'turizmde-otomasyon-sistemleri': ('Turizmde Otomasyon Sistemleri', 'TO', 'otomasyon'),
 'istatistik': ('İstatistik', 'İS', 'istatistik'),
 'bilisim-sistemleri': ('Bilişim Sistemleri', 'BS', 'bilisim'),
}

def fmt(text):
    text = text.replace(' \u0327', '').replace('\u0327', '')
    for a, b in (('birideğildir', 'biri __değildir__'), ('__enfazla__', '__en fazla__'), ('zorunludeğildir', 'zorunlu __değildir__'),
                 ('yeralmaz', 'yer __almaz__'), ("__projelerini''__", "projelerini\""), ('refahdesteklemesi', 'refahı desteklemesi'),
                 ('aşağidakilerden', 'aşağıdakilerden'), ('ekonomisitemel', 'ekonomisi temel'),
                 ('(POS)sistemi', '(POS) sistemi'), ('\nII. Açık üretim', '\nIII. Açık üretim')):
        text = text.replace(a, b)
    text = re.sub(r'\s+([?.,])', r'\1', text) if False else text
    # bitişik altı çizili kelimeleri birleştir, kalın yap
    text = re.sub(r'__([^_]+)__(\s+)__([^_]+)__', r'__\1\2\3__', text)
    text = re.sub(r'__([^_]+)__(\s+)__([^_]+)__', r'__\1\2\3__', text)
    return re.sub(r'__([^_]+)__', r'**__\1__**', text)

def main(cid):
    name, short, mod = COURSES[cid]
    spec = importlib.util.spec_from_file_location(mod, os.path.join(HERE, 'explanations', mod + '.py'))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out_dir = os.path.join(ROOT, 'public', 'data', 'tests', cid)
    os.makedirs(out_dir, exist_ok=True)
    tests = []
    missing = []
    for src, tid, title in m.TESTS:
        d = json.load(open(os.path.join(HERE, 'parsed', cid, src + '.json'), encoding='utf-8'))
        qs = []
        for q in d['questions']:
            if q.get('cancelled'):
                continue
            for (s, n), patch in getattr(m, 'PATCHES', {}).items():
                if s == src and n == q['n']:
                    for k, v in patch.items():
                        if k == 'options': q['options'].update(v)
                        else: q[k] = v
            q['options'] = {k: re.sub(r'([a-zçğıöşü]{2})([A-ZÇĞİÖŞÜ])', r'\1 \2', v).replace('Elektra Phone', 'ElektraPhone') for k, v in q['options'].items()}
            i = qid(q, q['answer'])
            assert q['answer'] in q['options'], (src, q['n'], q['answer'])
            assert len(q['options']) == 5 and all(q['options'].values()), (src, q['n'])
            expl = m.E.get(i)
            if not expl:
                missing.append((i, src, q['n']))
            qs.append({'id': q['n'], 'text': fmt(q['text']), 'options': q['options'], 'answer': q['answer'],
                       'explanation': expl or '', 'source': f"{title} (A kitapçığı), soru {q['n']}"})
        json.dump({'id': tid, 'courseId': cid, 'title': title, 'questions': qs},
                  open(os.path.join(out_dir, tid + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        tests.append({'id': tid, 'title': title, 'file': f'tests/{cid}/{tid}.json', 'questionCount': len(qs), 'status': 'active'})
    idx_p = os.path.join(ROOT, 'public', 'data', 'index.json')
    idx = json.load(open(idx_p, encoding='utf-8'))
    course = {'id': cid, 'name': name, 'short': short, 'description': 'Geçmiş yılların ara sınav soruları (A kitapçığı).',
              'status': 'active', 'tests': tests}
    idx['courses'] = [c for c in idx['courses'] if c['id'] != cid] + [course]
    json.dump(idx, open(idx_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f'{name}: {len(tests)} test, {sum(t["questionCount"] for t in tests)} soru; açıklaması eksik: {len(missing)}')
    for x in missing: print('  eksik', *x)

if __name__ == '__main__':
    main(sys.argv[1])
