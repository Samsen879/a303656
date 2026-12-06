from pathlib import Path
from runpy import run_path
here=Path(__file__).resolve().parent
s=run_path(str(here/'derive_descent.py'))
q=run_path(str(here/'check.py'))
assert (s['C'],s['T'],s['A'],s['B'],s['d']//s['w'],s['N'])==(q['C'],q['T'],q['A'],q['B'],q['L'],q['N'])
print('PASS: independent derivation binds every certified factor/support character to actual frozen quartic')
