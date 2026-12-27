"""From here: python3 -I -B -S code/orient.py test
Full receipts: python3 -I -B -S code/orient.py report 256 14
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil,isqrt
from collections import defaultdict,Counter
from bisect import bisect_right
from functools import lru_cache
import sys,csv,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gram import items,profile,raw,root
from cost39 import inflate,cap,fk,ray,S,J,cuts
from windows import read,total
from moments import divisors,fac
from selector import coeff,active,params
FIX=1<<30
def sq(x):
    return isqrt(x-1)+1 if x else 0
def scramble(t):
    mask=(1<<64)-1
    t=((t^(t>>30))*0xbf58476d1ce4e5b9)&mask
    t=((t^(t>>27))*0x94d049bb133111eb)&mask
    return (t^(t>>31))%2**23

@lru_cache(None)
def slope(p,l,m):
    _,_,h,g,n,D,*_=params(p)
    if m==1:return 1 if D//g%l==0 else 2 if D//h%l==0 else 3
    # Enumerate at this level, independently of the power of l in r.
    for y in range(m):
        if pow(9,D//m,p)==pow(25,y*(D//m),p):return y
    for x in range(0,m,l):
        if pow(9,x*(D//m),p)==pow(25,D//m,p):return m+x
    raise ValueError((p,l,m))

def label(p,lim,sign=False):
    _,q,h,g,n,D,m,l,r=params(p)
    k=D//n;f=int(active(p,1))+2*int(active(p,2))
    assert active(p,3)==(f in (1,2)) and not active(p,0)
    A=ceil(S*inflate(r)/D);G=ray((p,q,h,g))[0][2][1]
    a=(p-1)//h;b=(p-1)//g;c=(p-1)//D
    N=a*b;rt=F(sq(p*1024**2),1024)
    E=min(h,g,int(((p-2)+(a+b+c-3)+(N-a-b-c+2)*rt)/N))
    C=ceil(F(A*A*E,n*n))
    T=ceil(rt*A/n)
    for d in divisors(r):
        j=F(1);phi=1;sig=0;z=FIX;density=FIX;omega=0
        for ell,e in sorted(fac(d).items()):
            phi*=(ell-1)*ell**(e-1)
            density-=density//(ell**(1+int(n%ell**e==0)))
            omega+=1
            adjust=inflate(ell)
            j*=((ell-adjust) if e==1 else (ell-1)*ell**(e-1))/adjust
            ratio=(ell-F(1,2))/(ell-(adjust if e==1 else 1))
            z=ceil(F(z,FIX)*ceil(ratio*FIX))
            if f:
                mod=1
                while mod<ell**e and mod*ell<=lim:mod*=ell
                sig^=scramble((ell<<32)+slope(p,ell,mod))
        v=gcd(n,d)
        assert (z*inflate(d)*j)**2>=phi*d*FIX**2
        if d==1:R=min(G,ceil(F(A*E,n)))
        else:
            if sign:
                K=A*A*k
                V=min(G*G,ceil(F(K,2*d))+v*C)
                if T<G and (T*T*v).bit_length()<=128:
                    value=T*T*v
                    if D==n==p//2:value=ceil(F(value,4))
                    V=min(V,ceil(F(value*density,FIX)))
                alt=(ceil(F(K,4*d))<<omega)+v*C
                if alt.bit_length()<=128:V=min(V,ceil(F(alt*density,FIX)))
                cnt=sum((-1)**len(fac(d//e))*gcd(h,e)*gcd(g,e) for e in divisors(d)
                        if all(z0==1 for z0 in fac(d//e).values()))
                w=F(cnt,d*v)
                assert w<=F(density,FIX)<=1
                check=min(F(G*G),A*A*w*F(p*v,n*n*(4 if D==n==p//2 else 1)),
                       A*A*(F(k,2*d)+F(v*E,n*n)),A*A*w*(F((1<<omega)*k,4*d)+F(v*E,n*n)))
            else:
                V=min(G*G,T*T*v,ceil(F(A*A*k,d))+v*C)
                check=min(F(G*G),F(A*A*p*v,n*n),A*A*(F(k,d)+F(v*E,n*n)))
            R=ceil(F(z,FIX)*sq(V))
            assert R**2*(inflate(d)*j)**2>=phi*d*check
        assert (J*j).denominator==1
        yield (p,d,v,int(J*j),z,sig,f,A,R,G)

def sample():
    rows=defaultdict(list)
    for q in (37,41,47,67,97,101,151,251,389,401,607,937,997,1009,2129,4211,7537,10009,20011,100003):
        assert fk.is_prime(q)
        for w in (1,3**3,3**7*5**2,3**3*5*7**2,13*29*31,5*17*23):
            ct=0
            for u in range(1,2000,2):
                p=2*w*u*q+1
                if p>=1<<39:break
                if not fk.is_inert(p) or fk.top_prime(p)!=q:continue
                rows[bisect_right(cuts,q)-1].append((q,p))
                ct+=1
                if ct>=6:break
    return {s:sorted(set(v)) for s,v in rows.items()}

def table(Y):
    a=defaultdict(lambda:[0,0,0,defaultdict(Counter)])
    for q,p in Y:
        for _,d,_,j,_,sig,f,A,R,G in Y[q,p]:
            g=a[q,d]
            g[0]=j;g[1]+=R;g[2]+=G
            if A>R and f:
                for i in (1,2,3):
                    if active(p,i):g[3][sig][i]+=A-R
    b=[0]*11
    for j,R,G,h in a.values():
        b[0]+=j*G*G;b[1]+=j*R*R
        for i in (1,2,3):
            row=[c[i] for c in h.values()];ss=sum(x*x for x in row)
            b[3*i-1]+=j*(R+sq(ss))**2;b[3*i]+=j*(R+sum(row))**2;b[3*i+1]+=j*ss
    return b
def test():
    rows=sample()
    print('sample slices, primes',len(rows),sum(map(len,rows.values())))
    for lim in (1,127,997):
        cnt=0;tags=0;deep=0
        for s,v in sorted(rows.items()):
            data=''.join('%d,%d,%d,%d\n'%(p,q,*fk.periods(p)) for q,p in v)
            out=subprocess.run(['.work/orient','256',str(s),str(s+1),str(lim),'detail'],
                 check=True,capture_output=True,input=data,text=True).stdout
            Y={(q,p):list(label(p,lim)) for q,p in v}
            lines=list(csv.reader(out.splitlines()))
            actual=[tuple(map(int,r[1:])) for r in lines[:-1]]
            expected=[z for part in Y.values() for z in part]
            assert sorted(actual)==sorted(expected)
            b=list(map(int,lines[-1]))
            Q=Counter(q for q,p in v)
            assert b[:6]==[s,len(v),len(Q),len(expected),sum(n*n for n in Q.values()),max(Q.values())]
            assert table(Y)==b[10:]
            cnt+=len(actual);tags+=sum(bool(z[5]) for z in actual)
            deep+=sum(any(l**a>lim for l,a in fac(z[1]).items()) for z in actual)
        print('cap, cells, nonzero signatures, above cap',lim,cnt,tags,deep,'PASS')
    for p in fk.inert_primes(7,50000):
        assert [int(active(p,i)) for i in (1,2)]==[int(p%5 in (2,3)),int(p%3==1)]
    print('parity to 50000 PASS')

def data(n,stop,folder=root):
    req=items(n,20 if stop<=20 else 30 if stop<=30 else 35)
    pp=profile(n,root);out={}
    paths=sorted(folder.glob('ori%d_*_*.csv'%n),key=lambda p:int(p.stem.split('_')[1]))
    for p in paths:
        i,j,k=map(int,p.stem.split('_')[1:])
        if i>=stop:continue
        assert i==len(out)+2 and j<=stop
        f=list(csv.DictReader(open(p)))
        assert len(f)==j-i
        for s,row in zip(range(i,j),f):
            a={k:int(v) for k,v in row.items()}
            assert min(a.values())>=0 and a['slice']==s
            assert all(a[x]==pp[s][x] for x in ('labels','groups','divs','ordered','peak'))
            assert a['G']==sum(req[s][z] for z in ('G0','Gi','Gc'))
            assert a['cells']<=a['divs'] and a['angles']<=a['items']<=a['divs']
            for b in ('01','10','11'):
                assert a['R']+a['L'+b]<=a['P'+b]<=a['F'+b]
            out[s]=a
    assert list(out)==list(range(2,stop))
    return out

def report(n,stop):
    a=data(n,stop)
    print('blocks, stop, first, last exclusive',n,stop,cuts[2],cuts[stop])
    print(*(f'{k} {sum(r[k] for r in a.values())}' for k in ('labels','groups','divs','ordered','cells','items','angles')))
    print('up 1e-18: G R P01 F01 L01 P10 F10 L10 P11 F11 L11')
    col=list(a[2])[10:]
    def summary(idx):
        z=[sum(a[i][k] for i in idx) for k in col]
        return [ceil(F(x,1<<148)*10**18) for x in z]
    for k in a:print(k,*summary([k]))
    print('all',*summary(a))

if __name__=='__main__':
    if sys.argv[1]=='test':test()
    elif sys.argv[1]=='report':report(*map(int,sys.argv[2:]))
