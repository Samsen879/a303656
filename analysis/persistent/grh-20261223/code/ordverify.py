"""Here after bash code/ordcap.sh 4 test: python3 -I -B -S code/ordverify.py"""
from fractions import Fraction as F
from pathlib import Path
import sys,csv
from bisect import bisect_right
from itertools import groupby
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordgroups import ranges,S
from risecheck import fk
u=4
def cost(p):return F(4,3) if p<=31 else F(2)
def step(p):return (p**u).bit_length()
def band(p):return bisect_right(ranges,p)-1
def local():
    ct=0
    for p in fk.primes_upto(521)[1:]:
        I=cost(p)
        f=[1]+[I]*20
        c=[F(1)]
        for j in range(1,21):
            c.append(I-I**2*sum(c[k]/(p**(j-k)) for k in range(j)))
        assert min(c)>0 and max(c[2:])==c[3]
        for j in range(21):
            for i in range(j+1):
                z=sum(c[k]*f[i-k]*f[j-k]*p**k for k in range(i+1))
                goal=(I if j else 1)*p**i
                assert z>=goal and (i!=j or z==goal)
                ct+=1
    print('local kernel, exponent pairs',ct,'PASS')
def run(mode=0,special=None,weighted=False):
    cs=list(fk.primes_upto(521))[1:]
    name=('weighted' if weighted else 'couple')+str(mode) if mode else 'ordcap'
    rows=iter(csv.reader(open(f'.work/{name}_4_test.csv')))
    title=next(rows)
    assert title[0]==name and list(map(int,title[1:]))==[1,u,59,6,len(cs),S]
    levels=list(map(int,next(rows)[1:]))
    assert list(map(int,next(rows)[1:]))==ranges[:7]
    n=levels[-1]*u
    # Independent lower grid: sum actual powers with thresholds; omit powers >36.
    # Compare with the output after each prime <=251 and each grouped update.
    L=1<<360
    if weighted:
        from math import isqrt
        assert u==4
        powers=[]
        for i in range(n+1):
            v=128 if mode in (4,5) else 256
            z=L**v<<i
            for _ in range(v.bit_length()-1):z=isqrt(z)
            assert z**v<=L**v<<i<(z+1)**v
            powers.append(z)
    W=[L]+[0]*n
    T=W.copy()
    pay=[[0]*len(levels) for j in range(6)]
    groups=groupby(cs,lambda p:(0,p) if p<=251 else (band(p),step(p)))
    ct=0
    for idx,(_,ps) in enumerate(groups):
        for p in ps:
            g=band(p);b=step(p);I=cost(p)
            H=T.copy()
            for v in range(1,37):
                k=b*v;d=p**v
                for i in range(n+1):H[i]+=T[max(0,i-k)]//d
            for ix,j in enumerate(levels):
                if not weighted:
                    t=sum(a*H[max(0,j*u-i-b)]**2 for i,a in enumerate(W))
                else:
                    mass=[a-bb for a,bb in zip(H,H[1:]+[0])]
                    assert min(mass)>=0
                    t=0
                    for i,a in enumerate(W):
                        if not a:continue
                        h=sum(mass[k]*powers[min(n,i+b+k)-j*u] for k in range(max(0,j*u-i-b),n+1))
                        t+=a*(h//L)**2
                pay[g][ix]+=t*(4 if p<=31 else 3)//(3*p*p)
            prev=W.copy();args=special(mode,p) if mode and mode!=4 and p<=251 else None
            if args:W=[int(x*args[1]) for x in W]
            for i in range(n+1):T[i]+=int((H[i]-T[i])*(args[0] if args else I))
            c=F(1)
            for v in range(1,37):
                c=(I-I**2/p if v==1 else I*F(p-1,p)-(I**2-1)*c/p)
                val=(args[2] if v==1 else args[3]) if args else c
                val=val/p**v;k=b*v
                if mode==4:
                    J=F(p,I)-1 if v==1 else F((p-1)*p**(v-1),I)
                    val=I*I*J/((p+1)*p**(v-1)*p**(2*v))
                if mode==5 and p>251:val=F(0)
                for i,a in enumerate(prev):
                    W[min(n,k+i)]+=a*val.numerator//val.denominator
        for i in range(n+1):
            rec=next(rows);j,k,x,y=map(int,rec[1:])
            assert rec[0]=='cell' and (j,k)==(idx,i)
            assert 0<=W[i]*S<=L*x and 0<=T[i]*S<=L*y,(idx,p,i,W[i]*S//L-x,T[i]*S//L-y)
            ct+=2
    assert idx==58
    excess=F(0)
    for j,z in enumerate(pay):
        rec=next(rows)
        assert rec[:2]==['fee',str(j)]
        for a,b in zip(z,map(int,rec[2:]),strict=True):
            assert 0<a*S<=L**3*b,(j,a,b)
            excess=max(excess,F(b*L**3,a*S)-1)
    print('max excess x1e6 rounded up',-(-excess*10**6//1))
    assert next(rows,None) is None
    print('direct power comparisons, price comparisons',ct,len(pay)*len(levels),'PASS')
if __name__=='__main__':local();run()
