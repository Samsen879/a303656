"""Here: python3 -I -B -S code/joint.py code/receipts/marks_55_8_401.txt code/receipts/marks_54_10_401.txt"""
from pathlib import Path
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstmean import report
from marksum import funds,root
nu=report(root/'firstmean_255255_12_30000000_16.csv')
assert nu<=F('.013218385025235')
for p in sys.argv[1:]:funds(p,nu)
