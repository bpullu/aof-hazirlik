"""Elle yazılmış (görüntü tabanlı PDF'ten aktarılmış) sınav metnini parse_exam.py çıktısıyla aynı JSON'a çevirir.

Biçim:
    KEY: BBDAA...            (20 harf; iptal edilen soru için '-')
    1. Soru metni            (sonraki satırlar, şık başlayana kadar metne yeni satır olarak eklenir)
    I. öncül
    A) şık
    ...
Boş satırlar yok sayılır. Altı çizili ifadeler için __…__ kullanın.

Kullanım: python3 -I scripts/content/manual_to_parsed.py girdi.txt > parsed/<ders>/<kaynak>.json
"""
import json, re, sys

def parse(src):
    key, qs, cur = None, [], None
    for line in src.splitlines():
        line = line.rstrip()
        if not line.strip():
            continue
        if line.startswith('KEY:'):
            key = line[4:].strip()
            continue
        m = re.match(r'^(\d{1,2})\.\s+(.*)$', line)
        if m and (cur is None or len(cur['options']) == 5):
            cur = {'n': int(m.group(1)), 'text': m.group(2), 'options': {}}
            qs.append(cur)
            continue
        m = re.match(r'^([A-E])\)\s*(.*)$', line)
        if m:
            cur['options'][m.group(1)] = m.group(2)
            continue
        if cur['options']:
            raise SystemExit(f'Soru {cur["n"]}: şıktan sonra metin: {line!r}')
        cur['text'] += '\n' + line.strip()
    assert key and len(key) == len(qs) == 20, (key, len(qs))
    for q, a in zip(qs, key):
        assert len(q['options']) == 5, q['n']
        q['answer'] = None if a == '-' else a
        q['cancelled'] = a == '-'
    for i, q in enumerate(qs, 1):
        assert q['n'] == i, (i, q['n'])
    return {'header': None, 'key': key, 'questions': [q for q in qs if not q['cancelled']]}

if __name__ == '__main__':
    print(json.dumps(parse(open(sys.argv[1], encoding='utf-8').read()), ensure_ascii=False, indent=1))
