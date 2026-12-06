"""R8-02 root reference: literal source reconstruction, no imported verifier."""
from ast import literal_eval
from functools import cache
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import json

PINS = {
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
}
SOURCE = Path(__file__).resolve().parent/'fixed_inputs'

def exact(n, d):
    q, r = divmod(n, d)
    if r:
        raise ArithmeticError('Non-exact quotient')
    return q

def hs(n):
    return sha256(format(n, 'x').encode()).hexdigest()

def val(n, p):
    if n == 0:
        return None
    n = abs(n)
    # Exponential then binary power search, avoiding thousands of divisions.
    lo, hi = 0, 1
    while n % (p**hi) == 0:
        lo, hi = hi, 2*hi
    while hi-lo > 1:
        mid = (lo+hi)//2
        if n % (p**mid) == 0:
            lo = mid
        else:
            hi = mid
    return lo

@cache
def cyclo(n):
    """Phi_n(3), independently using the squarefree Mobius product."""
    ps, r, p = [], n, 2
    while p*p <= r:
        if r % p == 0:
            ps.append(p)
            while r % p == 0:
                r //= p
        p += 1
    if r > 1:
        ps.append(r)
    up, down = 1, 1
    for mask in range(1 << len(ps)):
        d = prod(ps[i] for i in range(len(ps)) if mask >> i & 1)
        factor = 3**(n//d)-1
        if mask.bit_count() & 1:
            down *= factor
        else:
            up *= factor
    return exact(up, down)

def build(source=SOURCE):
    raw = {name: (source/name).read_bytes() for name in PINS}
    for name, digest in PINS.items():
        assert sha256(raw[name]).hexdigest() == digest
    rows = json.loads(raw['axes.json'])
    bridge = json.loads(raw['bridge_case.json'])
    stock = [int(h,16)**e for h,e in literal_eval(raw['compact_stock.txt'].decode())]
    m=22610
    g,B=3**m,3**92378
    A,S=exact(B-g,2),exact(B+g,2)
    F,G=stock[34],stock[36]
    assert F == cyclo(15504) and G*5302369 == cyclo(139536)
    H=F*G
    N=exact(S,g*H)
    assert prod(stock)*g == S
    assert gcd(H,N)==gcd(F,G)==gcd(H,78)==1
    anchors=[]
    for row in rows:
        a=int(row['a_hex'],16)
        b=exact(A,a)
        d=row['q']*3**row['ell']*prod(cyclo(j) for j in row['J'])
        t=exact(S,d)
        L,M,T,V=b-13*a,b+13*a,t-13*d,t+13*d
        ux,uy=exact(3*L+2*T,26),exact(3*T-2*L,26)
        U=B+2*(ux*ux+uy*uy)
        assert hs(U)==row['expected_U_hex_sha256']
        assert L*L+T*T==26*(U-B)
        assert M*M-L*L==52*A and V*V-T*T==52*S
        anchors.append(dict(a=a,b=b,d=d,t=t,L=L,M=M,T=T,V=V,U=U))
    first=anchors[0]
    U=first['U']
    assert U%2**32==1694572635
    alpha,beta=52*A,26*(U-B)
    gamma=beta+52*S
    L0,L1=[int(h,16) for h in bridge['bridge']]
    assert first['L']<L0<L1<0
    assert 0<L1*L1<L0*L0<beta
    def endpoint(rad):
        # t(L) is the positive root of (t^2-13S)^2=rad*t^2.
        def le_root(z):
            w=z*z-13*S
            return w<0 or w*w<=rad*z*z
        q=(isqrt(rad)+isqrt(rad+52*S))//2
        assert le_root(q) and not le_root(q+2)
        if le_root(q+1):
            q+=1
        eq=(q*q>=13*S and (q*q-13*S)**2==rad*q*q)
        return q,q+(not eq)
    t0=endpoint(beta-L0*L0)[1]
    t1=endpoint(beta-L1*L1)[0]
    assert t0<=t1 and first['t']<t0
    return dict(m=m,g=g,B=B,A=A,S=S,F=F,G=G,H=H,N=N,stock=stock,
                anchors=anchors,U=U,alpha=alpha,beta=beta,gamma=gamma,
                L0=L0,L1=L1,t0=t0,t1=t1)

if __name__=='__main__':
    z=build()
    print(json.dumps({
        'pins':PINS,'receiver_tag':z['U']%2**32,'U_hex_sha256':hs(z['U']),
        'bits':{k:z[k].bit_length() for k in ['A','S','F','G','N','alpha','beta','gamma']},
        't_endpoints_hex_sha256':[hs(z['t0']),hs(z['t1'])],
        'anchor_v3':{k:val(z['anchors'][0][k],3) for k in ['a','b','d','t','L','M','T','V']},
        'v13_A_S':[val(z['A'],13),val(z['S'],13)],
    },indent=2))
