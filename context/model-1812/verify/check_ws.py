#!/usr/bin/env python3
"""Reusable checks of a model-1812 workstream's outputs (verifier rounds 2 and 3).

    cd /home/user/830102726
    python3 -I context/model-1812/verify/check_ws.py WS1                 # scans (b)-(d) on WS1's own paths
    python3 -I context/model-1812/verify/check_ws.py WS1 --rerun          # plus (a): every command listed for WS1
    python3 -I context/model-1812/verify/check_ws.py WS2a --paths equipment/10-ff1 --md context/model-1812/WS2a.md
    python3 -I context/model-1812/verify/check_ws.py WS5 --cmd "python3 -I model/emulator/bench.py" \
            --out model/emulator/results/bench.json --rtol 1e-6
    python3 -I context/model-1812/verify/check_ws.py baseline             # the v10 base itself (results/ only)

(a) rerun: each command runs in a fresh shell process (OMP/OPENBLAS = 1 thread). The files it is expected to
    write are copied first to out/<WS>/ref/, the command is run, the new files are compared with the copies
    (relative tolerance --rtol, absolute --atol), and the original bytes are put back (--keep to leave the new
    files). Commands come from --cmd/--out or from verify/ws_commands.json (fill it from each workstream's final
    answer: {"WS1": [{"cmd": "...", "outputs": ["model/v10/results/ws1/x.json"], "timeout": 600}]}).
(b) Markdown scan (heuristic, report only): lines with a number that have no source marker nearby
    ([ASUMSI], an author-year, [n], p./hlm./Table, a results/*.json link, a section reference).
(c) JSON scan: negative losses (key contains 'loss', value < -1e-3 USD/h); values that name the base optimum
    (J0, J_star, J_base, J_nominal, base.J, ...) differing from 18,219.95 by more than 0.01 USD/h; any J below
    J* - 0.01 (legitimate only where the workstream adds degrees of freedom, e.g. composition free: reported).
(d) closure fields: keys like residual / closure / imbalance / balance_* / violation / dW in result JSONs, with
    |value| above the tolerance for its kind (energy MW 1e-3, relative 1e-5, kW 1, violation 1e-6).
Exit status 0 = no FAIL in (a), (c), (d); (b) never fails. Writes out/<WS>/check.json.
"""
import sys, os, re, json, math, shutil, argparse, pathlib, time
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import common
from common import REPO, OUT, J_STAR, compare, run_clean, load, dump

# Paths each workstream owns (PLAN.md §2). Results = JSON scanned in (c)/(d); md = write-ups scanned in (b).
OWN = {
    'baseline': dict(results=['model/v10/results/*.json'], md=['model/v10/STATUS.md']),
    'WS1': dict(results=['model/v10/results/ws1'], md=['context/model-1812/WS1.md'], code=['model/v10/ws1_*.py']),
    'WS2a': dict(results=['equipment/10-ff1', 'equipment/11-ff2', 'equipment/12-ff3', 'equipment/tools/ws2a'],
                 md=['context/model-1812/WS2a.md', 'equipment/10-ff1', 'equipment/11-ff2', 'equipment/12-ff3']),
    'WS2b': dict(results=['equipment/13-pr-k1', 'equipment/14-pr-k2', 'equipment/15-lr-k', 'equipment/16-sr-k1',
                          'equipment/17-sr-k2', 'equipment/tools/ws2b'],
                 md=['context/model-1812/WS2b.md', 'equipment/13-pr-k1', 'equipment/14-pr-k2', 'equipment/15-lr-k',
                     'equipment/16-sr-k1', 'equipment/17-sr-k2']),
    'WS2c': dict(results=['equipment/2[0-4]-*', 'equipment/tools/ws2c'], md=['context/model-1812/WS2c.md', 'equipment/2[0-4]-*']),
    'WS2d': dict(results=['equipment/2[5-9]-*', 'equipment/3[01]-*', 'equipment/tools/ws2d'],
                 md=['context/model-1812/WS2d.md', 'equipment/2[5-9]-*', 'equipment/3[01]-*']),
    'WS2e': dict(results=['equipment/4[0-9]-*', 'equipment/5[0-2]-*', 'equipment/tools/ws2e'],
                 md=['context/model-1812/WS2e.md', 'equipment/4[0-9]-*', 'equipment/5[0-2]-*']),
    'WS3': dict(results=['model/v10/results/ws3'], md=['context/model-1812/WS3.md']),
    'WS4': dict(results=['model/v10/results/ws4'], md=['context/model-1812/WS4.md']),
    'WS5': dict(results=['model/emulator'], md=['context/model-1812/WS5.md', 'model/emulator']),
    'WS6': dict(results=['model/v10/results/ws6'], md=['context/model-1812/WS6.md', 'context/model-1812/SEARCH-PROMPTS.md']),
}
# Findings already explained in the repo; reported as 'known', not as FAIL.
KNOWN = {('model/v10/results/volume_case.json', '/tests/I[0]/violation'):
         'mode I with hard suction-volume limits hit the iteration limit; docs/plant.md says feasibility is not shown'}
TOL = dict(loss=1e-3, J=0.01, energy_MW=1e-3, rel=1e-5, kW=1.0, violation=1e-6)


def expand(globs):
    out = []
    for g in globs:
        hits = sorted(REPO.glob(g)) if any(c in g for c in '*?[') else [REPO / g]
        out += [h for h in hits if h.exists()]
    return out


def files(paths, suffix):
    for p in paths:
        if p.is_file() and p.suffix == suffix: yield p
        elif p.is_dir():
            yield from (f for f in sorted(p.rglob(f'*{suffix}')) if '__pycache__' not in f.parts
                        and 'verify' not in f.relative_to(REPO).parts[:3])


# ------------------------------------------------------------------------------------------------ (a) rerun
def rerun(ws, cmds, rtol, atol, keep):
    res = []
    snap = OUT / ws / 'ref'; snap.mkdir(parents=True, exist_ok=True)
    for c in cmds:
        outs = [REPO / o for o in c.get('outputs', [])]
        saved = {}
        for o in outs:
            if o.exists():
                dst = snap / o.relative_to(REPO).as_posix().replace('/', '__')
                shutil.copy2(o, dst); saved[o] = dst
        r = run_clean(c['cmd'], timeout=c.get('timeout', 600), log=OUT / ws / f'rerun_{len(res)}.log')
        cmp = []
        for o in outs:
            if not o.exists():
                cmp.append(dict(file=str(o.relative_to(REPO)), ok=False, note='not written by the command')); continue
            if o not in saved:
                cmp.append(dict(file=str(o.relative_to(REPO)), ok=False, note='no stored reference before the run')); continue
            try:
                if o.suffix != '.json': raise ValueError('not JSON')
                d = compare(load(o), load(saved[o]), rtol=c.get('rtol', rtol), atol=c.get('atol', atol))
            except (ValueError, UnicodeDecodeError):     # JSONDecodeError is a ValueError; md/png compared as bytes
                d = [] if o.read_bytes() == saved[o].read_bytes() else [['bytes', 'differ', '']]
            cmp.append(dict(file=str(o.relative_to(REPO)), ndiff=len(d), first=d[:20], ok=not d))
            if not keep: shutil.copy2(saved[o], o)          # leave the workstream's file as it was
        res.append(dict(cmd=c['cmd'], rc=r['rc'], seconds=r['seconds'], outputs=cmp,
                        ok=r['rc'] == 0 and all(x['ok'] for x in cmp), tail=r['tail'][-600:]))
    return res


# ------------------------------------------------------------------------------------------------ (b) Markdown
NUM = re.compile(r'(?<![\w./#-])[−-]?\d[\d,.\u202f ]*\d(?:\s?(?:%|°C|K|bar|MW|MWe|kW|USD|mol|t/h|kg|m3|m³))?|(?<![\w./#-])\d(?:\.\d+)?\s?(?:%|°C|K|bar|MW|kW)')
SRC = re.compile(r'\[ASUMSI|\[ASSUMPTION|ASUMSI\]|\[[0-9, –-]+\]|\[[A-Z]{1,4}\d{2}\]|\b[A-Z][a-zA-Z&\- ]+(?:et al\.|dkk\.)?,? \(?(?:19|20)\d\d[a-z]?\)?'
                 r'|\bp\.\s?\d|\bpp\.\s?\d|hlm\.|Table|Tabel|Fig\.|§|results?/[\w/.-]+\.json|\.json\b|\bsource\b|\bsumber\b'
                 r'|Terkonfirmasi|computed|dihitung|from (?:the )?(?:model|v10|run)|= ', re.I)
SKIP = re.compile(r'^\s*(#|```|\|[-: |]+\||<!--)')


def scan_md(paths, limit=400):
    hits = []
    for f in files(paths, '.md'):
        code = False
        for i, line in enumerate(f.read_text(errors='replace').splitlines(), 1):
            if line.strip().startswith('```'): code = not code; continue
            if code or SKIP.match(line): continue
            text = re.sub(r'`[^`]*`|\([^)]*\.(?:md|json|py|png|pdf)[^)]*\)|https?://\S+|\b(?:19|20)\d\d-\d\d-\d\d\b|\b\d{1,2} (?:Dec|Nov|Oct|Des|Okt)\w* \d{4}\b', ' ', line)
            text = re.sub(r'\b(?:S|WS|D|R|M|C|A|B|step|langkah|no\.?|No|item|rule|LESSONS)\s?\d+\w*', ' ', text)
            nums = [m.group(0).strip() for m in NUM.finditer(text)]
            nums = [n for n in nums if not re.fullmatch(r'\d', n)]
            if nums and not SRC.search(line):
                hits.append(dict(file=str(f.relative_to(REPO)), line=i, numbers=nums[:6], text=line.strip()[:160]))
            if len(hits) >= limit: return hits
    return hits


# ------------------------------------------------------------------------------------------------ (c) and (d) JSON
BASEKEY = re.compile(r'^(J0|J_?star|Jstar|J_base|base_J|J_nom(inal)?|J_ref|J_fixed|J_mode_?I)$', re.I)
CLOSE = re.compile(r'^(residual\w*|\w*_residual\w*|closure\w*|\w*imbalance\w*|violation|max_violation|dW|dW_kW|W_diff_MW'
                   r'|mol_res\w*|comp_res\w*|energy_res\w*|mass_res\w*)$', re.I)


def scan_json(paths, max_files=4000):
    neg, base, below, clos, bad_json = [], [], [], [], []
    n = 0
    for f in files(paths, '.json'):
        n += 1
        if n > max_files: break
        try: d = load(f)
        except Exception as e:
            bad_json.append([str(f.relative_to(REPO)), str(e)[:80]]); continue
        rel = str(f.relative_to(REPO))

        def walk(x, path):
            if isinstance(x, dict):
                for k, v in x.items():
                    p = f'{path}/{k}'
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v):
                        kl = str(k).lower()
                        if 'loss' in kl and v < -TOL['loss']: neg.append([rel, p, v])
                        if BASEKEY.match(str(k)) and abs(v - J_STAR) > TOL['J'] and 1e4 < v < 3e4: base.append([rel, p, v, v - J_STAR])
                        if str(k) == 'J' and 1.7e4 < v < J_STAR - TOL['J']: below.append([rel, p, v, v - J_STAR])
                        if CLOSE.search(str(k)):
                            lim = (TOL['violation'] if 'viol' in kl else TOL['kW'] if 'kw' in kl else
                                   TOL['rel'] if ('rel' in kl or kl.startswith(('mol_res', 'comp_res'))) else TOL['energy_MW'])
                            clos.append([rel, p, v, lim, abs(v) <= lim or (rel, p) in KNOWN] + ([KNOWN[(rel, p)]] if (rel, p) in KNOWN else []))
                    walk(v, p)
            elif isinstance(x, list):
                for i, v in enumerate(x[:5000]): walk(v, f'{path}[{i}]')
        walk(d, '')
    return dict(files=n, negative_loss=neg, base_J_mismatch=base, J_below_Jstar=below,
                closure_fields=clos, closure_fail=[c for c in clos if not c[4]], unreadable=bad_json)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ws'); ap.add_argument('--rerun', action='store_true')
    ap.add_argument('--cmd', action='append', default=[]); ap.add_argument('--out', action='append', default=[])
    ap.add_argument('--paths', nargs='*'); ap.add_argument('--md', nargs='*')
    ap.add_argument('--rtol', type=float, default=1e-6); ap.add_argument('--atol', type=float, default=1e-8)
    ap.add_argument('--keep', action='store_true'); ap.add_argument('--no-md', action='store_true')
    a = ap.parse_args()
    own = OWN.get(a.ws, dict(results=[], md=[]))
    rpaths = expand(a.paths if a.paths is not None else own['results'])
    mpaths = expand(a.md if a.md is not None else own['md'])
    (OUT / a.ws).mkdir(parents=True, exist_ok=True)
    rep = dict(ws=a.ws, time=time.strftime('%Y-%m-%d %H:%M:%S'), results_paths=[str(p.relative_to(REPO)) for p in rpaths],
               md_paths=[str(p.relative_to(REPO)) for p in mpaths], tol=TOL)
    cmds = [dict(cmd=c, outputs=a.out) for c in a.cmd]
    reg = pathlib.Path(__file__).with_name('ws_commands.json')
    if a.rerun and not cmds and reg.exists():
        cmds = load(reg).get(a.ws, [])
    if cmds:
        rep['rerun'] = rerun(a.ws, cmds, a.rtol, a.atol, a.keep)
    elif a.rerun:
        rep['rerun'] = 'no command listed (verify/ws_commands.json or --cmd)'
    rep['json'] = scan_json(rpaths)
    if not a.no_md:
        rep['markdown_unsourced'] = scan_md(mpaths)
    j = rep['json']
    fails = []
    if isinstance(rep.get('rerun'), list): fails += [r['cmd'] for r in rep['rerun'] if not r['ok']]
    fails += [f'negative loss {x}' for x in j['negative_loss']]
    fails += [f'base J differs {x}' for x in j['base_J_mismatch']]
    fails += [f'closure {x}' for x in j['closure_fail']]
    rep['fail'] = fails
    rep['verdict'] = 'PASS' if not fails else 'FAIL'
    f = dump(f'{a.ws}/check.json', rep)
    print(f"{a.ws}: {len(rpaths)} result paths, {j['files']} JSON files, {len(mpaths)} Markdown paths")
    if isinstance(rep.get('rerun'), list):
        for r in rep['rerun']:
            print(f"  rerun {'ok  ' if r['ok'] else 'FAIL'} rc={r['rc']} {r['seconds']} s  {r['cmd']}")
            for o in r['outputs']: print(f"      {o['file']}: {'same' if o['ok'] else o.get('note') or str(o.get('ndiff')) + ' differences, e.g. ' + str(o.get('first', [])[:3])}")
    print(f"  negative losses: {len(j['negative_loss'])}   base-J mismatches: {len(j['base_J_mismatch'])}   "
          f"J below J*: {len(j['J_below_Jstar'])} (review)   closure fields: {len(j['closure_fields'])}, failing {len(j['closure_fail'])}")
    for k in ('negative_loss', 'base_J_mismatch', 'J_below_Jstar', 'closure_fail'):
        for x in j[k][:8]: print(f'    {k}: {x}')
    if not a.no_md:
        print(f"  Markdown lines with numbers and no source marker (heuristic): {len(rep['markdown_unsourced'])}")
        for x in rep['markdown_unsourced'][:12]: print(f"    {x['file']}:{x['line']}  {x['numbers']}  | {x['text'][:90]}")
    print(rep['verdict'], '->', f.relative_to(REPO))
    sys.exit(0 if not fails else 1)


if __name__ == '__main__':
    main()
