"""Here after past.sh and no3old.sh 32768: python3 -I -B -S code/no3.py
Small test after no3.sh 1 2 4: python3 -I -B -S code/no3.py test
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,lcm,gcd,prod
from collections import Counter,defaultdict
from hashlib import sha256
from bisect import bisect_left
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pastfixed import src,cuts,V,scale,fk,root
from fixedcaps import table
def scan():
    row0=table(root/'pastfixed.txt')
    a=Path('.work/no3old_32768.csv').read_bytes()
    print('sha256, bytes',sha256(a).hexdigest(),len(a))
    labels=Counter()
    orbits=hits=0
    for p,q,h,g in src('pastlabels'):
        if h%3 and g%3:
            labels[q]+=1
            d=lcm(h,g)
            if d<=32768:hits+=4;orbits+=4*d
    out=[Counter() for _ in row0]
    rows=iter(a.decode().splitlines())
    for q,n in sorted(labels.items()):
        Q,N,*t=map(int,next(rows).split(','))
        assert (Q,N)==(q,n) and len(t)==4 and min(t)>0
        k=bisect_left(cuts,q)-1
        assert 0<=k<len(out)
        out[k].update(labels=n,ordered=n*n,cost=ceil(F(t[2]*V,scale)))
    end=next(rows).split(',')
    assert end[0]=='done' and next(rows,None) is None
    assert list(map(int,end[1:]))==[sum(labels.values()),len(labels),sum(n*n for n in labels.values()),hits,orbits]
    print(*end)
    # Discount only up to 20000, where (9) beat the pointwise cap strictly.
    it=csv.reader(open('.work/past.csv'));next(it)
    for r in it:
        q,n,y,cap,u=map(int,r)
        if q<=20000:assert ((cap*cap-1)>>60)+1>u
    print('lower upper labels ordered full subset bound x2^148')
    for t,z in zip(row0,out):
        a,b=t[:2];c=t[8];d=z['cost']
        print(a,b,z['labels'],z['ordered'],c,d,min(c,d) if b<=20000 else c)
def check():
    from rarecheck import packed
    from cost39 import S,J,inflate
    from moments import divisors
    rows=defaultdict(list);tot=Counter()
    for p,a,b,q in packed('.work/p0.pack',plain=True):
        if q<37:continue
        if q>=251:break
        s=2+int(q>=101)
        tot[s]+=1
        h=p//2//a;g=p//2//b;d=lcm(h,g)
        if d%3 and pow(3,d,p)==p-1:
            assert p%12==7 and p//2//d%3==0
            assert fk.periods(p)==(h,g) and fk.top_prime(p)==q
            r=d
            while not r%q:r//=q
            rows[s].append((q,r,ceil(S*inflate(r)/d)))
        else:assert d%3==0 or p%12!=7
    it=csv.DictReader(open('.work/no3_1_2_4.csv'))
    for s in (2,3):
        r=next(it);z=rows[s];w=Counter()
        for q,d,h in z:
            for e in divisors(d):w[q,e]+=h
        def j(e):
            x=F(e,1)/inflate(e)
            for p,k in fk.factorize(e).items():
                x*=1-(inflate(p) if k==1 else F(1))/p
            assert x>0 and (x*J).denominator==1
            return int(x*J)
        g=sum(j(e)*a*a for (q,e),a in w.items())
        assert [int(r[k]) for k in ('slice','total','labels','G')]==[s,tot[s],len(z),g]
        print('slice total labels cells G',s,tot[s],len(z),len(w),g,'PASS')
    assert next(it,None) is None
if __name__=='__main__':
    if len(sys.argv)>1:check()
    else:scan()
