"""Here: bash code/ownmany.sh 6 0 5 trial && python3 -I -B -S code/owntrial.py"""
from pathlib import Path
import sys
from math import ceil
from fractions import Fraction as F
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ownmany import keys,Z,pw,J
def compare():
    a=Path('.work/owntrial_6_0_5.txt').read_text().splitlines()
    b=Path('.work/ownhat_226_6_0_18_1_30_54_76.txt').read_bytes()
    assert sha256(b).hexdigest()=='836f9d4d7dcbc640d8ec1b96687a5f5a6687b680663df98cfdd455fddc304cf5'
    assert a[1].split()[-3:]==['30','54','76']
    err=[]
    for k,u,v in zip(keys,a[2:],b.decode('ascii').splitlines()[1:],strict=True):
        r,w,*p=u.split();s,*q=v.split()
        assert int(r)==k==int(s) and w=='1'*24
        for x,y in zip(p[:6],q[:6],strict=True):
            h=ceil(Z*F(float.fromhex(y)))
            err.append(abs(F(int(x),h)-1))
    assert max(err)<F(1,10**8)
    print(a[1])
    print('cells',len(err),'unequal',sum(e>0 for e in err),
          'relative diff x1e15 up',ceil(max(err)*10**15))
    for j in J:
        m=pw(2*(256-j),39)
        assert m**39>=1<<(2*(256-j))
        seen=set()
        for s in range(5,10):
            for k in keys:
                for l in range(6):
                    z=(j-1-s)*8-2*l-k-1
                    assert 0<z<8*j
                    seen.add(z)
        for z in sorted(seen):
            assert (m*pw(-2*(z+8*(256-j)),8*39))**312 >= F(1,1<<(2*z))
    print('all gate positions, multipliers and unrounded binary powers PASS')
if __name__=='__main__':compare()
