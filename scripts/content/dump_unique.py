# Bir dersin ayrıştırılmış testlerindeki benzersiz soruları (metin + doğru cevap metni) kısa kimlikle listeler.
import json, sys, glob, hashlib, re, os
def norm(s): return re.sub(r'[^a-zçğıöşü0-9]', '', s.replace('__','').replace('İ','i').replace('I','ı').lower())
def qid(q, key):
    ans = q['options'].get(key, '') if key else ''
    return hashlib.md5((norm(q['text']) + '|' + norm(ans)).encode()).hexdigest()[:6]
if __name__ == '__main__':
    seen = {}
    for f in sorted(glob.glob(sys.argv[1] + '/*.json')):
        d = json.load(open(f))
        for q in d['questions']:
            if q.get('cancelled'): continue
            i = qid(q, q['answer'])
            seen.setdefault(i, [q, []])[1].append(os.path.basename(f)[:4] + f"#{q['n']}")
    for i, (q, occ) in seen.items():
        t = q['text'].replace('\n', ' / ')
        print(f"[{i}] {t} || " + ' | '.join(f"{k}){v}" for k, v in q['options'].items()) + f" => {q['answer']}  ({','.join(occ)})")
    print(len(seen), 'benzersiz', file=sys.stderr)
