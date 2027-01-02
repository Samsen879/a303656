"""Here: python3 -I -B -S code/circlefill.py | cmp - code/receipts/circlefill.txt"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import lcm
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from complement import loglo,loghi,ehi
def margins():
    assert 2*2**16/F('3.142')-1>5
    assert (8192*loglo(16)-1)>22500 and (8192*4*F('.69')-1)>22500
    assert loghi(4*2**16+1)<32
    assert (loghi(64*(2**16)**2)+3*32)*ehi(-32)<1
    assert 1920+(1+6*32)*ehi(-32)<1930
    assert 22500-3861-3860>14001
    assert 1931*2+3861+1<=7724 and 7724+1<7800
    assert 10000-7800>2001
    print('period, discrepancy, tail and stability constants PASS')

def fill():
    cnt=ends=closed=extra=0
    for n in range(1,9):
        # Input grid i/8; new points can only be at j/n. Work at
        # their common denominator, checking left and right limits.
        j=lcm(n,8)
        for s in range(n+1):
            for x0 in combinations_with_replacement(range(9),s):
                x=[i*(j//8) for i in x0]
                B=max([0]+[(v-u+1)*j-n*(x[v]-x[u]) for u in range(s) for v in range(u,s)])
                m=z=mx=t=0
                for i in range(j+1):
                    y=t*j-i*n
                    m=max(m,-y)
                    q=min(n-s,m//j)
                    assert q-z in (0,1)
                    if q!=z:assert i*n%j==0
                    mx=max(mx,abs(y+z*j))
                    z=q
                    while t<s and x[t]==i:t+=1
                    mx=max(mx,abs((t+z)*j-i*n))
                assert z==n-s and t==s and mx<=B+j
                cnt+=1;extra+=z
                ends+=int(0 in x and j in x)
                closed+=len(set(x))<len(x)
    print('input sets',cnt,'at both ends',ends,'repetitions',closed,'added points',extra)

O=(0,0);U=(1,0);ph=(U,(0,1),(-1,0),(0,-1))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[0],-a[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def prod(p,q):
    z=[O]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):z[i+j]=add(z[i+j],mul(a,b))
    return z
def dot(t):return tuple(map(sum,zip(*t)))
def energy(q,f):
    p=prod(q,[(a,-b) for a,b in q[::-1]])
    a=dot(mul(x,f(j-len(q)+1)) for j,x in enumerate(p))
    assert not a[1] and a[0]>=0
    return a[0]
def measure(n,w,c):
    # Integer mass at i, plus a uniform grid v^(n+1)=i^w.
    return lambda j:add(mul((c,0),ph[j%4]),ph[((j//(n+1))*w)%4] if j%(n+1)==0 else O)
def moment():
    trials=cs=diff=sing=change=0
    for n in range(1,16):
        q=[U]
        for j in range(n):q=prod(q,[neg(ph[(j*j+1)%4]),U])
        g=prod(q,q)
        for m in (n+1,2*n,2*n+2,3*n+3):
            for w in range(4):
                v=measure(n,w,2**20)
                e=energy(q,v)
                f=lambda j:mul((2**20,0),ph[j%4])
                assert not energy(q,f)
                sing+=1
                mat=[]
                for j in range(m-n+1):
                    b=dot(mul(x,v(l+j-n)) for l,x in enumerate(g))
                    assert norm(b)<=e*e
                    mat.append(b)
                    cs+=1
                u=measure(n,(w+1)%4,2**20)
                assert all(v(j)==u(j) for j in range(-n,n+1))
                assert energy(q,u)==e
                trials+=1;diff+=u(m)!=v(m)
                # Check the full identity with genuinely complex division.
                poly=[O]*(m+n)+[U];H=[O]*(m-n+1)
                for j in reversed(range(len(H))):
                    b=H[j]=poly[2*n+j]
                    for k,x in enumerate(g):poly[k+j]=add(poly[k+j],neg(mul(b,x)))
                assert not any(a!=O for a in poly[2*n:])
                J=poly[:2*n]
                val=dot(mul(x,v(j-n)) for j,x in enumerate(J))
                assert add(val,dot(mul(x,y) for x,y in zip(H,mat)))==v(m)
                l1=lambda p:sum(abs(x)+abs(y) for x,y in p)
                assert norm(add(v(m),neg(u(m))))<=(2*l1(H)*e)**2
                y=measure(n,(w+1)%4,2**20+1)
                bound=2*l1(H)*e+l1(H)*l1(q)**2+l1(J)
                assert norm(add(v(m),neg(y(m))))<=bound**2
                change+=1
    print('complex tests',trials,'Cauchy',cs,'different last',diff,'rank one',sing,'perturbations',change)

if __name__=='__main__':margins();fill();moment()
