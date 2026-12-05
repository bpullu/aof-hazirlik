# pdf_extract.py çıktısını sorulara ayrıştırır (yalnızca A kitapçığı).
# Kullanım: python3 -I scripts/content/parse_exam.py dosya.pdf  -> JSON (stdout)
import sys, re, json, subprocess, os
HERE = os.path.dirname(os.path.abspath(__file__))

def extract(pdf):
    return subprocess.run([sys.executable, '-I', os.path.join(HERE, 'pdf_extract.py'), pdf],
                          capture_output=True, text=True, check=True).stdout

def parse(text):
    pages = text.split('##### SAYFA ')[1:]
    header = None
    a_pages, key = [], None
    for pg in pages:
        m = re.search(r'(20\d\d\s*-\s*20\d\d|20\d\d)\s+(GÜZ|BAHAR|YAZ)\s+([A-ZÇĞİÖŞÜ ]+?)\s*-\s*([AB])\b', pg)
        booklet = m.group(4) if m else None
        if m and header is None and booklet == 'A':
            header = f"{m.group(1).replace(' ', '')} {m.group(2)} {m.group(3).strip()}"
        if re.search(r'Cev|Anahtar', pg) and re.search(r'^\*?\s*1 2 3 4 5', pg, re.M):
            if booklet != 'B' and key is None:
                key = {}
                rows = [l.lstrip('* ').strip() for l in pg.split('\n')]
                for i, r in enumerate(rows):
                    if re.fullmatch(r'(\d{1,2} )+\d{1,2}', r) and i + 1 < len(rows):
                        nums = r.split(); lets = rows[i + 1].split()
                        if len(nums) == len(lets):
                            key.update(zip(map(int, nums), lets))
            continue
        if booklet == 'B':
            continue
        a_pages.append(pg)
    # soruları topla
    lines = []
    for pg in a_pages:
        for col in pg.split('#-- sütun sonu'):
            for ln in col.split('\n'):
                lines.append(ln)
    qs, cur, opt = [], None, None
    for raw in lines:
        s = raw[2:] if raw.startswith(('* ', '  ')) else raw
        s = s.strip()
        if not s:
            if cur is not None and opt is None:
                cur['text'].append('')
            continue
        if re.fullmatch(r'\d{1,2}', s) or re.search(r'(GÜZ|BAHAR|YAZ) ARA', s) or re.fullmatch(r'[A-ZÇĞİÖŞÜ ]{3,}( [AB])?', s) or s in ('A', 'B'):
            continue
        m = re.match(r'^(\d{1,2})\.(?:\s+(.*)|$)', s)
        nxt = (qs[-1]['n'] + 1) if qs else 1
        if m and int(m.group(1)) == nxt and (opt is not None or cur is None or len(cur['options']) >= 4 or 'iptal' in ' '.join(cur['text'])):
            cur = {'n': int(m.group(1)), 'text': [m.group(2) or ''], 'options': {}}
            qs.append(cur); opt = None
            continue
        m = re.match(r'^([A-E])\)\s*(.*)', s)
        if m and cur is not None:
            opt = m.group(1); cur['options'][opt] = m.group(2)
            continue
        if cur is None:
            continue
        if opt is not None:
            if opt == 'E' and re.match(r'^(I|II|III|IV|V)\.\s', s):
                pass
            cur['options'][opt] += ' ' + s
        else:
            cur['text'].append(s)
    out = []
    for q in qs:
        # metin: satırları birleştir, boş satır = paragraf, öncüller ayrı satır
        paras, buf = [], []
        for ln in q['text'] + ['']:
            if ln == '':
                if buf: paras.append(buf); buf = []
            else:
                buf.append(ln)
        txt_paras = []
        for p in paras:
            segs = []
            for ln in p:
                if re.match(r'^(I|II|III|IV|V|VI)\.\s', ln) or not segs:
                    segs.append(ln)
                else:
                    segs[-1] += ' ' + ln
            txt_paras.append('\n'.join(segs))
        text = '\n\n'.join(txt_paras)
        text = re.sub(r'(\w)- (\w)', r'\1\2', text) if False else text
        opts = {k: re.sub(r'\s+', ' ', v).strip() for k, v in q['options'].items()}
        out.append({'n': q['n'], 'text': text, 'options': opts})
    key = key or {}
    for q in out:
        q['answer'] = key.get(q['n'])
        q['cancelled'] = 'iptal edilmiştir' in q['text'] or not q['options']
    return {'header': header, 'key': ''.join(str(key.get(i, '?')) for i in range(1, 21)), 'questions': out}

if __name__ == '__main__':
    print(json.dumps(parse(extract(sys.argv[1])), ensure_ascii=False, indent=1))
