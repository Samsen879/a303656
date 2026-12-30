"""Here after bash code/radialcount.sh 1, 2, 3:
python3 -I -B -S code/radialcount.py check | cmp - code/receipts/radialcount_check.txt
python3 -I -B -S code/radialcount.py price | cmp - code/receipts/radialcount_price.txt"""
from fractions import Fraction as F
from math import prod,ceil,comb
from pathlib import Path
from collections import Counter,defaultdict
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from radiallead import fk,price,fac,invI,ds,mask,inputs,S,hi
CAP=11
def read(s,test=False):
    p=Path('.work'if test else'code/receipts')/('radialcount_%d.'%s+('test' if test else 'csv'))
    h,*lines=p.read_text().splitlines()
    assert h==('count,105,137,4,'if test else'count,15015,251,8,')+f'{s},{S},{CAP}'
    assert len(lines)==CAP+1
    d=[]
    for j,row in enumerate(lines):
        a,*v=map(int,row.split(','))
        assert j==a and len(v)==11 and v[0]==0 and min(v)>=0
        d.append([F(x,S) for x in v])
    return d
@cache
def co(e):
    a=[F(1)]+[F()]*CAP
    for l in fac(e):
        b=[v/(l+1) for v in a]
        for j,v in enumerate(a):b[min(j+1,CAP)]+=l*v/(l+1)
        a=b
    assert sum(a)==1
    return a
def algebra():
    n=0
    for e in list(range(1,5000,2))+[prod(fk.primes_upto(43)[1:j])for j in (12,13,14)]:
        t=Counter();r=prod(fac(e));z=prod(l+1 for l in fac(e))
        for s in ds(r):
            t[min(len(fac(s)),CAP)]+=F(s,z)
            n+=1
        assert all(x==t[i] for i,x in enumerate(co(e)))
    print('subset weights',n)
    # Explicitly expand several prime groups up to a fixed exponent count.
    n=0
    for P in ([3],[5,11,13],[23,29,31],[139,149,151,157],[251,257,263,269],[277,281,283,293,307,311]):
        L=min(P)+1;rho=max(F(1,l)for l in P);s=sum(F(2,l)for l in P)
        H=15
        base={(0,0):F(1)}
        for p in P:
            tmp=defaultdict(F,base)
            for (m,j),x in base.items():
                for a in range(1,1+H-m):
                    w=price(p**a)/(invI(p)**2*p**(2*a))
                    u=x*w/(p+1)
                    tmp[m+a,j]+=u
                    tmp[m+a,min(CAP,j+1)]+=p*u
            base=tmp
        D=defaultdict(F);Y=defaultdict(F)
        for m in range(1,H+1):
            for j in range(CAP+1):
                D[m,j]+=s*int(m==1 and j==0)/L+(rho+s/(2*L))*D[m-1,j]
                D[m,min(j+1,CAP)]+=s*int(m==1 and j==0)+s*D[m-1,j]/2
            for b in range(1,m+1):
                z=s**b/2**(b-1)*comb(m-1,b-1)*rho**(m-b)
                for r in range(b+1):
                    Y[m,min(r,CAP)]+=z*comb(b,r)/L**(b-r)
            for j in range(CAP+1):
                assert D[m,j]==Y[m,j]>=base[m,j]
                n+=1
    print('group majorant expanded coefficients',n)
def direct():
    a=defaultdict(Counter);steps=0
    # Additional large products exercise every degree, including the last bin.
    extra=sorted({prod([l for l in fk.primes_upto(53)[1:] if l!=omit][:j])*f
                  for omit in (1,5) for j in range(7,15) for f in range(1,20,2)})
    assert min(extra)>16384
    for u in list(range(1,16384,2))+extra:
        for q in fk.primes_upto(137)[25:]:
            if max(fac(u),default=1)>=q:continue
            for v in [q,q*q]:
                M=u*v
                if M<4096:continue
                for s in (1,2,3):
                    if mask(M,s,105):
                        divs=(u,)if u>=16384 else ds(u)[1:]
                        for e in divs:
                            a[s,q][e]+=F(1,M*invI(u));steps+=1
    for s in (1,2,3):
        d=read(s,True)
        t=Counter()
        for (z,q),row in a.items():
            if z!=s:continue
            for e,b in row.items():
                v=price(e)*b*b
                for i,w in enumerate(co(e)):
                    if w:t[i]+=v*w
        for j in range(CAP+1):assert 0<t[j]<=d[j][1],(s,j,t[j],d[j][1])
        print('explicit sum floors x1e27',s,*(int(t[j]*10**27)for j in range(CAP+1)))
    print('labels by divisor',steps)
def show():
    src=Path('code/receipts/radialjump.txt').read_text().splitlines()
    prior={(int(v[0]),int(v[1])):list(map(int,v[4:7])) for v in map(str.split,src)
           if v[0] in ('1','2','3') and v[3]=='2'}
    grid={28:6,32:7,40:8,64:10}
    V=(0,135858294475706330,298800248421814150,232865206837245859)
    assert len(prior)==9
    doc=Path('RADIALCOUNT.md').read_text().split('## 3. 有限核验')[1]
    a,b=doc.split('## 4. 以次数')
    rows=[[int(v) for v in r.split('|')[2:-1]]for r in a.splitlines()
          if r.startswith('|') and r[1]!='次' and r.split('|')[2].isdigit()]
    shown={tuple(map(int,r.split('|')[1:4])):r.split('|')[4:-1]for r in b.splitlines()
           if r.startswith('|')and r[1].isdigit()}
    assert len(rows)==12 and len(shown)==5
    for s in (1,2,3):
        d=read(s)
        old=inputs(s)
        print('s log2Q degree 0..11 upper x1e18')
        for z,k in grid.items():
            v=[sum(a[1:k+1]) for a in d]
            print(s,z,*(ceil(x*10**18)for x in v))
            assert v[0]<sum(old[2][1:k+1])
            if z==28:assert [w[s-1]for w in rows]==[ceil(x*10**18) for x in v]
            if z==64:continue
            A,t,j=prior[s,z]
            r=F(A,10**18)-sum(old[2][1:k+1])+v[0]
            assert r>0
            print('A',s,z,ceil(r*10**18))
            for K in [6,7,8,9,10,11]:
                e=sum(v[K:])
                p=hi(r+(hi(F('.0004')+e)+F(t+j,10**15))**2)
                print('K',s,z,K,ceil(e*10**18),ceil(p*10**15))
                for kappa in (12,16,20):
                    D=ceil(e*10**18)+ceil(F(V[s],2**kappa))
                    upper=hi(F(ceil(r*10**18),10**18)+(hi(F('.0004')+F(D,10**18))+F(t+j,10**15))**2)
                    print('both',s,z,K,kappa,D,ceil(upper*10**15))
                    key=(z,{28:160,32:192,40:0}[z],K)
                    if s==2 and kappa==16 and key in shown:
                        assert shown.pop(key)==[str(ceil(r*10**18)),str(D),'.'+str(ceil(upper*10**15)).zfill(15)]
            print('omit degree 1 x1e18',s,z,ceil(v[1]*10**18))
    assert not shown
if __name__=='__main__':
    if sys.argv[1:] == ['check']:
        algebra();direct()
    else:
        assert sys.argv[1:] == ['price']
        show()
    print('PASS')
