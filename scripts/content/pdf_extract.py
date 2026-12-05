# AÖF sınav PDF'inden (metin katmanlı) filigransız, sütun sırasıyla metin çıkarır.
# Kullanım: python3 -I scripts/content/pdf_extract.py dosya.pdf > dosya.txt
import sys, pdfplumber

BLACK = (0.0, 0.0, 0.0)

def keep(obj):
    if obj.get('object_type') == 'char':
        return obj.get('non_stroking_color') in (BLACK, (0,), [0], 0, None) and obj.get('upright', True)
    return True

def underlines(page):
    segs = []
    for o in page.lines + page.rects + page.curves:
        h = o.get('height', 0)
        w = o['x1'] - o['x0']
        if w > 5 and h < 2.5:
            segs.append((o['x0'], o['x1'], o['top']))
    return segs

def mark_underlined(words, segs):
    out = []
    for w in words:
        t = w['text']
        hit = None
        for s in segs:
            ov = min(w['x1'], s[1]) - max(w['x0'], s[0])
            if ov > 0.6 * (w['x1'] - w['x0']) and -3 <= s[2] - w['bottom'] <= 4:
                hit = s
        if hit:
            if t[-1] in '?.,;:)' and hit[1] < w['x1'] - 1:
                t = '__' + t[:-1] + '__' + t[-1]
            else:
                t = '__' + t + '__'
        out.append(t)
    return out

pdf = pdfplumber.open(sys.argv[1])
for pn, page in enumerate(pdf.pages, 1):
    page = page.filter(keep)
    W = page.width
    segs = underlines(page)
    print(f'##### SAYFA {pn}')
    for x0, x1 in ((0, W / 2), (W / 2, W)):
        col = page.crop((x0, 40, x1, page.height - 45))
        words = col.extract_words(keep_blank_chars=False, use_text_flow=False, extra_attrs=['fontname'])
        # satırlara grupla
        lines = []
        for w in sorted(words, key=lambda w: (round(w['top']), w['x0'])):
            if lines and abs(lines[-1][0] - w['top']) < 3:
                lines[-1][1].append(w)
            else:
                lines.append([w['top'], [w]])
        prev = None
        for top, ws in lines:
            ws.sort(key=lambda w: w['x0'])
            if prev is not None and top - prev > 18:
                print()
            prev = top
            bold = all('B' in w['fontname'].split('+')[-1][-2:] or 'Bold' in w['fontname'] for w in ws)
            txt = ' '.join(mark_underlined(ws, segs))
            print(('* ' if bold else '  ') + txt)
        print('#-- sütun sonu')
