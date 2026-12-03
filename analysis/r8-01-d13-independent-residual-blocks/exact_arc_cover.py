#!/usr/bin/env python3
"""Exact D7 angular cover for the frozen R8-01 circle.

Standard library only.  This is a geometric obstruction to trying to rule
out every mixed R-support by the physical endpoints.  It does NOT certify
the two remaining square roots or either original stock allocation.

No R factor is searched for, produced, assumed squarefree, or supplied.
The universal statement for each r|R is proved in TWO_SUPPORT_THEOREMS.md.
"""
from argparse import ArgumentParser
from functools import cache, cmp_to_key
from fractions import Fraction
from hashlib import sha256
from json import loads, dumps
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter

if not __debug__:
    raise SystemExit('Run without -O: exact assertions are the certificate.')

PINS = {
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
}
KNOWN_D7_PRIMES = (5, 53, 1697, 4289, 5501, 87613, 5301533)
D7 = 4928280609526098125606605


def exact(n, d):
    q, r = divmod(n, d)
    assert r == 0
    return q


def hx(n):
    return sha256(format(n, 'x').encode()).hexdigest()


def mul(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])


def conj(z):
    return z[0], -z[1]


def norm(z):
    return z[0]*z[0]+z[1]*z[1]


def div_exact(z, w):
    num = mul(z, conj(w))
    den = norm(w)
    return exact(num[0], den), exact(num[1], den)


def gaussian_gcd(z, w):
    while w != (0, 0):
        num = mul(z, conj(w))
        den = norm(w)
        quot = tuple((2*x+den)//(2*den) for x in num)
        qw = mul(quot, w)
        rem = z[0]-qw[0], z[1]-qw[1]
        assert norm(rem) < norm(w)
        z, w = w, rem
    return z


@cache
def cyclotomic_at_3(n):
    ds = set()
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            ds.add(d)
            ds.add(n//d)
    denominator = prod(cyclotomic_at_3(d) for d in sorted(ds) if d < n)
    return exact(3**n-1, denominator)


def trace_floor_ceil(Q, S):
    """Exact bounds for (sqrt(Q)+sqrt(Q+52 S))/2, without floats."""
    def at_most(x):
        t = x*x-13*S
        return t <= 0 or t*t <= Q*x*x
    z = (isqrt(Q)+isqrt(Q+52*S))//2
    while at_most(z+1):
        z += 1
    while not at_most(z):
        z -= 1
    t = z*z-13*S
    is_integer = t >= 0 and t*t == Q*z*z
    assert at_most(z) and not at_most(z+1)
    return z, z if is_integer else z+1


def inputs(directory):
    raw = {name: (directory/name).read_bytes() for name in PINS}
    assert {name: sha256(data).hexdigest() for name, data in raw.items()} == PINS
    row = loads(raw['axes.json'])[0]
    B, g = 3**92378, 3**22610
    A, S = (B-g)//2, (B+g)//2
    a = int(row['a_hex'], 16)
    b = exact(A, a)
    d = row['q'] * 3**row['ell'] * prod(cyclotomic_at_3(j) for j in row['J'])
    t = exact(S, d)
    U = exact(169*a*a+b*b+169*d*d+t*t, 26)
    assert hx(U) == '484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf'
    assert U % 2**32 == 1694572635
    L, T = b-13*a, t-13*d
    sigma = 26*(U-B)
    assert L*L+T*T == sigma
    C = exact(sigma, 676)
    u, v = exact(5*L+12*T, 338), exact(5*T-12*L, 338)
    assert norm((u,v)) == C and gcd(u,v) == 1
    assert u % 2 == 1 and v % 4 == 2
    assert prod(KNOWN_D7_PRIMES) == D7
    for p in KNOWN_D7_PRIMES:
        # Verification of the seven already-supplied small prime certificates;
        # this is not a search for factors of R.
        assert p % 4 == 1 and all(p % k for k in range(2,isqrt(p)+1))
    R = exact(C,D7)
    assert gcd(R,A*S*D7) == 1
    assert gcd(C,13*S) == 1
    assert hx(R) == 'a0f276f2c644f57abc3f4a4a918fc44c63fe7c159d55c666268e47ae9146b9e2'
    L0,L1 = [int(x,16) for x in loads(raw['bridge_case.json'])['bridge']]
    assert L < L0 < L1 < 0 < T
    t0 = trace_floor_ceil(sigma-L0*L0,S)[1]
    t1 = trace_floor_ceil(sigma-L1*L1,S)[0]
    assert hx(t0) == '5a21493be1eec9651aeba00aa72b5e931d6f92eb241d855eba391da88c9d2a69'
    assert hx(t1) == '182258dcf2cf08595543836c6755483a020558518c9a4b5753350d388b9b2bf9'
    return dict(A=A,S=S,U=U,sigma=sigma,C=C,R=R,u=u,v=v,L=L,T=T,L0=L0,L1=L1,t0=t0,t1=t1)


def determinant(z,w):
    return z[0]*w[1]-z[1]*w[0]


def dot(z,w):
    return z[0]*w[0]+z[1]*w[1]


def direction_compare(a,b):
    cross = determinant(a['direction'],b['direction'])
    assert cross != 0
    return -1 if cross > 0 else 1


def main(directory):
    began = perf_counter()
    X=inputs(directory)
    beta=X['u'],X['v']
    directions=[]
    for mask in range(128):
        q=prod(p for j,p in enumerate(KNOWN_D7_PRIMES) if (mask>>j)&1)
        gamma=gaussian_gcd((beta[0]%q,beta[1]%q),(q,0))
        assert norm(gamma)==q
        # Direction of bar(gamma)/gamma, considered modulo pi.
        a,b=gamma
        z=a*a-b*b,-2*a*b
        assert norm(z)==q*q
        if z[1]<0 or (z[1]==0 and z[0]<0):
            z=-z[0],-z[1]
        assert z[1]>0 or (z[1]==0 and z[0]>0)
        directions.append(dict(mask=mask,q=q,gamma=gamma,direction=z))
    directions.sort(key=cmp_to_key(direction_compare))
    assert directions[0]['mask']==0
    maximum=None
    for j,record in enumerate(directions):
        left=record['direction']
        right_record=directions[(j+1)%128]
        right=right_record['direction']
        if j==127:
            right=-right[0],-right[1]
        cross=determinant(left,right)
        product=dot(left,right)
        assert cross>0 and product>16*cross
        ratio=Fraction(cross,product)
        edge=dict(left=record['mask'],right=right_record['mask'],tan_gap_numerator=ratio.numerator,tan_gap_denominator=ratio.denominator)
        if maximum is None or ratio>maximum[0]:
            maximum=ratio,edge
    assert (maximum[1]['left'],maximum[1]['right'])==(95,32)

    # A genuine inner arc, discarding a full 1/16 of the L-width at each end.
    inset=(X['L1']-X['L0']+15)//16
    lo,hi=X['L0']+inset,X['L1']-inset
    assert X['L0']<lo<hi<X['L1']<0
    a,b=-lo,-hi
    Qhi=X['sigma']-b*b
    D=257*a*a-X['sigma']-255*b*b
    assert Qhi>0 and 256*X['sigma']>257*b*b
    assert D>0 and D*D>1024*b*b*Qhi
    # These two inequalities prove width(inner arc)>arctan(1/16).
    # The next ones retain the literal, already-rounded physical t endpoints.
    assert X['t0']**2>13*X['S'] and X['t1']**2>13*X['S']
    assert (X['t0']**2-13*X['S'])**2 < (X['sigma']-lo*lo)*X['t0']**2
    assert (X['t1']**2-13*X['S'])**2 > (X['sigma']-hi*hi)*X['t1']**2

    gammaD=gaussian_gcd((beta[0]%D7,beta[1]%D7),(D7,0))
    gammaR=div_exact(beta,gammaD)
    assert norm(gammaD)==D7 and norm(gammaR)==X['R']
    seeds=[('r=1',beta,1),('r=R',mul(gammaD,conj(gammaR)),X['R'])]
    iota=(-X['L']*pow(X['T'],-1,X['R']))%X['R']
    assert (iota*iota+1)%X['R']==0
    control=[]
    for label,seed,r in seeds:
        hits=[]
        for item in directions:
            target=mul(div_exact(seed,item['gamma']),conj(item['gamma']))
            L=10*target[0]-24*target[1]
            T=24*target[0]+10*target[1]
            if T<0:
                target=-target[0],-target[1]
                L,T=-L,-T
            assert T>0 and norm(target)==X['C']
            assert target[0]%2==1 and target[1]%4==2
            assert (3*L+2*T)%26==(3*T-2*L)%26==0
            assert L*L+T*T==X['sigma']
            # The two ordinary residual projections are unchanged by D7.
            assert gcd(X['R'],L+iota*T)==X['R']//r
            assert gcd(X['R'],L-iota*T)==r
            if lo<L<hi:
                assert (X['t0']**2-13*X['S'])**2<T*T*X['t0']**2
                assert (X['t1']**2-13*X['S'])**2>T*T*X['t1']**2
                radA=L*L+52*X['A']
                radS=T*T+52*X['S']
                hit=dict(mask=item['mask'],q=item['q'],L_hex_sha256=hx(L),T_hex_sha256=hx(T),A_radicand_mod11=radA%11,S_radicand_mod11=radS%11,A_radicand_mod23=radA%23,S_radicand_mod23=radS%23)
                hits.append(hit)
        assert hits
        control.append(dict(seed=label,strict_inner_arc_hits=hits))

    return dict(
        scope='For every divisor r of the actual R, a genuine D7 flip enters both original physical windows; no M/V square or J stock claim.',
        input_pins=PINS,receiver_tag=X['U']%2**32,receiver_hex_sha256=hx(X['U']),R_hex_sha256=hx(X['R']),
        direction_count=128,directions=[dict(mask=d['mask'],q=str(d['q']),x=str(d['direction'][0]),y=str(d['direction'][1])) for d in directions],
        maximum_gap=maximum[1],strict_gap_bound='tan(gap)<1/16 for all 128 cyclic gaps',
        inner_arc=dict(inset='ceil((L1-L0)/16)',lo_hex_sha256=hx(lo),hi_hex_sha256=hx(hi),width_bound='width>arctan(1/16)',literal_t0_hex_sha256=hx(X['t0']),literal_t1_hex_sha256=hx(X['t1']),all_four_integer_inequalities=True),
        original_controls=control,
        all_r_factors_enumerated=False,new_proper_R_factor=None,new_full_original_axis=None,
        elapsed_seconds=round(perf_counter()-began,6))


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parent/'fixed_inputs')
    parser.add_argument('--receipt',type=Path)
    args=parser.parse_args()
    result=main(args.inputs)
    text=dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.receipt:
        args.receipt.write_text(text)
    print(text,end='')
