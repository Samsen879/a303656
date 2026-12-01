from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

K = 22610
B,C = 3**92378,3**K
A,S = (B-C)//2,(B+C)//2
Q = 169*A*S
assert A%32==16 and S%2==1 and S%13 and A%169 in range(13,169,13)
m,bad3 = 2*3**(K+1),3**(K-1)
V = isqrt(2*B*B+25)
rmax = isqrt(169*(V*V-B*B))
a = 5*rmax//8+173
b = a+262144*m-1
assert 0 < a < b < rmax
roots = {r:isqrt(r*r+4*Q) for r in (a,b)}

def branches():
    cases = ((-1,0,2250,43347,18998),(-1,1,1578,8,6),
             (1,0,2380,13316,5804),(1,1,1582,16,8))
    for sign,x,H,raw,kept in cases:
        T = m*(2197 if x else 1)
        R,rem = divmod(Q,T)
        assert not rem
        t,u = (a,b) if (sign==1)==bool(x) else (-b,-a)
        z = (t+roots[abs(t)])//2
        z += z*(z-t)<Q
        L,U = -(-z//T), ((u+roots[abs(u)])//2)//T
        yield sign,x,H,raw,kept,T,R,L,U

def projected(p,i):
    M = p*p
    E = (20748,45220,13260,184756,15708,20020,12540)
    assert gcd(26*A*S,p)==1
    want = set()
    for u in range(M):
        z = [(u*u-pow(3,e,M))%M for e in E]
        if all(t and (t%p==0)==bool((i&j).bit_count()%2)
               for j,t in enumerate(z,1)):
            want.add(u%p)
    good = set()
    for v in range(1,p):
        l = (169+((S%p)*pow(v,-1,p))**2)%p
        r = (169*v*v+(A%p)**2)%p
        lifts = [a for a in range(1,p)
                 if (l*a*a+r*pow(a,-2,p))*pow(26,-1,p)%p in want]
        if lifts:
            assert any((l*pow(a,4,p)-r)%p for a in lifts)
            good.add(v)
    return good

CPP = r"""
#include <gmpxx.h>
#include <iostream>
#include <string>
int main() {
  mpz_class R,L,j;
  unsigned n,o,prev=0,count=0;
  if (!(std::cin>>std::hex>>R>>L>>std::dec>>n)||R<=0||L<=0) return 1;
  for (unsigned i=0;i<n;++i) {
    if (!(std::cin>>o)||(i&&o<=prev)) return 2;
    prev=o; j=L+o;
    count+=mpz_divisible_p(R.get_mpz_t(),j.get_mpz_t());
  }
  std::string extra;
  if (std::cin>>extra) return 3;
  std::cout<<count<<"\n";
}
"""

def replay():
    tab = [(p,projected(p,i)) for p,i in ((29,3),(53,5))]
    with TemporaryDirectory() as d:
        src,exe = Path(d)/"d.cpp",Path(d)/"d"
        src.write_text(CPP)
        check_call(["c++","-std=c++17","-O2",str(src),
                    "-lgmpxx","-lgmp","-o",str(exe)])
        for sign,x,H,raw,kept,T,R,L,U in branches():
            masks = []
            for p,vs in tab:
                Z = {169*v%p if x else (A%p)*(S%p)*pow(v,-1,p)%p for v in vs}
                masks.append((p,{(z*pow(T,-1,p)-L)%p for z in Z}))
            qs = []
            for p in range(2,H+1):
                if any(p%d==0 for d in range(2,isqrt(p)+1)):
                    continue
                q = p
                while q<=H and R%q==0:
                    q *= p
                if q<=H:
                    qs.append((q,L%q))
            assert U-L<bad3
            f8,f13,f3 = L%8,L%13,(-L)%bad3
            pts = [o for o in range(U-L+1) if o!=f3 and
                   (f8+o)%8 in (1,3,4,5,7) and (f13+o)%13 and
                   all(o%p in good for p,good in masks)]
            keep = [o for o in pts if all((o+s)%q for q,s in qs)]
            data = f"{R:x} {L:x} {len(keep)}\n"+" ".join(map(str,keep))
            assert (len(pts),len(keep))==(raw,kept)
            answer = check_output([str(exe)],input=data.encode())
            assert answer == b"0\n"
            print(sign,"X" if x else "Y",H,raw,kept,0,
                  sha256(",".join(map(str,keep)).encode()).hexdigest())

if __name__=="__main__":
    replay()

