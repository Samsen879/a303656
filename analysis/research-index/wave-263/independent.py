"""Reconstruct the four certificates from pinned input data."""
from ast import Assign, Name, literal_eval, parse
from fractions import Fraction
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SOURCES = HERE / "sources"
ROWS = (73, 1181, 29, 5501, 53, 956353, 5301533)
EXPONENTS = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
INERT = (7, 11, 19, 23, 31, 101399)


def values(pr, file, fields, parse_power=False):
    out = {}
    for node in parse((SOURCES / str(pr) / file).read_text()).body:
        if isinstance(node, Assign) and len(node.targets) == 1 and isinstance(node.targets[0], Name):
            name = node.targets[0].id
            if name in fields:
                if parse_power:
                    # The only loaded values are 3^n times a literal hex core.
                    n = literal_eval(node.value.left.right)
                    assert literal_eval(node.value.left.left) == 3
                    h = literal_eval(node.value.right.args[0])
                    assert literal_eval(node.value.right.args[1]) == 16
                    out[name] = 3**n * int(h, 16)
                else:
                    out[name] = literal_eval(node.value)
    assert out.keys() == set(fields)
    return out


def rational_add(P, Q, n, a):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    X, Y = Q
    if x == X and (y + Y) % n == 0:
        return None
    if x == X:
        assert y == Y
        num, den = 3*x*x+a, 2*y
    else:
        num, den = Y-y, X-x
    assert gcd(den, n) == 1
    slope = num * pow(den, -1, n) % n
    z = (slope*slope-x-X) % n
    return z, (slope*(x-z)-y) % n


def multiply_right(P, k, n, a):
    Q = None
    while k:
        if k & 1:
            Q = rational_add(Q, P, n, a)
        k >>= 1
        if k:
            P = rational_add(P, P, n, a)
    return Q


def quadratic_parameters():
    c, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
    assert rem == 0 and c.bit_length() == 832
    r, rem = divmod(25000**2*(3**113-7986363)+8*5**70+1, 9)
    assert rem == 0
    return 39929*c, r


def verify_ecpp_and_row():
    data = values(2212, "verify_second_row.py", ("P", "chain", "R"))
    prime = n = data["P"]
    assert prime.bit_length() == 312 and len(data["chain"]) == 11
    for trace, cofactor, a, x, y in data["chain"]:
        q, rem = divmod(n+1-trace, cofactor)
        assert rem == 0 and 1 < q < n and gcd(n, 6) == 1 and trace**2 < 4*n
        assert q > (isqrt(isqrt(n))+2)**2
        b = (y*y-x*x*x-a*x) % n
        assert gcd(4*a**3+27*b*b, n) == 1
        point = (x%n, y%n)
        after = multiply_right(point, cofactor, n, a)
        assert after is not None
        assert (after[1]**2-after[0]**3-a*after[0]-b) % n == 0
        assert multiply_right(after, q, n, a) is None
        n = q
    assert n == 97605735589 and all(n % j for j in range(2, isqrt(n)+1))

    T, r = quadratic_parameters()
    R = data["R"]
    assert R < r < prime and (R*R-T) % r == 0
    a, b = 1, 0
    old_a, old_b = 0, 1
    # Use exact convergent numerators and denominators, as well as their
    # signed residuals, for the pivotal row rather than assuming its norm.
    M, Q = -R, r
    for _ in range(19837):
        k = (isqrt(T)+M)//Q
        a, old_a = k*a+old_a, a
        b, old_b = k*b+old_b, b
        M = k*Q-M
        Q, rem = divmod(T-M*M, Q)
        assert rem == 0
    p = a*r+R*b
    assert gcd(p, b) == 1 and p*p-T*b*b == -Q*r
    F = 43*16529*537916807*9060717060569
    assert Q == F*prime and 1 <= F < r < prime and Q % prime**2 != 0
    assert b.bit_length() == 34158 and Q.bit_length() == 404
    print("2212: 11 independent ECPP stages, 312-bit prime at valuation one, signed primitive norm verified.")


def full_continued():
    T, r = quadratic_parameters()
    fields = values(2212, "verify_larger_cap.py", ("P", "roots"))
    ps = (3, 37, 41, 1627, 67362697, fields["P"])
    assert prod(ps) == r and len(set(ps)) == len(ps)
    orient = []
    for vector in product((0, 1, -1), repeat=6):
        D = prod(p for p, f in zip(ps, vector) if f)
        R = sum((D//p)*pow(D//p,-1,p)*f*u for p, f, u in
                zip(ps,vector,fields["roots"]) if f) % D
        j = 0
        for i, f in enumerate(vector):
            if f:
                j = 3**i+2*j+(f == -1)
        orient.append((j,D,R))
    orient.sort()
    assert [j for j, _, _ in orient] == list(range(729))
    text = f"{T} {r} {len(orient)}\n" + "".join(f"{D} {R}\n" for _,D,R in orient)
    with TemporaryDirectory(prefix="wave263-") as temp:
        exe = Path(temp)/"cf"
        run(["g++", "-O3", "-std=c++17", str(HERE/"continued.cpp"), "-lgmpxx", "-lgmp", "-o", str(exe)], check=True)
        out = run([str(exe)], input=text, capture_output=True, text=True, check=True).stdout.splitlines()
    assert out[-1] == "counts 17177783 24 21"
    hits = [tuple(map(int, s.split())) for s in out[:-1]]
    e = 695397421250440249059968521511
    current = [(j,i) for j,i,D,n,ok in hits if ok and n<D*e*e]
    next_ = [(j,i) for j,i,D,n,ok in hits if ok and n<D*(e+1)**2]
    assert current == [(676,20173), (715,19836)]
    assert next_ == current+[(727,13476)]
    print("2212: all 17,177,783 convergents, 729 sectors, 24/21 hits, and exact successor boundary rebuilt with GMP.")


@cache
def mobius(n):
    factors = 0
    for p in range(2,isqrt(n)+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            factors += 1
    return (-1)**(factors + (n > 1))


@cache
def cyclo(n):
    ds = [j for j in range(1,isqrt(n)+1) if n%j==0]
    ds += [n//j for j in ds if j*j<n]
    num, den = (prod(3**d-1 for d in ds if mobius(n//d)==sign) for sign in (1,-1))
    q, rem = divmod(num,den)
    assert rem==0
    return q


def d_star():
    num = 23676985187207678801*prod(cyclo(j) for j in
        (272,304,816,2448,2736,8208,139536))
    q, rem = divmod(num, 1155979998277555969873265235621575441)
    assert rem == 0
    return q


def norm(P):
    return P[0]*P[0]+P[1]*P[1]


def gauss(P,Q):
    x,y=P
    a,b=Q
    return x*a-y*b,x*b+y*a


def gadd(P,Q):
    return P[0]+Q[0],P[1]+Q[1]


def row_reads(U):
    for p in ROWS+INERT:
        assert p>1 and all(p % j for j in range(2,isqrt(p)+1))
    out = []
    for p in ROWS:
        row = []
        for exponent in EXPONENTS:
            m=p*p
            diff=(pow(U,2,m)-pow(3,exponent,m))%m
            assert diff != 0
            row.append(int(diff%p==0))
        out.append(row)
    assert all((pow(U,2,p)-pow(3,e,p))%p for p in INERT for e in EXPONENTS)
    return out


def verify_literal_d13():
    vals = values(2217,"literal_five13.py",("a","d"),parse_power=True)
    a,d=vals["a"],vals["d"]
    d0=d_star()
    assert d*5641553==3**13*d0
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    b,br=divmod(A,a)
    e,er=divmod(S,d)
    assert br==er==0 and min(a,b,d,e)>0
    assert a%3**22610==0 and a%3**22611 and a%169==130
    assert A%13==0 and A%169 and S%13 and (a%2,b%2,d%2,e%2)==(0,0,1,1)
    assert b%13==8*e%13 and (a//13)*S%13==5*(A//13)*d%13
    P=(3,-2)
    shift_a=gauss(P,(a,0))
    shift_d=gauss(P,(0,d))
    coords=gauss(P,(b-13*a,e-13*d))
    assert all(v%26==0 for v in coords)
    X=tuple(v//26 for v in coords)
    Y=gadd(X,gadd(shift_a,shift_d))
    Z=gadd(X,shift_a)
    W=gadd(X,shift_d)
    U = B+2*norm(X)
    assert norm(Y)-norm(X)==B and norm(W)-norm(Z)==C
    for l,r,target in ((X,Y,B),(Z,W,C)):
        yz=gauss(l,r)
        assert norm((2*yz[0],2*yz[1]))==U*U-target*target
    H=25+B*B
    n=25+U*U
    assert H<n<=2*H and n*10000//H==16280
    assert (U%64,U%3,U%2**32)==(27,2,3605247835)
    assert sha256(format(U,"x").encode()).hexdigest()=="5af84ac3bdfdb7b95df77b4a127009fb74728b4fb8e32160a06d2368bb60587c"
    reads=row_reads(U)
    for j,p in enumerate(ROWS,1):
        assert reads[j-1]==[0 if p in (1181,5301533) else (i&j).bit_count()%2 for i in range(1,8)]
    print("2217: independent d-star factor, original signed orientation, both Gaussian norms, five rows and 42 inert reads verified.")


def pell_matrix(n,m=None):
    # Multiplication by gamma on the coefficient vector is a 2-by-2 matrix.
    def compose(A,B):
        out=tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) for i,j in product(range(2),repeat=2))
        return tuple(v%m for v in out) if m else out
    x,z=39480499,2496966
    A=(x,250*z,z,x)
    B=(1,0,0,1)
    while n:
        if n&1:
            B=compose(B,A)
        A=compose(A,A)
        n>>=1
    return B[0],B[2]


def gauss_gcd(A,B):
    def near(x,n):
        return (2*x+n)//(2*n)
    while B!=(0,0):
        n=norm(B)
        q=gauss(A,(B[0],-B[1]))
        d=gauss(tuple(near(x,n) for x in q), B)
        A,B=B,(A[0]-d[0],A[1]-d[1])
    return A


def verify_h91():
    E,S=(values(2218,"check.py",("E","S"))[x] for x in ("E","S"))
    ps=(13,31,19,41)
    orders=[]
    tables={}
    def F(k,q):
        return (10*q+2)**2-(10*q+2-k)**2+1-4*q
    for p in ps:
        phases=[pell_matrix(n,p) for n in range(1,2*(p+1))]
        d=phases.index((1,0))+1
        orders.append(d)
        assert all(pell_matrix(j,p)[1]**2%p == pell_matrix(j%6,p)[1]**2%p for j in range(6*d))
        sq={x*x%p for x in range(p)}
        tables[p]=[[F(k,pell_matrix(j,p)[1]**2)%p in sq for j in range(6)]
                   for k in range(p)]
    combined=[]
    for k in range(prod(ps)):
        phases=[j for j in range(6) if all(tables[p][k%p][j] for p in ps)]
        combined.append(phases)
    assert sum(map(bool,combined))==75438
    assert sum(0 in e for e in combined)==23562
    assert prod(ps)-75438==238499 and not combined[12] and all(any(tables[p][12][j] for j in range(6)) for p in ps)
    assert E%6==S%6==0
    x,z=pell_matrix(8)
    assert x*x-250*z*z==1
    q=z*z
    W=100*q*q+36*q+5
    root=pow(2,(W-1)//4,W)
    assert (root*root+1)%W==0
    g=gauss_gcd((W,0),(root,1))
    assert norm(g)==W
    a,b=sorted(map(abs,g),reverse=True)
    observed={}
    for A,B in ((a,b),(-a,b),(b,a)):
        k=10*q+2-A
        assert (10*q+2-k)**2+B*B==W
        observed[k%prod(ps)] = k
    assert set(observed)=={193827,73374,279256}
    assert not any(tables[13][observed[k]%13][0] for k in (193827,73374))
    k=observed[279256]
    assert all(tables[p][k%p][0] for p in ps)
    # Verify the stored progression generators are scalar modulo 17, so all
    # their integer powers and products remain scalar.
    assert pell_matrix(E,17)[1]==pell_matrix(S,17)[1]==0
    assert F(k,0)%17==5 and pow(5,8,17)==16
    print("2218: shared six-phase full k census, excluded 238499/313937, frozen 23562, and three gamma^8 Gaussian controls verified.")


def verify_min_three():
    J=(3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,612,646,
       684,969,1368,1836,2052,2907,3672,7752,8721,23256)
    G=((918,1),(1026,-1),(5814,-1),(17442,1))
    a=2*3**21088*956353*18445783*prod(cyclo(j) for j in J)
    a*=prod(gcd(cyclo(j),3**(j//6)+1+sgn*3**((j//6+1)//2)) for j,sgn in G)
    B,C=3**92378,3**22610
    S=(B+C)//2
    b,rem=divmod((B-C)//2,a)
    assert rem==0
    stock=(cyclo(272)//17,cyclo(2448)//1326817,cyclo(139536))
    refinements=((23229617,5641553),(4269313,),(5302369,))
    d0=d_star()
    core=d0//prod(gcd(d0,q) for q in stock)
    assert prod(gcd(d0,q) for q in stock)*core==d0
    families=[]
    for q, fs in zip(stock,refinements):
        tail, rem=divmod(q,prod(fs))
        assert rem==0
        atoms=fs+(tail,)
        options=[(1,0),(q,0)]
        options += [(prod(v for v,take in zip(atoms,flags) if take),1)
                    for flags in product((0,1),repeat=len(atoms))]
        families.append(options)
    best={}
    H=25+B*B
    for choices in product(*families):
        d=core*prod(x for x,_ in choices)
        e,rem=divmod(S,d)
        assert rem==0
        U,rem=divmod(a*a+b*b+d*d+e*e,2)
        if rem or U%64!=27 or U%3!=2 or not H<25+U*U<=2*H:
            continue
        cost=sum(c for _,c in choices)
        best[d,U]=min(cost,best.get((d,U),cost))
    assert len(best)==3
    ledger=sorted((cost,U%2**32, (pow(U,2,73**2)-pow(3,EXPONENTS[0],73**2))%73**2)
                  for (_,U),cost in best.items())
    assert ledger[:2]==[(2,758506715,90),(2,2069252827,66)]
    (d,U),= [hit for hit,cost in best.items() if cost==3]
    assert d==d0 and U%2**32==2228068315
    assert sha256(format(U,"x").encode()).hexdigest()=="6e8d3c81ed3106733862a1b2afb3c02e37de4f5694d93ee1cf2a27bf36b78ee3"
    e=S//d
    reads=row_reads(U)
    assert reads==[[(i&j).bit_count()%2 for i in range(1,8)] for j in range(1,8)]
    R=(b*b+d*d-a*a-e*e)//2
    assert R*R+(b*e-a*d)**2==U*U-B*B and R*R+(b*e+a*d)**2==U*U-C*C
    print("2220: direct Cartesian replay gives exactly two cost-two row-73 failures and one all-row cost-three witness.")


if __name__=="__main__":
    verify_ecpp_and_row()
    if "--full" in argv:
        full_continued()
    verify_literal_d13()
    verify_h91()
    verify_min_three()
