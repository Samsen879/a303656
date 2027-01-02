"""Here: python3 -I -B -S code/radialjump.py | cmp - code/receipts/radialjump.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radialhaar import fk,T,norm
from radialgrid import hi
B=F('2.068024882948566')
DEN=2**102
LIMIT=2**24
QS=(28,32,40)
def jump():
    first=[0]*3;second=[0]*3
    ps=fk.primes_upto(LIMIT)[1:]
    for l in ps:
        a,b=(4,3) if l<=31 else (2,1)
        n=a*((l+1)*b-a)
        d=b*(b*(l-1)**2+a*(3*l-1))
        if l<1024:assert F(n,d)==T(l,1,0)/norm(l)
        assert l*n<=2*d
        w=l
        for k,z in enumerate(QS):
            while w*l<=1<<z:w*=l
            assert w<=1<<z<w*l
            first[k]+=(DEN*n-1)//(d*w)+1
            second[k]+=(DEN*n-1)//(d*w*w)+1
    print('primes excl 2',len(ps),'limit',LIMIT,'scale',DEN)
    print('log2 Q, first and second finite upper, ceil total x1e24, ceil norm x1e15')
    out={}
    for z,s,t in zip(QS,first,second):
        x=F(s,DEN)+F(2,LIMIT)
        y=F(t,DEN)+F(1,LIMIT**2)
        val=B*(x*x+y)
        out[z]=ceil(hi(val)*10**15)
        print(z,s,t,ceil(val*10**24),out[z])
    return out
def main():
    bound=jump()
    print('s log2 Q j0 h A x1e18 t x1e15 jump x1e15. norm ceil x1e15 for 0 .01 .02 .04')
    src=Path('code/receipts/radiallead_price.txt').read_text().splitlines()
    count=0
    for row in src:
        v=row.split()
        if v[:1]!=['sample'] or v[4] not in ('1','2') or v[5]!='0':continue
        s,z,j,h,flag,a,b,t=map(int,v[1:9])
        assert flag==b==0 and (z,j)in ((28,160),(32,192),(40,0))
        x=F(t+bound[z],10**15)
        prices=[ceil(hi(F(a,10**18)+(x+F(n,100))**2)*10**15) for n in (0,1,2,4)]
        print(s,z,j,h,a,t,bound[z],*prices)
        count+=1
    assert count==18
    print('PASS')
if __name__=='__main__':main()
