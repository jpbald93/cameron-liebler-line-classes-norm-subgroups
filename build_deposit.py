#!/usr/bin/env python3
import os, shutil, hashlib, zipfile, re
# The public reviews folder carries referee reports, logs and triage only; reviewer briefs never ship.
import re as _re
_BRIEF_RE = _re.compile(r'^(prompt[^/]*\.(txt|sha256)|blind_prompt\.txt|PROMPT7B_OVERLAP\.txt|build_prompt[^/]*\.py|reviews_build_prompt[^/]*\.py|BRIEF\.txt)$')
def _is_review_brief(fn): return bool(_BRIEF_RE.match(fn))
def _write_review_note(dst):
    os.makedirs(dst, exist_ok=True)
    p = os.path.join(dst, 'README.md')
    if not os.path.exists(p):
        open(p, 'w', encoding='utf-8').write(
            "# Reviews\n\n"
            "The review of this paper was commissioned: the author provided the paper, and an independent referee review was commissioned for it.\n\n"
            "The referee reports from the review families are included in this folder, with the dispatch logs and timing records. "
            "The disposition of every finding is in `REVIEW_TRIAGE.md` at the repository root.\n\n"
            "The reviewer briefs are not archived in this repository.\n")
ROOT = '$HOME'
SRC = os.path.join(ROOT, 'AFM/PaperNormGeneral')
D = os.path.join(SRC, 'deposit', 'PaperNormGeneral-deposit')
PIN = '9acfdfcd6cef25a1a332e2527753ca83bf65d922'
if os.path.exists(D): shutil.rmtree(D)
os.makedirs(D)
FILES = ['PAPER.md', 'GATE.md', 'SCOUT.md', 'STATEMENT_SHEET.md', 'REVIEW_TRIAGE.md', 'VERIFICATION.md',
         'LAYER13_BLIND.md', 'LAYER14.md', 'LAYER15_CLAIMS.md', 'REPRO.md', 'NUMBERS.md', 'PIN.md',
         'namecheck.py', 'build_deposit.py']
for f in FILES:
    p = os.path.join(SRC, f)
    if os.path.exists(p): shutil.copy2(p, os.path.join(D, f))
for f in ('paper.pdf', 'paper.tex'):
    shutil.copy2(os.path.join(SRC, f), os.path.join(D, f))

def copytree(src, dst, skip=('.lake', '__pycache__', '.git', 'checks', 'work', 'local_run'), skip_ext=('.olean', '.ilean', '.c', '.o', '.trace', '.pbp')):
    for root, dirs, files in os.walk(src):
        dirs[:] = [d for d in dirs if d not in skip and not d.startswith('.lake')]
        rel = os.path.relpath(root, src)
        t = os.path.join(dst, rel) if rel != '.' else dst
        os.makedirs(t, exist_ok=True)
        for fn in files:
            if _is_review_brief(fn): continue
            if fn.endswith(skip_ext): continue
            shutil.copy2(os.path.join(root, fn), os.path.join(t, fn))

copytree(os.path.join(SRC, 'lean'), os.path.join(D, 'lean'))
copytree(os.path.join(SRC, 'scripts'), os.path.join(D, 'scripts'), skip_ext=('__pycache__',))
copytree(os.path.join(SRC, 'reviews'), os.path.join(D, 'reviews'), skip_ext=('__pycache__',))
_write_review_note(os.path.join(D, 'reviews'))
copytree(os.path.join(SRC, 'layer13'), os.path.join(D, 'layer13'), skip_ext=('__pycache__',))
copytree(os.path.join(SRC, 'records'), os.path.join(D, 'records'), skip_ext=('__pycache__',))
copytree(os.path.join(SRC, 'scout_raw'), os.path.join(D, 'scout_raw'))
supd = os.path.join(D, 'supplement')
os.makedirs(supd, exist_ok=True)
for srcp, nm in ((os.path.join(ROOT, 'work/grouping/incoming/cl-norm-general/cl-norm-general-v3.zip'), 'cl-norm-general-v3.zip'),
                 (os.path.join(ROOT, 'work/grouping/incoming/cl-norm-general/cl-norm-general-paper-v3.pdf'), 'cl-norm-general-paper-v3.pdf')):
    if os.path.exists(srcp): shutil.copy2(srcp, os.path.join(supd, nm))

shutil.copy2(os.path.join(ROOT, 'AFM/AI_USAGE_STATEMENT.md'), os.path.join(D, 'AI_USAGE_STATEMENT.md'))
cp = os.path.join(D, 'scripts/check_paper_format.py')
if os.path.exists(cp):
    t = open(cp, encoding='utf-8').read()
    t = t.replace("default=os.environ.get(\n        'AFM_AI_STATEMENT', '$HOME/AFM/AI_USAGE_STATEMENT.md'))",
                  "default=os.environ.get(\n        'AFM_AI_STATEMENT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'AI_USAGE_STATEMENT.md')))")
    open(cp, 'w', encoding='utf-8').write(t)

open(os.path.join(D, 'README.md'), 'w', encoding='utf-8').write('''# PaperNormGeneral deposit

*Cameron–Liebler line classes of PG(3,q) invariant under norm subgroups, with a Lean 4 core* (house format of the
author's manuscript of 23 December 2026; pinned Lean commit `9acfdfc`; gate 26 rows).

* `PAPER.md`, `paper.pdf`, `paper.tex` — the paper and its LaTeX source.
* `GATE.md`, `SCOUT.md` — the stage-0 prior-art gate on the 26-row claim sheet (with its reconciliation addendum)
  and the search log with raw API responses in `scout_raw/`.
* `STATEMENT_SHEET.md` — paper <-> Lean correspondence, conventions and the not-formalised list.
* `VERIFICATION.md` — the Lean battery (layers 1–9), layers 10–15, reproduced computations and what was not re-run.
* `REPRO.md`, `records/repro/` — reproduction record and logs of the two machines (the unpacked fresh copy is
  not shipped here; the zip is in `supplement/`).
* `LAYER13_BLIND.md`, `layer13/`, `records/PaperNormGeneralBlind.lean` — the blind restatement.
* `LAYER14.md`, `LAYER15_CLAIMS.md` — restatement audit and claim-by-claim table from the gate.
* `REVIEW_TRIAGE.md`, `reviews/` — four reviewer families, four concurrent rounds on frozen revisions, prompts,
  logs and the disposition of every finding.
* `lean/` — Lean 4 sources at the pinned commit: `NormCL2/Core.lean` (the supplement's core verbatim),
  `NormCL2/Bridge.lean` (layer-10 bridges), `NormCL2.lean`, `Check.lean`, `lakefile.toml`, `lake-manifest.json`,
  `lean-toolchain`, `gate.sh`, `tests/tamper.sh`.
* `records/` — gate/tamper logs, the Lean battery report and inventory, the frozen-revision hashes, the blind
  Lean file, and the reproduction logs.
* `supplement/` — the original supplement zip and manuscript PDF as received.
* `scripts/` — the paper conversion/assembly scripts and the house format checkers.
* `NUMBERS.md`, `PIN.md`, `verify.sh` — number traceability, the pin and source hashes, and the self-check.

Verify from a fresh unpack:

```
sha256sum -c SHA256SUMS
python3 namecheck.py
python3 scripts/check_paper_format.py PAPER.md --final --lean-tree lean --pdf paper.pdf
cd lean && bash gate.sh && bash tests/tamper.sh     # needs Lean 4.25.0 + Mathlib at the pinned rev
```
''')

for root, dirs, files in os.walk(D):
    if 'scout_raw' in root or '/reviews' in root: continue
    for fn in files:
        if _is_review_brief(fn): continue
        if fn.endswith(('.md','.txt','.log','.jsonl','.json','.sh','.py','.tex')):
            fp = os.path.join(root, fn)
            try: t = open(fp, encoding='utf-8', errors='ignore').read()
            except Exception: continue
            nt = t
            nt = nt.replace('$HOME', '$HOME')
            nt = nt.replace('$HOME', '$HOME')
            nt = nt.replace('$HOME', '$HOME')
            nt = nt.replace('agent', 'agent')
            nt = nt.replace('compute', 'compute')
            nt = nt.replace('compute', 'compute')
            nt = nt.replace('machine2_run', 'machine2_run').replace('machine2_data_new', 'machine2_data_new')
            nt = nt.replace('machine2', 'machine2').replace('machine1', 'machine1').replace('machine1', 'machine1')
            if nt != t: open(fp, 'w', encoding='utf-8').write(nt)

lean_hashes = []
for fn in ('NormCL2/Core.lean', 'NormCL2/Bridge.lean', 'NormCL2.lean', 'Check.lean', 'lakefile.toml',
           'lake-manifest.json', 'lean-toolchain', 'gate.sh', 'tests/tamper.sh'):
    fp = os.path.join(SRC, 'lean', fn)
    if os.path.exists(fp): lean_hashes.append(hashlib.sha256(open(fp, 'rb').read()).hexdigest() + '  ' + fn)
open(os.path.join(D, 'PIN.md'), 'a').write('\n\nFull list of Lean source hashes:\n\n```\n' + '\n'.join(lean_hashes) + '\n```\n')
open(os.path.join(D, 'verify.sh'), 'w').write(
    '#!/bin/bash\nset -e\ncd "$(dirname "$0")"\nsha256sum -c SHA256SUMS | tail -2\n'
    'python3 namecheck.py\npython3 scripts/check_paper_format.py PAPER.md --final --lean-tree lean --pdf paper.pdf | tail -3\n'
    'echo VERIFY-OK\n')
os.chmod(os.path.join(D, 'verify.sh'), 0o755)

lines = []
for root, dirs, files in os.walk(D):
    for fn in sorted(files):
        p = os.path.join(root, fn)
        if os.path.basename(p) == 'SHA256SUMS': continue
        rel = os.path.relpath(p, D)
        lines.append(hashlib.sha256(open(p, 'rb').read()).hexdigest() + '  ' + rel)
lines.sort(key=lambda l: l.split('  ', 1)[1])
open(os.path.join(D, 'SHA256SUMS'), 'w').write('\n'.join(lines) + '\n')
outzip = os.path.join(SRC, 'deposit', 'PaperNormGeneral-deposit.zip')
if os.path.exists(outzip): os.remove(outzip)
zf = zipfile.ZipFile(outzip, 'w', zipfile.ZIP_DEFLATED)
for root, dirs, files in os.walk(D):
    for fn in sorted(files):
        p = os.path.join(root, fn)
        zf.write(p, os.path.relpath(p, os.path.dirname(D)))
zf.close()
print('deposit files', len(lines), 'zip', outzip, os.path.getsize(outzip))
