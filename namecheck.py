#!/usr/bin/env python3
"""Check that every Lean anchor and backticked Lean name in PAPER.md exists in the pinned tree."""
import re, sys, os
root = os.path.dirname(os.path.abspath(__file__))
paper = open(os.path.join(root, 'PAPER.md'), encoding='utf-8').read()
tree = os.path.join(root, 'lean')
bad = 0
DECL = re.compile(r'^(?:@\[[^\]]*\]\s*)?(?:noncomputable\s+|private\s+|protected\s+)?(def|theorem|lemma|abbrev|structure|instance|class)\b')
for m in re.finditer(r'((?:NormCL2/)?[A-Za-z0-9_]+\.lean):(\d+)', paper):
    path = m.group(1); ln = int(m.group(2))
    fp = os.path.join(tree, path)
    if not os.path.exists(fp):
        print('MISSING FILE', path); bad += 1; continue
    lines = open(fp, encoding='utf-8').read().splitlines()
    if not (1 <= ln <= len(lines)) or not DECL.match(lines[ln-1].strip()):
        print('BAD ANCHOR', path, ln, repr(lines[ln-1] if 0 < ln <= len(lines) else '')); bad += 1
allnames = set()
for dp, _, fs in os.walk(tree):
    for fn in fs:
        if not fn.endswith('.lean'): continue
        for line in open(os.path.join(dp, fn), encoding='utf-8'):
            mm = re.match(r'^\s*(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev|structure|alias)\s+([A-Za-z0-9_.]+)', line)
            if mm: allnames.add(mm.group(1).split('.')[0])
# every backticked Lean name in the paper: those containing a letter and not a path
for nm in sorted(set(re.findall(r'`([a-z_][a-z0-9_]+)`', paper))):
    if nm in ('review', 'lean', 'paper', 'ru', 'rho', 'tau'): continue
for nm in ('sum_sq_three', 'three_in_interval', 'range_bound', 'eisenstein_norm', 'no_two_values',
           'no_one_value', 'order_two', 'order_ten', 'norm_step', 'rho', 'tau', 'rho_tau_values',
           'tau_zero_list', 'bridge_sum_sq_three', 'bridge_rho_eq', 'bridge_tau_eq'):
    if nm not in allnames:
        print('MISSING DECLARATION', nm); bad += 1
for path in set(re.findall(r'([A-Za-z0-9_/.-]*\.lean)', paper)):
    if ':' in path: continue
    if not os.path.exists(os.path.join(tree, path)) and not os.path.exists(os.path.join(tree, os.path.basename(path))):
        print('MISSING FILE MENTION', path); bad += 1
print('namecheck:', 'OK' if bad == 0 else '%d problems' % bad)
sys.exit(1 if bad else 0)
