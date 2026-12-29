"""Here: python3 -I -B -S code/paidfront.py 12 late 11 | cmp - code/receipts/paidfront12_late_11.txt"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path
import io,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import paidmix as mix,paidcheck as check
from lateflat import audit as old
from sievepin import audit,root
import grantcheck
def high(choice):
    late=root/'lateflat256.txt'
    assert choice in ('late','pin','sieve','alt','cut')
    if choice=='late':return old(256,768,48,late)
    sheets=[]
    if choice in ('sieve','alt','cut'):sheets.append(root/'sievepin48.txt')
    if choice in ('alt','cut'):sheets.append(root/'sievealt48.txt')
    if choice=='cut':sheets.extend((root/'cut48.txt',root/'cutsieve48.txt'))
    return audit(48,late,root/'qpin48.txt',sheets)
def prices(sig,active,checking):
    if not active:return None
    name='-'.join(map(str,active))
    with redirect_stdout(io.StringIO()):grantcheck.verify(sig,active)
    rows=(root/f'grantfront{sig}_{name}.txt').read_text().splitlines()
    if checking:
        data=[]
        for c in range(4):
            v=[int(r.split()[c+3]) for r in rows[1:36]]
            assert sum(v)==int(rows[-1].split()[c+1])
            data.append([F(x,10**21)for x in v])
        return data
    parts=[list(map(int,line.split())) for line in rows[1:36]]
    assert [k[0] for k in parts]==list(range(35))
    return [[F(x,10**21)for x in col] for col in list(zip(*parts))[3:]]
def main(sig,which,active,path):
    fee=high(which)
    data=prices(sig,active,path is not None)
    if path:
        headers=[r for r in Path(path).read_text().splitlines() if r.startswith('sig mode')]
        assert [int(v.split()[4]) for v in headers]==list(range(4))
        check.verify(sig,path,fee,data)
    else:
        for mode in range(4):mix.solve(sig,mode,fee,early=data)
if __name__=='__main__':
    a=sys.argv[1:];p=None
    if '--' in a:
        q,p=a[-2:];assert q=='--'
        a=a[:-2]
    main(int(a[0]),a[1],list(map(int,a[2:])),p)
