"""From here: bash code/end43.sh"""
from pathlib import Path
from math import prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ramcheck import sample,fk
from pi4 import calc,read
def check_bounds():
    p=fk.primes_upto(60)[1:]
    lim=(1<<42)//5
    assert prod(p[:11])<(1<<42)<prod(p[:12])
    assert prod(p[:11])>lim and lim<1<<40
    def rec(i,m,x,t):
        best=(t,x)
        for e in range(1,m+1):
            x*=p[i]
            if x>lim:break
            best=max(best,rec(i+1,e,x,t*(e+1)))
        return best
    b=rec(0,42,1,1)
    assert b[0]==2048
    print('odd divisors upper, witness',*b,'PASS')
def pi():
    rows,s=calc('.work/pi43',[n<<31 for n in range(2048,4097,256)])
    assert s.splitlines()[0]==Path('code/receipts/pi4.csv').read_text().splitlines()[-1]
    assert all(a[1]<b[1] and a[2]<b[2] for a,b in zip(rows,rows[1:]))
    Path('.work/pi43.csv').write_text(s)
    print('target inert',rows[-1][0],rows[-1][2]-read()[10**7])
if __name__=='__main__':
    check_bounds()
    for i in (2047,2559,3071,3583,4094):sample(i)
    pi()
