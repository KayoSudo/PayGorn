import json, subprocess, re, sys, glob, unicodedata
sys.path.insert(0, 'translation_work')
import importlib.util
_spec = importlib.util.spec_from_file_location('normalize_rev', 'translation_work/normalize_rev.py')
_nr = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_nr)
wrap_voiced, wrap_unvoiced, flatten, wpx = _nr.wrap_voiced, _nr.wrap_unvoiced, _nr.flatten, _nr.wpx

ALLOWED = {'CR:5','GD','DOI','BOI','Fanculo','Cazzo','Cavolo','Stronzo','Vaffanculo','Che','palle','Porca','puttana','Merda','Cosa','Nostra','NY','III','II','IV','AT&T','Grazie','mille'}
CJKRE = re.compile(r'[\u3040-\u30ff\u3400-\u9fff가-힣]')

def check(stem):
    paths = sorted(glob.glob(f'translation_work/{stem}_ru_*.json'))
    assert paths, stem
    path = paths[-1]
    draft = json.load(open(path, encoding='utf-8'))
    old = json.loads(subprocess.check_output(['git', 'show', f'HEAD:{path}'], text=True))
    hdrs = [l for l in open(f'translation_work/{stem}_blocks.txt', encoding='utf-8').read().splitlines() if re.match(r'^\d+ \[', l)]
    voiced = ['mp3' in h for h in hdrs]
    issues = []
    cjk = []
    foreign = []
    if len(draft) != len(old) or len(draft) != len(voiced):
        issues.append(('COUNT MISMATCH', len(draft), len(voiced), len(old)))
        print(stem, 'ISSUES', issues)
        return
    for i, e in enumerate(draft):
        text = flatten(e)
        words = text.replace('\n', ' ').split()
        oldp = len(old[i])
        try:
            if voiced[i]:
                out = wrap_voiced(words)
                if oldp != 1:
                    issues.append((i + 1, 'PAGE', (1, oldp), text[:80]))
            else:
                pages = wrap_unvoiced(words, oldp)
                if len(pages) != oldp:
                    issues.append((i + 1, 'PAGE', (len(pages), oldp), text[:80]))
        except ValueError as ex:
            issues.append((i + 1, 'FAIL', str(ex)[:160]))
        if CJKRE.search(text):
            cjk.append(i + 1)
        # FOREIGN heuristic
        for tok in re.findall(r'[A-Za-z]{4,}', text):
            if tok not in ALLOWED:
                foreign.append((i + 1, tok))
        if any(0x0300 <= ord(c) <= 0x036F for c in text):
            foreign.append((i + 1, 'COMBINING'))
        for ch in text:
            o = ord(ch)
            if (0x0370 <= o <= 0x03FF) or (0x0400 <= o <= 0x04FF and ch not in ''):
                pass
            elif o > 0x2500 and not (0x2000 <= o <= 0x206F):
                # CJK etc already flagged; flag other exotic scripts loosely
                if CJKRE.match(ch):
                    pass
        # non-RU script check: any char outside Cyrillic/Latin/punct/digits
        for ch in text:
            o = ord(ch)
            if o >= 0x0370 and not (0x0400 <= o <= 0x04FF) and not (0x2000 <= o <= 0x206F) and not (0x2500 <= o <= 0x257F) and ch not in '—–…«»·':
                if not CJKRE.match(ch):
                    foreign.append((i + 1, 'NONRU-SCRIPT'))
                break
    out = f'{stem} ' + ('OK []' if not issues and not cjk and not foreign else f'ISSUES {issues}')
    if cjk:
        out += f'  CJK{cjk}'
    if foreign:
        out += f'  FOREIGN{foreign[:8]}'
    print(out)

for stem in sys.argv[1:]:
    check(stem)
