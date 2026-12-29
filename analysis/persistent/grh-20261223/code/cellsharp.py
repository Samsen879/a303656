"""Here: python3 -I -B -S code/cellsharp.py 4096 | cmp - code/receipts/cellsharp_4096.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cellbudget import cap,upper2,S,R,read,H,fk
SF=1<<88
def far():
    prices=[]
    for j,row in enumerate((R/'cellfar_32.txt').read_text().splitlines(),16):
        k,c,x,y,l,h,r,t=map(int,row.split())
        assert j==k and 0<x<=y and 0<l<=h and SF<r<=t<32*SF
        prices.append((c,F(y,SF),F(h,SF),F(t,SF)))
    assert len(prices)==16 and sum(w[0] for w in prices)+6542==203280221
    return prices
def bill(j,z,second=True):
    t=F()
    for i,w in enumerate(z):
        a,b=cap(j,i)
        v=upper2(a)
        if second:v=max(v,min(1,upper2(b)))
        t+=w*v
    return t/S
def sharp(b,second=True):
    z,w=read(16,b);W=F(sum(w),S);assert W<30
    q=[F(0)]+[bill(j,z[j],second) for j in range(1,16)]
    for j,(c,x,y,t) in enumerate(far(),16):
        assert j==len(q)
        sat=F((j+1)**2,36)
        assert upper2(cap(j,16)[0])==sat and sat>=1
        q.append(x*bill(j,w,second)+y*W*sat)
    W*=t
    for j in range(32,41):
        W*=F(j,j-4)
        v=W*F((j+1)**2,36)*F(2,j<<j)
        if j==40:v*=F(8,3)
        q.append(v)
    assert F(34**2,2*33*29)<F(5,8)
    return q
def check():
    # Form the bracket by multiplication with the exact local numerator,
    # keeping a finer independent directed grid. Compare both limits.
    T=1<<112
    ps=fk.primes_upto((1<<19)-1)
    lo=hi=T
    rows=(R/'cellfar_32.txt').read_text().splitlines()
    def up(x,d):return -(-x//d)
    for j in range(16,19):
        h,c,a,b,u,v,w,z=map(int,rows[j-16].split())
        l=r=s=t=0
        qs=[p for p in ps if 1<<j<p<2<<j]
        assert len(qs)==c
        for p in qs:
            m=p*p
            l+=T//m;r+=up(T,m)
            s+=(lo-T)//m;t+=up(hi-T,m)
            d=m+2*p-2
            lo=lo*d//m;hi=up(hi*d,m)
        for x,y,X,Y in [(l,r,a,b),(s,t,u,v),(lo,hi,w,z)]:
            assert X*T<=x*SF<=y*SF<=Y*T
        print('prime tests',h,c)
    # Check the saturated update by exact finite multiplication on short subgrids.
    for j in range(16,22):
        v=F((j+1)**2,36)
        assert all(max(upper2(a),min(1,upper2(c)))==v for a,c in (cap(j,k) for k in range(16,H+1)))
    print('saturation PASS')
if __name__=='__main__':
    b=int(sys.argv[1])
    check()
    z=sharp(b);w=sharp(b,False)
    unit=10**18
    for a,h in ((1,4),(5,6),(7,9),(10,11),(12,13),(14,15),(16,17),(18,20),(21,23),(24,27),(28,31),(32,39),(40,40),(1,40)):
        print(a,h,*(ceil(unit*sum(q[a:h+1])) for q in [z,w]))
    print('total x1e15',ceil(10**15*sum(z)))
