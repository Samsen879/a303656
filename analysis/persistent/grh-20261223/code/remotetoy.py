"""Here: python3 -I -B code/remotetoy.py | cmp - code/receipts/remotetoy.txt
Floating point diagnostics for three shifts. No zero-count assertion.
"""
import sys
from pathlib import Path
from math import comb,factorial
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fk
import mpmath as mp
mp.mp.dps=35
T=85
n=6
N=7
L=mp.log(N);H=mp.log(32);a=mp.mpf(1)/24
def sp(x):
    if abs(x)>=n*a:return 0
    z=x/(2*a)+n//2
    return sum(comb(n,j)*(-1)**j*max(0,z-j)**(n-1) for j in range(n+1))/(factorial(n-1)*2*a)
s0=sp(0)
def kernel(x):
    return (sp(x-L)+sp(x+L))/(2*s0)
def ht(x):
    return mp.cos(L*x)*mp.sinc(a*x)**n/s0
def zeros(chi,odd):
    if not chi:
        for j in range(1,T):
            x=mp.im(mp.zetazero(j))
            if x>T:break
            yield x
        return
    def hardy(t):
        s=mp.mpc('.5',t)
        phase=mp.im(mp.loggamma((s+odd)/2))+t*mp.log(len(chi)/mp.pi)/2
        return mp.re(mp.exp(mp.j*phase)*mp.dirichlet(s,chi))
    t=mp.mpf(0);v=hardy(t)
    for j in range(1,T*7+1):
        z=mp.mpf(j)/7;y=hardy(z)
        if v*y<0:
            x=mp.findroot(hardy,(t,z),tol=mp.mpf('1e-26'))
            assert t<x<z and abs(mp.dirichlet(mp.mpc('.5',x),chi))<mp.mpf('1e-22')
            yield x
        t=z;v=y
def main():
    c=[0,1,-1];d=[0,1,0,-1]
    e=[c[j%3]*d[j%4] for j in range(12)]
    res=[0]*4
    for chi,odd,wt in [([],0,1),(c,1,1),(d,1,-1),(e,0,-1)]:
        z=list(zeros(chi,odd))
        print("mod",len(chi) or 1,"seen",len(z),"last",mp.nstr(z[-1],14))
        for r in range(4):
            res[r]+=wt*sum(ht(y)*mp.cos(H*r*y) for y in z)/2
    pmax=300000
    assert mp.exp(3*H+L+n*a)<pmax
    values=[[] for r in range(4)]
    for p in fk.primes_upto(pmax):
        w=p;j=1
        while w<=pmax:
            m=1+c[w%3]-d[w%4]-e[w%12]
            if m:
                t=mp.log(w)
                for r in range(4):
                    u=kernel(t-r*H)+kernel(-t-r*H)
                    if u:values[r].append((p,j,u*mp.log(p)*m/(4*mp.sqrt(w))))
            w*=p;j+=1
    print('r count prime powers pole signed-zeros discrepancy')
    for r,z in enumerate(res):
        pole=mp.re(ht(mp.j/2))*mp.cosh(H*r/2)/2
        row=values[r]
        p=sum(w for _,j,w in row if j==1)
        h=sum(w for _,j,w in row if j>1)
        err=p+h-pole+z
        print(r,len(row),*(mp.nstr(t,15) for t in [p,h,pole,z]),mp.nstr(err,6))
        if r==0:assert abs(p-mp.log(7)/mp.sqrt(7))<mp.mpf('1e-30') and not h
        assert abs(err)<mp.mpf('.002')
if __name__=='__main__':main()
