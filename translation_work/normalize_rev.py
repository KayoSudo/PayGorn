import json, re, subprocess, sys
from PIL import ImageFont
font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 24)
def wpx(s): return font.getlength(s)
def flatten(block):
    if isinstance(block, str): return [block]
    if block and isinstance(block[0], list):
        return [ln for pg in block for ln in pg]
    return list(block)
def words_of(block):
    w = []
    for ln in flatten(block): w += ln.split()
    return w
def wrap_voiced(words):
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
def wrap_unvoiced(words, old_pages):
    # Preserve the old page count: balance words over old_pages*3 lines (or fewer).
    if old_pages <= 1:
        # greedy, must fit one page of <=3 lines (38ch / 555px per normalize_037 spec,
        # but allow up to 41ch/570px layout limits when balancing)
        lines = []; cur = ''
        for w in words:
            cand = w if not cur else cur + ' ' + w
            if len(cand) > 41 or wpx(cand) > 570:
                if cur: lines.append(cur); cur = w
                else: lines.append(w)
            else: cur = cand
        if cur: lines.append(cur)
        if len(lines) > 3:
            # balance into 3 lines
            lines = balance(words, 3)
        return ['\n'.join(lines)] if lines else ['']
    nlines = old_pages * 3
    lines = balance(words, nlines)
    return ['\n'.join(lines[i:i+3]) for i in range(0, len(lines), 3)] or ['']
def balance(words, nlines):
    if not words: return []
    total = sum(len(w) + 1 for w in words)
    lines = []; cur = ''; acc = 0; cut = 1
    for w in words:
        cand = w if not cur else cur + ' ' + w
        cur = cand; acc += len(w) + 1
        if cut < nlines and acc >= total * cut / nlines:
            lines.append(cur); cur = ''; cut += 1
    if cur: lines.append(cur)
    for ln in lines:
        if len(ln) > 41 or wpx(ln) > 570:
            raise ValueError('UNVOICED LINE OVER LIMIT (%dch %.0fpx): %s' % (len(ln), wpx(ln), ln[:120]))
    return lines
def run(stem, suf):
    p = f'translation_work/{stem}_ru_{suf}.json'
    d = json.load(open(p, encoding='utf-8'))
    old_src = subprocess.run(['git', 'show', f'HEAD:{p}'], capture_output=True, text=True).stdout
    old = json.loads(old_src)
    old_pages = [len(b) for b in old]
    hdrs = [l for l in open(f'translation_work/{stem}_blocks.txt', encoding='utf-8').read().splitlines() if re.match(r'^\d+ \[', l)]
    voiced = ['mp3' in l for l in hdrs]
    assert len(d) == len(voiced) == len(old_pages), (stem, len(d), len(voiced), len(old_pages))
    outd = []
    for i, b in enumerate(d):
        w = words_of(b)
        try:
            outd.append(wrap_voiced(list(w)) if voiced[i] else wrap_unvoiced(list(w), old_pages[i]))
        except ValueError as e:
            print('FAIL', stem, i + 1, e); raise
    got = [len(b) for b in outd]
    if got != old_pages:
        diffs = [(i + 1, got[i], old_pages[i]) for i in range(len(got)) if got[i] != old_pages[i]]
        print('PAGE DIFF', stem, diffs)
    json.dump(outd, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(stem, 'rev-normalized', len(outd), 'pages', sum(got), 'old', sum(old_pages))
if __name__ == '__main__':
    suf = sys.argv[1]
    for stem in sys.argv[2:]: run(stem, suf)
