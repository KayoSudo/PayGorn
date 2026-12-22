"""Independent runtime probe for rebuilt builds 024-032.

Loads each patch package (UnityPy), checks hashes vs validation.json,
section tables (offsets/bounds/UTF-8), command JSON validity, call-graph
integrity, per-section lint (voiced blocks single-screen <=3 lines, no
Japanese labels/text in modified sections, layout-audit widths), then
simulates engine playback from __prison00_prologue01_CTRL exploring ALL
branches of if/select (flags/random unknown) following params/call
semantics (clearAfter=true = tail call). MemPart StandardPlay mode
triples are explored on both arms.

This is NOT the Windows Unity client (no executable exists in the repo);
it is a protocol-level simulation using the semantics reverse-engineered
into build_patch_*.py. Run from repo root.
"""
import collections, csv, hashlib, json, re, sys
from pathlib import Path
import UnityPy

sys.setrecursionlimit(20000)
JP = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]')
ROOT = Path('.')

def load_text(path):
    env = UnityPy.load(str(path))
    obj = next(o for o in env.objects if o.type.name == 'TextAsset')
    return obj.read().m_Script

def load_bundle(patchdir):
    """Return (data_bytes, points) or raise."""
    data = load_text(patchdir / 'package' / 'scriptdatas').encode('utf-8')
    pts = json.loads(load_text(patchdir / 'package' / 'scriptpoints'))
    return data, pts

def parse_items(text):
    items = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('@@'):
            if '{' in line:
                j = line.index('{')
                items.append(('cmd', line[2:j], json.loads(line[j:]), i + 1))
            else:
                items.append(('cmd', line[2:], {}, i + 1))
            i += 1
        elif line.startswith('\t'):
            block = []
            while i < len(lines) and lines[i].startswith('\t'):
                block.append(lines[i][1:])
                i += 1
            items.append(('text', block, None, None))
        else:
            i += 1
    return items

class Sim:
    def __init__(self, sections):
        self.sec = sections            # name -> items
        self.done = set()
        self.stack = []
        self.cycles = []
        self.missing = []
        self.screens = 0

    def exec_section(self, name):
        if name in self.stack:
            self.cycles.append((tuple(self.stack[self.stack.index(name):]), name))
            return 'fall'
        if name in self.done:
            return 'fall'
        if name not in self.sec:
            self.missing.append(name)
            return 'fall'
        self.stack.append(name)
        out = self.exec_range(self.sec[name], 0, len(self.sec[name]))
        self.stack.pop()
        self.done.add(name)
        return out

    def exec_range(self, items, lo, hi):
        i = lo
        while i < hi:
            it = items[i]
            if it[0] == 'text':
                self.screens += 1
                i += 1
                continue
            _, name, data, _ln = it
            if name == 'call':
                tgt = data.get('id')
                if tgt not in self.sec:
                    self.missing.append(tgt)
                else:
                    self.exec_section(tgt)
                if data.get('clearAfter'):
                    return 'exit'
                i += 1
            elif name == 'if':
                depth = 0; els = None; end = None
                for j in range(i + 1, hi):
                    if items[j][0] != 'cmd':
                        continue
                    if items[j][1] == 'if':
                        depth += 1
                    elif items[j][1] == 'endif':
                        if depth == 0:
                            end = j; break
                        depth -= 1
                    elif items[j][1] == 'else' and depth == 0 and els is None:
                        els = j
                if end is None:
                    return 'fall'
                o1 = self.exec_range(items, i + 1, els if els is not None else end)
                o2 = self.exec_range(items, els + 1, end) if els is not None else 'fall'
                if o1 == 'exit' and o2 == 'exit':
                    return 'exit'
                i = end + 1
            elif name == 'select':
                j = i + 1
                while j < hi and not (items[j][0] == 'cmd' and items[j][1] == 'endselect'):
                    if items[j][0] == 'cmd' and items[j][1] == 'selectlabel':
                        tgt = items[j][2].get('call')
                        if tgt not in self.sec:
                            self.missing.append(tgt)
                        else:
                            self.exec_section(tgt)
                    j += 1
                return 'exit'
            elif name in ('else', 'endif', 'endselect'):
                return 'fall'
            else:
                i += 1
        return 'fall'

def audit_max_width(patchdir):
    p = patchdir / 'materials' / 'layout_audit.tsv'
    bad = 0; rows = 0; mx = 0.0
    with p.open(encoding='utf-8') as f:
        for row in csv.reader(f, delimiter='\t'):
            if len(row) < 11:
                continue
            try:
                w = float(row[7]); lim = float(row[10])
            except ValueError:
                continue
            rows += 1; mx = max(mx, w)
            if w > lim:
                bad += 1
    return rows, bad, mx

def probe(n, orig_data, orig_pts):
    tag = '0%02d' % n if n < 100 else str(n)
    patchdir = ROOT / ('LuckyDog_RU_patch_' + tag)
    res = {'build': tag, 'errors': [], 'warnings': []}
    val = json.loads((patchdir / 'validation.json').read_text(encoding='utf-8'))
    # package integrity
    for name in ('scriptdatas', 'scriptpoints'):
        f = patchdir / 'package' / name
        key = 'patch' + tag
        if not f.is_file():
            res['errors'].append('MISSING package/' + name)
            continue
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        exp = val.get('sha256', {}).get(name, {}).get(key)
        if exp and h != exp:
            res['errors'].append(f'hash mismatch {name}: {h[:12]} vs validation {exp[:12]}')
    if res['errors']:
        res['status'] = 'FAIL(package)'
        return res
    data, pts = load_bundle(patchdir)
    res['sections'] = len(pts)
    if set(pts) != set(orig_pts):
        res['errors'].append(f'section key set differs: +{len(set(pts)-set(orig_pts))} -{len(set(orig_pts)-set(pts))}')
    # offsets / decode
    spans = []
    for k, (a, b) in pts.items():
        if not (0 <= a <= b <= len(data)):
            res['errors'].append(f'offset out of bounds {k} [{a},{b}] len={len(data)}')
        spans.append((a, b, k))
    spans.sort()
    for (a1, b1, k1), (a2, b2, k2) in zip(spans, spans[1:]):
        if a2 < b1:
            res['errors'].append(f'overlap {k1} / {k2}')
    texts = {}
    for k, (a, b) in pts.items():
        try:
            texts[k] = data[a:b].decode('utf-8')
        except UnicodeDecodeError as e:
            res['errors'].append(f'utf8 decode {k}: {e}')
    if res['errors']:
        res['status'] = 'FAIL(table)'
        return res
    # modified sections vs original
    def otext(k):
        a, b = orig_pts[k]
        return orig_data[a:b].decode('utf-8')
    modified = {k for k in pts if texts[k] != otext(k)}
    res['modified'] = len(modified)
    res['untouched'] = len(pts) - len(modified)
    if len(modified) != val.get('modified_sections'):
        res['warnings'].append(f"modified {len(modified)} != validation {val.get('modified_sections')}")
    # parse + lint
    parsed = {}
    bad_json = 0
    for k, t in texts.items():
        try:
            parsed[k] = parse_items(t)
        except Exception as e:
            bad_json += 1
            if bad_json <= 3:
                res['errors'].append(f'command JSON parse {k}: {e}')
    res['bad_json'] = bad_json
    tot_blocks = tot_screens = tot_voiced = 0
    jp_text_in_mod = []
    jp_label_in_mod = []
    long_block = []
    for k in modified:
        items = parsed[k]
        for idx, it in enumerate(items):
            if it[0] == 'text':
                tot_screens += 1
                if len(it[1]) > 3:
                    long_block.append((k, idx, len(it[1])))
                if JP.search('\n'.join(it[1])):
                    jp_text_in_mod.append(k)
            elif it[1] == 'message':
                d = it[2]
                if d.get('voiceFile'):
                    tot_voiced += 1
                lab = d.get('label') or ''
                if lab and JP.search(lab):
                    jp_label_in_mod.append((k, lab))
        tot_blocks += sum(1 for it in items if it[0] == 'text')  # pages; blocks counted below via original? replaced
    # source blocks = blocks in ORIGINAL modified sections
    src_blocks = 0
    for k in modified:
        src_blocks += sum(1 for it in parse_items(otext(k)) if it[0] == 'text')
    res['mod_source_blocks'] = src_blocks
    res['mod_screens'] = tot_screens
    res['mod_voiced'] = tot_voiced
    if src_blocks != val.get('total_source_blocks'):
        res['warnings'].append(f"source blocks {src_blocks} != validation total {val.get('total_source_blocks')}")
    if tot_screens != val.get('total_screens'):
        res['warnings'].append(f"screens {tot_screens} != validation total {val.get('total_screens')}")
    if tot_voiced != val.get('total_voiced_blocks'):
        res['warnings'].append(f"voiced {tot_voiced} != validation total {val.get('total_voiced_blocks')}")
    if long_block:
        res['errors'].append(f'>3-line pages in modified sections: {len(long_block)} e.g. {long_block[:3]}')
    if jp_label_in_mod:
        res['errors'].append(f'Japanese speaker labels in modified: {jp_label_in_mod[:3]}')
    if jp_text_in_mod:
        res['warnings'].append(f'Japanese text remains in modified sections: {sorted(set(jp_text_in_mod))[:5]}')
    # call graph integrity
    missing = set()
    for k, items in parsed.items():
        for it in items:
            if it[0] == 'cmd' and it[1] == 'call':
                t = it[2].get('id')
                if t not in pts:
                    missing.add((k, t))
            elif it[0] == 'cmd' and it[1] == 'selectlabel':
                t = it[2].get('call')
                if t and t not in pts:
                    missing.add((k, t))
    if missing:
        res['errors'].append(f'dangling call targets: {sorted(missing)[:5]}')
    # layout audit widths
    rows, badw, mxw = audit_max_width(patchdir)
    res['audit_rows'] = rows; res['audit_over_limit'] = badw; res['audit_max_width'] = mxw
    if badw:
        res['errors'].append(f'layout audit over-limit rows: {badw}')
    # dynamic simulation from prologue entry (+ as01, as02 and as03 route entries)
    sim = Sim(parsed)
    for entry in ('__prison00_prologue01_CTRL', '__as01_bernardo_001_CTRL', '__as02_luchino_001_CTRL', '__as03_giulio_001_CTRL', '__as04_ivan_001_CTRL', '__rockwell00_start_CTRL'):
        if entry in parsed:
            sim.exec_section(entry)
    res['reachable'] = len(sim.done)
    res['sim_screens'] = sim.screens
    res['cycles'] = len(sim.cycles)
    if sim.missing:
        res['errors'].append(f'simulation missing targets: {sorted(set(sim.missing))[:5]}')
    # modified sections all reachable?
    unreach_mod = sorted(modified - sim.done)
    res['unreachable_modified'] = len(unreach_mod)
    if unreach_mod:
        res['warnings'].append(f'modified sections not reached from entries: {unreach_mod[:8]}')
    res['status'] = 'PASS' if not res['errors'] else 'FAIL'
    return res

def main():
    orig_data = load_text(ROOT / 'originals' / 'scriptdatas').encode('utf-8')
    orig_pts = json.loads(load_text(ROOT / 'originals' / 'scriptpoints'))
    print(f'originals: {len(orig_pts)} sections, {len(orig_data)} bytes')
    allok = True
    for n in range(24, 33):
        r = probe(n, orig_data, orig_pts)
        allok &= (r['status'] == 'PASS')
        print(f"\n== build {r['build']}: {r['status']}")
        for k in ('sections', 'modified', 'untouched', 'mod_source_blocks', 'mod_screens', 'mod_voiced', 'bad_json', 'audit_rows', 'audit_over_limit', 'reachable', 'unreachable_modified', 'cycles'):
            if k in r:
                print(f'   {k}: {r[k]}')
        for e in r['errors']:
            print('   ERROR:', e)
        for w in r['warnings']:
            print('   warn:', w)
    print('\nOVERALL:', 'PASS' if allok else 'FAIL (see above)')

if __name__ == '__main__':
    main()
