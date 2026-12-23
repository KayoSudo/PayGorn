"""Rewrap flat draft JSON (one string per block) into game pagination.

Draft: translation_work/{stem}_ru_{suf}.json  -> list of ["flat text"] per block.
Voiced blocks (header in {stem}_blocks.txt contains .mp3): exactly 1 page,
<=3 lines, limits 900/900/700 px (DejaVu Serif 24 surrogate).
Unvoiced: <=41 chars and <=570 px per line, <=3 lines per page, as many
pages as needed.  Preserves block count only; no old page counts.
Usage: rewrap_rev039.py <suffix> <stem> [<stem> ...]
Writes the file back in place.  Fails loudly on voiced overflow / CJK.
"""
import json, re, sys
from PIL import ImageFont

FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 24)

def wpx(s):
    return FONT.getlength(s)

def wrap_voiced(words, stem, bi):
    specs = [(900,), (900,), (700,)]
    lines, cur = [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        lim = specs[min(len(lines), 2)][0]
        if cur and wpx(trial) > lim:
            lines.append(cur); cur = w
            if len(lines) > 2:
                raise ValueError(f'VOICED >3 lines {stem} b{bi}: {" ".join(words)[:140]}')
        else:
            cur = trial
    if cur:
        lines.append(cur)
    if len(lines) > 3:
        raise ValueError(f'VOICED >3 lines {stem} b{bi}: {" ".join(words)[:140]}')
    return ['\n'.join(lines)]

def wrap_unvoiced(words, stem, bi):
    lines, cur = [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if cur and (len(trial) > 41 or wpx(trial) > 570):
            lines.append(cur); cur = w
        else:
            cur = trial
    if cur:
        lines.append(cur)
    pages = ['\n'.join(lines[i:i + 3]) for i in range(0, len(lines), 3)]
    for pg in pages:
        for ln in pg.split('\n'):
            assert len(ln) <= 41 and wpx(ln) <= 570, (stem, bi, ln)
    return pages

def run(stem, suf):
    path = f'translation_work/{stem}_ru_{suf}.json'
    draft = json.load(open(path, encoding='utf-8'))
    hdrs = [l for l in open(f'translation_work/{stem}_blocks.txt', encoding='utf-8').read().splitlines() if re.match(r'^\d+ \[', l)]
    voiced = ['.mp3' in h for h in hdrs]
    assert len(draft) == len(voiced), (stem, len(draft), len(voiced))
    out = []
    for i, e in enumerate(draft):
        text = ' '.join(p.replace('\n', ' ') for p in e)
        words = text.split()
        out.append(wrap_voiced(words, stem, i + 1) if voiced[i] else wrap_unvoiced(words, stem, i + 1))
    bad = [i + 1 for i, e in enumerate(out) if re.search(r'[\u3040-\u30ff가-힣]', json.dumps(e, ensure_ascii=False))]
    assert not bad, f'CJK in {stem}: {bad}'
    json.dump(out, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(stem, 'rewrapped', len(out), 'blocks,', sum(len(x) for x in out), 'pages')

if __name__ == '__main__':
    suf = sys.argv[1]
    for stem in sys.argv[2:]:
        run(stem, suf)
