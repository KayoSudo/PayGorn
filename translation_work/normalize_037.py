import json, re, sys
from PIL import ImageFont
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 24)
def wpx(s): return font.getlength(s)
def flatten(block):
    if isinstance(block, str): return [block]
    if block and isinstance(block[0], list):
        return [ln for pg in block for ln in pg]
    return list(block)
def rewrap(block, is_v):
    words = []
    for ln in flatten(block): words += ln.split()
    if is_v:
        specs = [(62, 880), (62, 880), (48, 685)]
        lines = []; i = 0
        while words:
            lim, px = specs[min(i, 2)]
            cur = ''
            while words:
                cand = words[0] if not cur else cur + ' ' + words[0]
                if len(cand) <= lim and wpx(cand) <= px: cur = cand; words.pop(0)
                else: break
            if not cur: cur = words.pop(0)
            lines.append(cur); i += 1
        if len(lines) > 3:
            raise ValueError('VOICED FAIL too long: ' + ' '.join(lines)[:160])
        return ['\n'.join(lines)] if lines else ['']
    lines = []; cur = ''
    for w in words:
        cand = w if not cur else cur + ' ' + w
        if len(cand) > 38 or wpx(cand) > 555:
            if cur: lines.append(cur); cur = w
            else: lines.append(w)
        else: cur = cand
    if cur: lines.append(cur)
    return ['\n'.join(lines[i:i+3]) for i in range(0, len(lines), 3)] or ['']
SHORT = {
 ('as04_ivan_001', 16): "«Как по сведениям. DOI с полицией никак не связаны. Скорее, DOI и не собираются. По-джименски…… но спасибо, впрочем»",
 ('as04_ivan_002', 5): "«── Наружное дело ── как обычно. Сезон ── ремонтов много, сроки везде отстают, но ── проблем нет. Прочее ── успешно»",
}
def run(stem):
    p = f'translation_work/{stem}_ru_037.json'
    s = open(p, encoding='utf-8').read()
    out = []; in_str = False; esc = False; i = 0
    while i < len(s):
        ch = s[i]
        if in_str:
            if esc: out.append(ch); esc = False; i += 1; continue
            if ch == '\\': out.append(ch); esc = True; i += 1; continue
            if ch == '"': out.append(ch); in_str = False; i += 1; continue
            if ch == '\n':
                out.append('\\n'); i += 1
                while i < len(s) and s[i] in ' \t': i += 1
                continue
            out.append(ch); i += 1; continue
        else:
            out.append(ch)
            if ch == '"': in_str = True
            i += 1
    open(p, 'w', encoding='utf-8').write(''.join(out))
    d = json.load(open(p, encoding='utf-8'))
    hdrs = [l for l in open(f'translation_work/{stem}_blocks.txt', encoding='utf-8').read().splitlines() if re.match(r'^\d+ \[', l)]
    voiced = ['mp3' in l for l in hdrs]
    assert len(d) == len(voiced), (stem, len(d), len(voiced))
    for i in range(len(d)):
        key = (stem, i + 1)
        if key in SHORT: d[i] = [SHORT[key]]
    outd = []
    for i, b in enumerate(d):
        try:
            outd.append(rewrap(b, voiced[i]))
        except ValueError as e:
            print('FAIL', stem, i + 1, e); raise
    json.dump(outd, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(stem, 'normalized', len(outd))
if __name__ == '__main__':
    for stem in sys.argv[1:]: run(stem)
