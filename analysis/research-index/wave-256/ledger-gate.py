from runpy import run_path
from pathlib import Path
from fractions import Fraction as F
v=run_path(str(Path(__file__).with_name('s75-ledger.py')))
assert v['phi']<F(1,16)
assert v['need']-F(47,10**17)>F(39,10**20)
print('Independent retained-norm gate and strict shortfall >3.90e-19')
