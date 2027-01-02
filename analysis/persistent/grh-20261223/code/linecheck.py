"""Here: mkdir -p .work && python3 -I -B -S code/linecheck.py"""
import sys, math, random, subprocess, os
from math import gcd,prod,lcm
from itertools import combinations
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from linesieve import data,P,small,fk,sieves
from linegrid import hi
rng=random.Random(123456)
def run():
    dst=Path('.work/line_check_cpp')
    subprocess.run(['g++','-std=c++17','-O2','-frounding-math','-ffp-contract=off',
        '-Wall','-Wextra','code/linediag.cpp','-o',str(dst)],
        env=dict(os.environ,TMPDIR=str(dst.resolve().parent)),check=True)
    a=[];ans=[]
    tiny=F(1,1<<1022)
    def val(x):
        if not x:return 0
        return max(tiny,F(float.fromhex(hi(x))))
    for _ in range(4096):
        e=rng.randint(-1022,990)
        f=rng.randint(-1022,min(990,1000-e))
        if _%4==0:f=e-rng.randrange(55) if -960<e<500 else 0
        x,y=[F(math.ldexp(rng.randrange(2**52,2**53),j-52)) for j in (e,f)]
        if _%32==0:x=0
        a.append('0 '+hi(x)+' '+hi(y))
        ans.append([val(x+y),val(x*y)])
    size=0
    for d in (0,1,-1,2):
        for _ in range(65):
            n=rng.randint(1,15);t=rng.randint(1,6) if d in (1,-1) else 0
            s=rng.randint(0,t);k=rng.randint(1,n)
            x=F(rng.randint(1,15),32)
            y=x if d==2 else F(rng.randint(0,27),32)
            v=[F(rng.randint(0,25),16) for i in range((n+1)*(t+1))]
            a.append(' '.join([*map(str,(2 if d==2 else 1,n,t,k,s,d if d!=2 else 0)),
                *map(hi,[x,y,1/(1-y),*v])]))
            # Direct sum over multiplicities and initial coordinates.
            r=[F(0)]*len(v)
            stop=n+t+3
            for z in range(1,stop+1):
                h=x*y**(z-1)/(1-y if z==stop else 1)
                for i in range(n+1):
                    for b in range(t+1):
                        c=min(t,b+s*z)
                        l=min(n,i+k*z)
                        r[l*(t+1)+(c if d>0 else b)]+=v[i*(t+1)+(c if d<0 else b)]*h
            size+=len(r);ans.append(r)
    out=subprocess.run([str(dst)],input='\n'.join(a)+'\n',stdout=subprocess.PIPE,
                text=True,check=True).stdout.splitlines()
    for i,(line,z) in enumerate(zip(out,ans,strict=True)):
        b=[F(float.fromhex(v)) for v in line.split()]
        if i<4096:assert b==z,(i,b,z)
        else:
            assert all(u<=w<=(1+F(1,10**12))*u for u,w in zip(z,b,strict=True)),(i,b,z)
    print('dyadic pairs 4096; short series',len(a)-4096,'entries',size,'PASS')
def local():
    # Selberg lambda incl. zero- and one-root primes.
    count=0
    for x,y,d in ((7,7,1),(57,19,23),(23,23*29,1),(59,17,31),(25,163,29)):
        z=1024
        nu={p:len({x%p,y%p}-{0}) if d%p else 0 for p in (19,23,29,31,37,41)}
        S=[p for p in nu if nu[p]]
        for p in nu:
            assert nu[p]==sum((2*d*i*x+1)*(2*d*i*y+1)%p==0 for i in range(1,p))
        D={prod(v):v for j in range(len(S)+1) for v in combinations(S,j) if prod(v)<=z}
        g=lambda a:prod(F(nu[p],p-1) for p in S if a%p==0)
        h={a:prod(F(nu[p],p-1-nu[p]) for p in v) for a,v in D.items()}
        G=sum(h.values())
        la={a:(-1)**len(v)*sum(t for b,t in h.items() if b%a==0)/(g(a)*G)
              for a,v in D.items()}
        assert la[1]==1 and max(map(abs,la.values()))==1
        assert sum(la[a]*la[b]*g(lcm(a,b)) for a in D for b in D)==1/G
        count+=len(D)**2
    # Independent sieve by direct trial division.
    for k,a,b,c in sieves(16):
        m=n=F(0);r=0
        for v in range(1,(1<<k)+1):
            f=fk.factorize(v)
            if any(p<19 or e>1 for p,e in f.items()):continue
            m+=int(F(10**12)*prod(F(2,p-3) for p in f))
            n+=int(F(10**12)*prod(F(1,p-2) for p in f))
            r+=F(1415,1000)**len(f)
        assert (a,b,c)==(m/10**12,n/10**12,r*r)
    print('Selberg entries',count,'and independent sieve through 65536 PASS')
def mass():
    D=data();n=0
    for r in range(500):
        d=rng.randrange(P)
        mask=sum(1<<i for i,p in enumerate(small) if d%p==0)
        c=r%3
        y=rng.randint(4,10)
        Y=2**y+rng.randint(0,256)
        h=D[mask,y,c][0]
        t=0
        for j in range(1,Y+1,2):
            p=2*d*j+1
            a,b=p%3==1,p%5 in (2,3)
            t+=gcd(p,P)==1 and (a,b,a!=b)[c]
        assert 2*t<=h*(Y+1)
        n+=1
    print('linecount 704 matches; mass rows',len(D),'sampled endpoints',n,'PASS')
if __name__=='__main__':run();local();mass()
