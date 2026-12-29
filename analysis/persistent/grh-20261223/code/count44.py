"""Here: bash code/count44.sh"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pi4 import calc,read
rows,s=calc('.work/count44',[k<<31 for k in range(4608,6145,128)])
assert s.splitlines()[0]==Path('code/receipts/pi44.csv').read_text().splitlines()[-1]
assert all(v[1]<w[1] and v[2]<w[2] for v,w in zip(rows,rows[1:]))
Path('.work/count44.csv').write_text(s)
print('inert above 10^7',rows[-1][0],rows[-1][2]-read()[10**7])
