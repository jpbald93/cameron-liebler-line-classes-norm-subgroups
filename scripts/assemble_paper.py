#!/usr/bin/env python3
"""Assemble AFM/PaperNormGeneral/PAPER.md from the converted body (scripts/tex2house.py output),
the house additions (s1_3, s8, s9gate) and the author's reference list."""
import json, re, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, '..')
PAPERD = os.environ.get('NORMG_PAPER_DIR', '$HOME/work/normgeneral/paper')
body = open(os.path.join(PAPERD, 'body.md'), encoding='utf-8').read()
meta = json.load(open(os.path.join(PAPERD, 'body.md.meta.json'), encoding='utf-8'))
import os as _os
_abp = os.path.join(PAPERD, 'abstract.md')
abstract = open(_abp, encoding='utf-8').read().strip() if _os.path.exists(_abp) else meta['abstract']
body = body.replace('for the review of this draft', 'for the review of this paper')
# --- table header leftovers from the author's tabular column specs ---
body = body.replace('| p{2.6cm}p{7.2cm}}\n', '')
body = body.replace('\n$q$ | $N_0$:', '\n| $q$ | $N_0$:')
body = body.replace('\n| }\n', '\n')
body = body.replace('\n$q$ | $x$ | base classes', '\n| $q$ | $x$ | base classes')
body = body.replace('That is (1), by Fourier inversion.', 'That is the displayed equation of Theorem 1.1, by Fourier inversion.')
body = body.replace('the families of Bruen–Drudge, its derivations', 'the families of Bruen–Drudge [BD99], its derivations')
body = body.replace('\\mathrm{PG}aL', '\\mathrm{P}\\Gamma\\mathrm{L}')
body = re.sub(r'\\S(?=[0-9(\\])', '§', body)
body = body.replace('for the review of this draft', 'for the review of this paper')
# --- table header leftovers from the author's tabular column specs ---
body = body.replace('| p{2.6cm}p{7.2cm}}\n', '')
body = body.replace('\n$q$ | $N_0$:', '\n| $q$ | $N_0$:')
body = body.replace('\n| }\n', '\n')
body = body.replace('\n$q$ | $x$ | base classes', '\n| $q$ | $x$ | base classes')
body = body.replace('That is (1), by Fourier inversion.', 'That is the displayed equation of Theorem 1.1, by Fourier inversion.')
body = body.replace('the families of Bruen–Drudge, its derivations', 'the families of Bruen–Drudge [BD99], its derivations')
body = body.replace('\\mathrm{PG}aL', '\\mathrm{P}\\Gamma\\mathrm{L}').replace('\\mathrm{P\\Gamma L}', '\\mathrm{P}\\Gamma\\mathrm{L}')

def emph_to_md(t):
    out = []; i = 0
    while True:
        j = t.find('\\emph{', i)
        if j < 0: out.append(t[i:]); break
        out.append(t[i:j]); k = j + 6; depth = 1
        while k < len(t) and depth:
            if t[k] == '{': depth += 1
            elif t[k] == '}': depth -= 1
            k += 1
        out.append('*' + t[j+6:k-1] + '*'); i = k
    return ''.join(out)

body = body.replace('\\begin{sloppypar}\n', '').replace('\\end{sloppypar}\n', '')
body = body.replace('**Theorem 1.1 (reduction).** \\sloppy ', '**Theorem 1.1 (reduction).** ')
body = body.replace(' \\sloppy', '')

# --- 1.3 / 1.4 replace the author's Verification paragraph ---
i = body.index('### 1.3 Verification'); j = body.index('## 2. The line sums')
s13 = open(os.path.join(PAPERD, 's1_3.md'), encoding='utf-8').read().strip() + '\n\n'
body = body[:i] + s13 + body[j:]

# --- Section 8 replaced by Formalisation and verification ---
i = body.index('## 8. Formalisation'); j = body.index('## 9. Related work')
s8 = open(os.path.join(PAPERD, 's8.md'), encoding='utf-8').read().strip() + '\n\n'
body = body[:i] + s8 + body[j:]

# --- Section 9 heading + gate paragraph ---
body = body.replace('## 9. Related work\n', '## 9. Related work and prior art\n', 1)
i = body.index('## 10. Further work')
gate = open(os.path.join(PAPERD, 's9gate.md'), encoding='utf-8').read().strip() + '\n\n'
body = body[:i] + gate + body[i:]
body = body.replace('## 10. Further work', '## 10. Limits and further work', 1)

# --- Section 11: canonical AI paragraph ---
i = body.index('## 11. Use of AI')
body = body[:i] + ('## 11. Acknowledgements and use of AI\n\n'
    'A large-language-model AI assistant was used to write the Lean proofs and the Python checking scripts, to run the prior-art searches, the numerical checks and the verification battery, and to draft this paper. The research idea, the choice of problem and the direction of the work were the author\u2019s, and the assistant worked under the author\u2019s direction throughout. The author reviewed the paper, checked each numbered statement against its informal counterpart by hand, and takes responsibility for all content. Every formalised statement is checked by the Lean kernel; where a numbered result has no Lean formalisation, the paper says so in its verification section.\n')

# --- References ---
refs = []
for k, v in sorted(meta['refs'].items()):
    if k == 'B26a': continue
    t = emph_to_md(v.strip())
    t = re.sub(r"\\'Ec", 'Éc', t); t = re.sub(r"\\'e", 'é', t); t = re.sub(r"\\'E", 'É', t)
    t = t.replace('--', '–')
    t = re.sub(r'\s+', ' ', t).strip()
    t = t.replace('preprint, Draft v2 (2026)', 'preprint, 2026').replace('preprint, Draft v4 (2026)', 'preprint, 2026')
    t = t.replace('arXiv:2411.16288v2', 'arXiv:2411.16288')
    t = t.replace('OR-Tools v9.15', 'OR-Tools')
    t = t.replace('\\url{https://developers.google.com/optimization}', 'https://developers.google.com/optimization')
    t = t.replace('with a Lean 4 core the Smith group', 'with a Lean 4 core: the Smith group')
    refs.append(f'* {t} [{k}]')
refs = '\n'.join(refs)

title = ('# Cameron–Liebler line classes of PG(3,q) invariant under norm subgroups, '
         'with a Lean 4 core')
block = ("*Final version, 2026-12-23. House format of the author's manuscript of 23 December 2026. "
         "Prior-art gate, supplement reproduction (fresh unpack, checksums, scripts re-run on two machines, an "
         "independent re-implementation), Lean battery (layers 1\u20139), definition bridges (layer 10), name and line "
         "anchors (layer 11), independent full-remit review (layer 12), blind restatement (layer 13), restatement "
         "audit (layer 14) and claim table (layer 15) applied. The Lean core is pinned at commit "
         "`9acfdfcd6cef25a1a332e2527753ca83bf65d922`; the deposit is pinned by its SHA256SUMS.*")
abstract = re.sub(r'\s+', ' ', abstract).strip()
# light LaTeX cleanups for the abstract (pandoc-friendly)
abstract = emph_to_md(abstract)
abstract = abstract.replace('--', '–')
out = f"{title}\n\n{block}\n\n## Abstract\n\n{abstract}\n\n{body.strip()}\n\n## References\n\n{refs}\n"
outpath = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE, 'PAPER.md')
open(outpath, 'w', encoding='utf-8').write(out)
print('wrote', outpath, len(out), 'chars; abstract', len(abstract.replace('$','').split()), 'words')
