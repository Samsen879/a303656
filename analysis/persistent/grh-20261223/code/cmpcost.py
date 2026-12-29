"""Here: python3 -I -B -S code/cmpcost.py 4 | cmp - code/receipts/cmpcost4.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,lcm,gcd
from collections import defaultdict
import sys,csv
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import S,J,cuts,cap,inflate,root,fk
from mainterm import root_up
from moments import divisors
T=2**12
def cbrt(x):
    z=root_up(int(x),3) if x>=1 else 0
    z-=int(z**3>x)
    assert z**3<=x<(z+1)**3
    return z
def small(primes,table):
    # Form every pair separately. No J convolution.
    tab=defaultdict(list)
    assert len(set(primes))==len(primes)
    for p in primes:
        assert (1<<41)<p<1<<43 and fk.is_inert(p)
        h,g=fk.periods(p)
        d=lcm(h,g); q=fk.top_prime(p)
        assert q<=7 and d>300001
        r=d
        while r%q==0:r//=q
        Q=d//r
        L=cbrt(T**3*d)
        def f(a):
            if a*a<=d:
                u=cbrt(F(a**4*T**3,d))
                return u,u+1
            u=cbrt(F(d**3*T**3,a**4))
            return 2*L-u-1,2*L-u+2
        t=[F(cap(d,h,g))]
        t.extend(1+F(41*(x+y),32*T) for x,y in zip(f(d//h),f(d//g)))
        w=[(int if i==1 else ceil)(x*S*inflate(r)/d) for i,x in enumerate(t)]
        tab[q].append((r,Q,t,w))
    for q,rows in tab.items():
        e=[q,len(rows),sum(len(divisors(r)) for r,_,_,_ in rows),
           len({z for r,_,_,_ in rows for z in divisors(r)}),
           sum(t[0]>1 for _,_,t,_ in rows),sum(t[1]>t[0] for _,_,t,_ in rows)]
        for i in range(3):
            a=b=c=0
            for u,(r,Q,_,w) in enumerate(rows):
                c+=(int if i==1 else ceil)(F(w[i]<<32,Q))
                for v,(r1,_,_,w1) in enumerate(rows):
                    g=gcd(r,r1)
                    z=w[i]*w1[i]*J*g/inflate(g)
                    assert z.denominator==1
                    a+=z
                    if u==v:b+=z
            e.extend((a,b,c))
        assert table[q]==e
    assert sum(table[q][1] for q in table if q<=7)==len(primes)
    print('direct',len(primes),sum(len(v)**2 for v in tab.values()))
def block(s):
    out={}
    files=sorted(root.glob(f'cmpcost_{s}_*_*.raw'))
    assert files
    counts=set()
    for f in files:
        lines=f.read_text().splitlines()
        key,idx,u,v,n=lines.pop().split()
        u,v,n=map(int,(u,v,n))
        assert key=='end' and int(idx)==s and v==len(files) and 0<=u<v
        assert f.name==f'cmpcost_{s}_{u}_{v}.raw'
        counts.add(n)
        prev=0
        for line in lines:
            row=list(map(int,line.split()))
            q,x,y,k,h,c=row[:6]
            assert cuts[s]<=q<cuts[s+1] and fk.is_prime(q) and q//2%v==u
            assert q>prev and q not in out and len(row)==15
            assert 0<=max(h,c)<=x<=y<=8192*x and 0<k<=y
            for i in range(6,15,3):
                a,b,t=row[i:i+3]
                assert a>=b>0 and t>0
            assert row[12]>=max(row[9],row[6])
            assert row[13]>=max(row[10],row[7])
            assert row[14]>=max(row[11],row[8])
            assert row[12]-row[13]>=max(row[9]-row[10],row[6]-row[7])
            out[q]=row
            prev=q
    values=[sum(r[j] for r in out.values()) for j in range(15)]
    assert counts=={values[1]}
    # Independent grouping by the largest prime factor of the low divisor.
    n=v=k=a=b=0
    old=sorted(root.glob(f'weightbands_4096_{s}*.csv'))
    assert old
    for f in old:
        with f.open() as stream:
            z=csv.reader(stream)
            head=next(z)
            assert head[:3]==['bands','4096',str(s)]
            n+=int(head[3]);v+=int(head[5])
            for r in z:
                if r[0]=='p':
                    k+=int(r[3]);a+=int(r[9]);b+=int(r[10])
    assert (n,v,k,a,b)==(*values[1:4],*values[6:8])
    if s==1:small(list(map(int,(root/'cmpcost_small.txt').read_text().split())),out)
    t=F(4,3) if s<=1 else F(1)
    print('rows',s,len(out),*values[1:6],max([0]+[r[3] for r in out.values()]))
    return [t*F(x,2**96 if i%3==2 else S**2*J) for i,x in enumerate(values[6:])]
def result(s,x):
    a,b,c,d,e,f,g,h,i=x
    assert 0<=d-e<=g-h
    print('values',s,*[int(v*10**18) for v in (a,b,c,d,e,f,d-e+f)],
          *[ceil(v*10**18) for v in (g,h,i,g-h+i,g-h)])
if __name__=='__main__':
    n=int(sys.argv[1]);assert 2<=n<=8
    v=[]
    for s in range(n):
        x=block(s);result(s,x)
        v.append(x)
    result('total',list(map(sum,zip(*v))))
    print('PASS')
