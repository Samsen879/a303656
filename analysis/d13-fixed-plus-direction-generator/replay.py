#!/usr/bin/env python3
"""Generate the original minus direction from a fixed D13 receiver and plus axes."""
from contextlib import redirect_stdout
from functools import cache
from hashlib import sha1, sha256
from io import StringIO
from json import dumps
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

SHA = "9ca6882ef2f0a26968cdafa3f2e82ce6c9ab8adb34bdb776f650663aaefd1fec"
BLOB = "552f1acd7ded16f4ea4428984f46504a4116f424"
M = 22610
B, g = 3**92378, 3**M
A, S, D = (B-g)//2, (B+g)//2, B*g

def require(condition, report):
    if not condition:
        raise ValueError(report)

def exact(n, d):
    q, r = divmod(n, d)
    require(not r, "inexact native quotient")
    return q

def digest(n):
    return sha256(format(n, "x").encode()).hexdigest()

@cache
def cyclo(n):
    ds = {d for j in range(1, isqrt(n)+1) if n%j == 0 for d in (j, n//j)}
    return exact(3**n-1, prod(cyclo(d) for d in ds if d != n))

def strip3(n):
    while n%3 == 0:
        n //= 3
    return n

def data(U, d, t):
    require(d > 0 and t > 0 and d*t == S and U%13 and U%3 == 2,
            "literal plus product and receiver units")
    K = 26*U
    J = t*t-169*d*d
    X, Y = K*t*t-169*D, K*d*d-D
    require(J and J%13 and X%169 and X%13 == 0 and Y%13,
            "native 13 saturation before factor generation")
    require(d*d*X-t*t*Y == D*J, "two typed dividends")
    return K, J, X, Y

def generate(U, d, t):
    """Supply no direction, stock factorization, or norm product."""
    K, J, X, Y = data(U, d, t)
    delta = (K+J)**2-4*X
    if X <= 0 or Y <= 0 or delta < 0:
        return None
    s = isqrt(delta)
    if s*s != delta or (K+J-s)%2:
        return None
    roots = ((K+J-s)//2, (K+J+s)//2)
    P, = (root for root in roots if root%13 == 0)
    R = K-P
    b2 = P-t*t
    if b2 <= 0 or R <= 0 or R%169 or R%2197 == 0:
        return None
    b = isqrt(b2)
    if b*b != b2 or A%b or b%13 == 0:
        return None
    a = A//b
    if R != 169*(a*a+d*d):
        return None
    L, T = b-13*a, t-13*d
    if (3*L+2*T)%26 or (3*T-2*L)%26:
        return None
    return a, b

def endpoints(product, lo, hi):
    def cut(z, up):
        r = isqrt(z*z+52*product)
        return (z+r+int(up and r*r != z*z+52*product)+int(up))//2
    start, end = cut(lo, True), cut(hi, False)
    f = lambda x,z: x*x-13*product-z*x
    require(f(start-1,lo) < 0 <= f(start,lo) and f(end,hi) <= 0 < f(end+1,hi),
            "original endpoint seams")
    return start, end

def native(U, a, b, d, t, N, F, G, tau):
    require(a*b == A and all(x > 0 for x in (a,b,d,t)), "positive original axes")
    require(exact(d,3**(M-tau)*G)*exact(t,3**tau*F) == N, "literal ek=N")
    require((U%64,U%3) == (27,2) and B < U and U*U <= 2*B*B+25,
            "ordinary height and both heads")
    L, T = b-13*a, t-13*d
    K = 26*U
    W = isqrt(K-26*B-1)
    b0,b1 = endpoints(A,1,W)
    t0,t1 = endpoints(S,-W,-1)
    require(b0 <= b <= b1 and t0 <= t <= t1 and 1 <= L <= W and -W <= T <= -1,
            "both directed original endpoint cuts")
    require(L*L+T*T == K-26*B and
            (b+13*a)**2-L*L == 52*A and (t+13*d)**2-T*T == 52*S,
            "both square differences and fixed energy")
    x,y = exact(3*L+2*T,26), exact(3*T-2*L,26)
    p,q,r,s = ((x,y),(x+3*a,y-2*a),(x+2*d,y+3*d),(x+3*a+2*d,y-2*a+3*d))
    def gauss(v,w):
        return 2*(v[0]*w[0]-v[1]*w[1]),2*(v[0]*w[1]+v[1]*w[0])
    m,n = gauss(p,s),gauss(q,r)
    require(sum(x*x for x in m) == U*U-B*B and sum(x*x for x in n) == U*U-g*g
            and tuple(v-u for u,v in zip(m,n)) == (24*a*d,10*a*d), "both signed norms")
    require(all((U*U-pow(3,E,p))%p for E in (20748,45220,13260,184756,15708,20020,12540)
                for p in (7,11,19,23,31,101399)), "all 42 inert tests")
    return b0,b1

def inventory(U, a, b, d, t, b_box, tau):
    K,J,X,Y = data(U,d,t)
    P,R = b*b+t*t,169*(a*a+d*d)
    hp,hm = gcd(b,t),gcd(a,d)
    mplus,mminus = exact(P,hp*hp),exact(R,169*hm*hm)
    nplus,nminus = exact(mplus,13),mminus
    Q = nplus*nminus
    sigma = hp*hm
    cc = 13**3*sigma*sigma
    require(P+R == K and X == P*(R+J) and 169*Y == R*(P-J), "exact oriented factorization")
    require(P*R == cc*Q == X-J*P, "affine inverse of the product")
    require((X-cc*Q)%J == 0 and (X-cc*Q)//J == P, "affine readback")
    require(gcd(nplus,nminus) == 1 and gcd(Q,39*K) == 1 and X%nplus == Y%nminus == 0,
            "exact normalized typed divisibility")
    require((K*b*b+169*D)%mplus == (K*a*a+D)%mminus == 0, "both full original reciprocal gates")
    require(B*B <= 13*sigma*sigma*Q <= U*U, "scale band")
    require([j for j in {tau,M-tau} if B*B <= 13*3**(2*j)*Q <= U*U] == [M-tau],
            "wrong original ternary scale excluded")
    overlap = strip3(gcd(X,Y))
    require(overlap == strip3(gcd(X,J)) == 1, "real fixed-plus support separation")
    require((gcd(Q,X),gcd(Q,Y)) == (nplus,nminus), "factorization-free typed split")
    p0,p1 = (x*x+t*t for x in b_box)
    lower,upper = sorted((X-J*p0,X-J*p1))
    c0 = gcd(cc,abs(J))
    modulus = exact(abs(J),c0)
    residue = exact(X,c0)*pow(exact(cc,c0),-1,modulus)%modulus
    require(-(-lower//cc) <= Q <= upper//cc and Q%modulus == residue, "exact signed affine cut")
    return nplus,nminus,Q,X,Y,modulus

def main(path):
    raw = Path(path).read_bytes()
    require(sha256(raw).hexdigest() == SHA and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == BLOB,
            "immutable original #2217 source")
    with redirect_stdout(StringIO()):
        source = run_path(path)
    U,a,b,d,t = (source[k] for k in ("U","a","b","d","e"))
    require(U%2**32 == 3605247835 and A%169 and A%13 == 0 and S%13 and gcd(A,S) == g,
            "original receiver and literal 13 ownership")
    F,G = cyclo(15504),exact(cyclo(139536),5302369)
    N = exact(S,g*F*G)
    tau = M-13
    require(generate(U,d,t) == (a,b), "generation of actual original direction")
    wrong = U+384
    require((wrong%64,wrong%3) == (27,2) and wrong*wrong <= 2*B*B+25
            and generate(wrong,d,t) is None, "different ordinary-height headed energy rejected")
    nplus,nminus,Q,X,Y,modulus = inventory(U,a,b,d,t,native(U,a,b,d,t,N,F,G,tau),tau)
    require(X%nminus and Y%nplus and 13*nminus+169*3**26*nplus != 26*U,
            "native swapped typed split fails")
    remove,add = 409*61561*49637281,10512289*129349873
    aa,bb = exact(a,remove)*add,exact(b,add)*remove
    own = exact(169*(aa*aa+d*d)+bb*bb+t*t,26)
    require(own%2**32 == 2408154075 and own != U and generate(own,d,t) == (aa,bb),
            "actual nonunit stock at its own energy")
    cp,cm,otherQ,XX,YY,_ = inventory(own,aa,bb,d,t,native(own,aa,bb,d,t,N,F,G,tau),tau)
    require(otherQ != Q and X*Y%otherQ, "own norm product rejected at fixed target")
    require(t%97 == cm%97 == YY%97 == 0 and XX%97 and d%97, "97 belongs only to the minus side")
    fake = next(d0 for j in (1,2,3) if gcd(d0:=d+j*(cm//97),cm)==1 and (d0*d0-d*d)%cm)
    require((fake*fake*t*t-S*S)%cm == 0 and (26*own*fake*fake-D)%cm,
            "false projected unit address rejected by original minus gate")
    print(dumps({"fixed_U_tag": U%2**32, "own_U_tag": own%2**32,
                 "fixed_Q_sha256": digest(Q), "own_Q_sha256": digest(otherQ),
                 "overlap_away_from_3": 1, "affine_modulus_bits": modulus.bit_length(),
                 "scale_depth": M-tau, "false_nonunit_projection_prime": 97,
                 "direction_count": 1, "swapped": "rejected", "wrong_headed_energy": "rejected"},
                sort_keys=True,separators=(",",":")))

if __name__ == "__main__":
    main(argv[1])
