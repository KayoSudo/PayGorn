import json, sys, subprocess, re
from PIL import ImageFont

FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 24)

def wpx(s):
    return FONT.getlength(s)

def flatten(e):
    if isinstance(e, str):
        return e
    parts = []
    for pg in e:
        if isinstance(pg, list):
            parts.extend(pg)
        else:
            parts.append(pg)
    return ' '.join(parts)

def words_of(text):
    return text.replace('\n', ' ').split()

def wrap_voiced(words):
    specs = [(62, 880), (62, 880), (48, 685)]
    lines = []
    cur = ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        maxch, maxpx = specs[min(len(lines), 2)]
        if cur and (len(trial) > maxch or wpx(trial) > maxpx):
            lines.append(cur)
            cur = w
            if len(lines) > 2:
                raise ValueError('VOICED FAIL (>3 lines): ' + ' '.join(words)[:120])
        else:
            cur = trial
    if cur:
        lines.append(cur)
    if len(lines) > 3:
        raise ValueError('VOICED FAIL (>3 lines): ' + ' '.join(words)[:120])
    return '\n'.join(lines)

def balance(words, nlines, ctx=''):
    total = sum(len(w) + 1 for w in words)
    if not words:
        return [''] * nlines
    per = total / nlines if nlines else total
    lines = []
    cur = []
    acc = 0
    for w in words:
        wl = len(w) + 1
        idx = min(int(acc / per), nlines - 1) if per else 0
        while len(lines) < idx:
            lines.append(' '.join(cur))
            cur = []
        cur.append(w)
        acc += wl
    if cur:
        lines.append(' '.join(cur))
    while len(lines) < nlines:
        lines.append('')
    for ln in lines:
        if len(ln) > 41 or wpx(ln) > 570:
            raise ValueError('UNVOICED LINE OVER LIMIT (%dch %.0fpx): %s' % (len(ln), wpx(ln), ln[:120]))
    return lines

def wrap_unvoiced(words, old_pages):
    if old_pages <= 1:
        lines = []
        cur = ''
        for w in words:
            trial = (cur + ' ' + w).strip()
            if cur and (len(trial) > 41 or wpx(trial) > 570):
                lines.append(cur)
                cur = w
            else:
                cur = trial
        if cur:
            lines.append(cur)
        if len(lines) <= 3:
            return ['\n'.join(lines)]
        lines = balance(words, 3)
        return ['\n'.join(lines)]
    lines = balance(words, old_pages * 3)
    pages = []
    for i in range(old_pages):
        pages.append('\n'.join(lines[i * 3:(i + 1) * 3]))
    return pages

def run(stem, suf):
    path = f'translation_work/{stem}_ru_{suf}.json'
    draft = json.load(open(path, encoding='utf-8'))
    old = json.loads(subprocess.check_output(['git', 'show', f'HEAD:{path}'], text=True))
    hdrs = [l for l in open(f'translation_work/{stem}_blocks.txt', encoding='utf-8').read().splitlines() if re.match(r'^\d+ \[', l)]
    voiced = ['mp3' in h for h in hdrs]
    assert len(draft) == len(old) == len(voiced), (stem, len(draft), len(old), len(voiced))
    old_pages = [len(e) for e in old]
    outd = []
    for i, e in enumerate(draft):
        w = words_of(flatten(e))
        try:
            outd.append([wrap_voiced(w)] if voiced[i] else wrap_unvoiced(w, old_pages[i]))
        except ValueError as ex:
            raise ValueError(f'FAIL {stem} {i+1} ' + str(ex))
    json.dump(outd, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    bad = [i + 1 for i, e in enumerate(outd) if re.search(r'[\u3040-\u30ff가-힣]', json.dumps(e, ensure_ascii=False))]
    tot = sum(old_pages)
    print(stem, 'rev-normalized', len(outd), 'pages', tot, 'old', tot, 'cjk-clean' if not bad else f'CJK {bad}')

if __name__ == '__main__':
    suf = sys.argv[1]
    for stem in sys.argv[2:]:
        run(stem, suf)
