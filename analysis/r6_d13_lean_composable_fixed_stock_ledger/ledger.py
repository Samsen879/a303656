#!/usr/bin/env python3
"""Exact checker for D=13 finite stock ledgers. Python 3.10+, standard library."""
import json
import sys
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod
from typing import NamedTuple
from pathlib import Path

K = 22610
B, C = 3**92378, 3**K
A, S = (B-C)//2, (B+C)//2
AS = A*S
V = isqrt(2*B*B+25)
CAP = V*V-B*B
E = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
PANEL = (73, 1181, 29, 5501, 53, 956353, 5301533)
INERT = (7, 11, 19, 23, 31, 101399)
MARKERS = ((73, 1, 3), (956353, 6, 17), (5301533, 7, 19))
L = prod(m for _, _, m in MARKERS)
AX_HASH = "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def div(x, y):
    a, b = divmod(x, y)
    check(b == 0, "not exactly divisible")
    return a


def distinct(pairs):
    obj = dict(pairs)
    check(len(obj) == len(pairs), "repeated JSON key")
    return obj


def read_json(raw):
    return json.loads(raw, object_pairs_hook=distinct)


@cache
def cyclo(n):
    factors = {i for i in range(1,isqrt(n)+1) if n%i == 0}
    factors |= {n//i for i in factors}
    return div(3**n-1, prod(cyclo(i) for i in sorted(factors-{n})))


def bit(i, j):
    return (i&j).bit_count()%2


def shell(U, p, m):
    return tuple((U*U-pow(3,e,p**m))%p**m == 0 for e in E)


def signature(i):
    return tuple(bool(bit(i,j)) for j in range(1,8))


def exact_row(U, p, i):
    return shell(U,p,1) == signature(i) and not any(shell(U,p,2))


def endpoint(domain, proof, negative, positive, gate):
    """A minimum is certified by the two neighboring step signs."""
    lo, hi = domain
    k, band = proof
    check(type(k) is int and lo<=k<=hi, "pivot outside domain")
    check(k == lo or negative(k-1), "wrong left step sign")
    check(k == hi or positive(k), "wrong right step sign")
    if band is None:
        check(not gate(k), "nonempty gate declared empty")
        return None
    l, r = band
    check(type(l) is type(r) is int and lo<=l<=k<=r<=hi, "invalid endpoint band")
    check(gate(l) and gate(r), "rejected endpoint in band")
    check(l == lo or not gate(l-1), "omitted left endpoint")
    check(r == hi or not gate(r+1), "omitted right endpoint")
    return l, r


def join(b, m, r, n):
    return b+m*((r-b)*pow(m,-1,n)%n), m*n


def intersect(x, y):
    if x is None or y is None:
        return None
    a,b = max(x[0],y[0]), min(x[1],y[1])
    return (a,b) if a<=b else None


def covers(holes, lo, hi):
    for j in holes:
        if hi < lo:
            return True
        if j >= lo:
            if j != lo:
                return False
            lo += 1
    return hi < lo


class Stock:
    def __init__(self, row):
        self.row = row
        k, ell = row["k"], row["ell"]
        self.a = div(int(row["a_hex"],16), 3**k)
        self.d = row["q"]*prod(cyclo(j) for j in row["J"])
        self.s, self.t = div(A,self.a), div(S,self.d)
        check(self.a>0 and self.d>0 and self.a%3 and self.d%3, "bad anchors")
        check(div(self.s,3**K)%3 != 0 and div(self.t,3**K)%3 != 0, "bad 3 stock")

    def axes(self, k, ell):
        return self.a*3**k, self.d*3**ell, div(self.s,3**k), div(self.t,3**ell)

    @cache
    def raw(self, n, k):
        a,d,s,t = self.axes(k,n-k)
        return 169*a*a+t*t, 169*d*d+s*s

    def material(self, proof):
        @cache
        def z2(n):
            return (13*self.a*self.d*3**n)**2
        return endpoint((0,2*K), proof,
                        lambda n:3*z2(n)<=AS, lambda n:3*z2(n)>=AS,
                        lambda n:(z2(n)-AS)**2<=z2(n)*CAP)

    def height(self, n, proof):
        def sign(k):
            P,Q = self.raw(n,k)
            return 9*P-Q
        return endpoint((max(0,n-K),min(K,n)), proof,
                        lambda k:sign(k)<=0, lambda k:sign(k)>=0,
                        lambda k:sum(self.raw(n,k))<=26*V)

    def local(self, n, p, i, m):
        """Return (coarse address, is-flat rejection, forbidden local digits)."""
        q = p*p
        left = (169*self.a**2+self.t**2*pow(9,-n,q))%q
        right = (self.s**2+169*self.d**2*pow(9,n,q))%q
        targets = [pow(3,e,q) for e in E]
        wanted = signature(i)
        inv26 = pow(26,-1,q)
        def at(k):
            v = pow(9,k,q)
            U = (left*v+right*pow(v,-1,q))*inv26%q
            return U*U%q
        for b in range(m):
            W = at(b)
            if tuple((W-T)%p == 0 for T in targets) != wanted:
                continue
            beta = [div(T-W,p)%p for T,y in zip(targets,wanted) if y]
            eta = div(at(b+m)-W,p)%p
            if eta:
                yield b, False, {v*pow(eta,-1,p)%p for v in beta}
            else:
                yield b, 0 in beta, set()

    @cache
    def progression(self, n):
        """Represent a full diagonal by CRT progressions with at most 12 holes."""
        tables = [tuple(self.local(n,p,i,m)) for p,i,m in MARKERS]
        domain = (max(0,n-K),min(K,n))
        out = []
        for rs in product(*tables):
            b,M = 0,1
            for (r,_,_),(_,_,m) in zip(rs,MARKERS):
                b,M = join(b,M,r,m)
            check(M == L, "bad coarse period")
            lo,hi = (domain[0]-b+L-1)//L,(domain[1]-b)//L
            if lo>hi:
                continue
            holes = set()
            flat = any(z[1] for z in rs)
            for (r,_,bad),(p,_,m) in zip(rs,MARKERS):
                check(hi-lo<p, "address interval exceeds one-prime precision")
                a,s = div(b-r,m),div(L,m)
                for v in bad:
                    j = lo+(((v-a)*pow(s,-1,p)-lo)%p)
                    if j<=hi:
                        holes.add(j)
            out.append((b,flat,tuple(sorted(holes))))
        return tuple(sorted(out))

    def rejected(self, n, band):
        if band is None:
            return True
        return all(flat or covers(holes, (band[0]-b+L-1)//L, (band[1]-b)//L)
                   for b,flat,holes in self.progression(n))

    def count(self, n, band):
        """(coarse, exact), intersecting at most one run per coarse class."""
        if band is None:
            return 0,0
        coarse = fine = 0
        for b,flat,holes in self.progression(n):
            lo,hi = (band[0]-b+L-1)//L,(band[1]-b)//L
            if lo<=hi:
                coarse += hi-lo+1
                if not flat:
                    fine += hi-lo+1-sum(lo<=j<=hi for j in holes)
        return coarse,fine

    def literal(self, k, ell):
        a,d,s,t = self.axes(k,ell)
        U = div(sum(self.raw(k+ell,k)),26)
        check(B<U<=V and U%64 == 27 and U%3 == 2, "literal physical gate")
        check((k,ell) == (self.row["k"],self.row["ell"]), "wrong pinned point")
        check(sha256(format(U,"x").encode()).hexdigest() ==
              self.row["expected_U_hex_sha256"], "wrong literal U")
        x = div(3*(s-13*a)+2*(t-13*d),26)
        y = div(-2*(s-13*a)+3*(t-13*d),26)
        def mul(z,w):
            return 2*(z[0]*w[0]-z[1]*w[1]),2*(z[0]*w[1]+z[1]*w[0])
        minus = mul((x,y),(x+3*a+2*d,y-2*a+3*d))
        plus = mul((x+3*a,y-2*a),(x+2*d,y+3*d))
        check(sum(v*v for v in minus) == U*U-B*B, "wrong minus output")
        check(sum(v*v for v in plus) == U*U-C*C, "wrong plus output")
        check((plus[0]-minus[0],plus[1]-minus[1]) == (24*a*d,10*a*d), "wrong orientation")
        check(all(exact_row(U,p,i) for i,p in enumerate(PANEL,1)), "wrong literal marker row")
        check(not any(any(shell(U,p,1)) for p in INERT), "wrong literal inert row")
        return U%2**32


def load_axes(path):
    raw = Path(path).read_bytes()
    check(sha256(raw).hexdigest() == AX_HASH, "unexpected axes SHA-256")
    return read_json(raw)


def validate_constants():
    check(AS%169 != 0 and 9*CAP<64*AS, "native strict-height or material gap guard")
    check(V*V<=2*B*B+25<(V+1)**2, "wrong native cap")
    for p in PANEL+INERT:
        check(p>1 and all(p%d for d in range(2,isqrt(p)+1)), "composite row prime")
    for p,i,m in MARKERS:
        check(pow(81,m,p) == 1 and all(pow(81,j,p) != 1 for j in range(1,m)),
              "wrong coarse order")
        check(gcd(L//m,p) == gcd(26*9,p) == 1 and K//L<p, "invalid CRT lift")
        check(len({pow(3,e,p) for j,e in enumerate(E,1) if bit(i,j)}) == 1 and
              sum(signature(i)) == 4, "wrong exact-one marker structure")


class Sheet(NamedTuple):
    stock: Stock
    material: tuple | None
    heights: tuple


def make_sheet(stock, material_proof, trace_proofs):
    material = stock.material(material_proof)
    sums = range(material[0],material[1]+1) if material is not None else ()
    check(len(sums)<=2 and set(trace_proofs) == {str(n) for n in sums},
          "missing/excess diagonal certificate")
    return Sheet(stock,material,tuple((n,stock.height(n,trace_proofs[str(n)])) for n in sums))


def verify_region(sheet, tree, region):
    """Use one verified sheet in any caller-specified region of the chart."""
    stock,_,bands = sheet
    heights = dict(bands)
    k0,k1,d0,d1 = region
    check(all(type(v) is int for v in region) and 0<=k0<=k1<=K and 0<=d0<=d1<=K,
          "invalid scope")
    keeps,leaves = [],[]
    def visit(tree, box):
        xl,xr,yl,yr = box
        if tree == "reject":
            details = []
            for n,band in heights.items():
                sub = intersect(band,(max(xl,n-yr),min(xr,n-yl)))
                check(stock.rejected(n,sub), "false UNSAT: actual height and exact panel pass")
                if sub is not None:
                    c,f = stock.count(n,sub)
                    check(f == 0, "cover disagrees with exact count")
                    details.append((n,sub,c))
            leaves.append((box,(xr-xl+1)*(yr-yl+1),details))
        elif tree == "keep":
            check((xl,yl) == (xr,yr), "only singleton positives may be kept")
            check(xl+yl in heights and stock.count(xl+yl,
                  intersect(heights[xl+yl],(xl,xl))) == (1,1), "positive disagrees with masks")
            keeps.append(stock.literal(xl,yl))
        else:
            check(type(tree) is list and len(tree) == 4, "malformed split or leaf")
            axis,cut,left,right = tree
            check(axis in ("k","ell") and type(cut) is int, "invalid split")
            i = 0 if axis == "k" else 2
            check(box[i]<=cut<box[i+1], "split loses or duplicates a cell")
            a,b = list(box),list(box)
            a[i+1],b[i] = cut,cut+1
            visit(left,a)
            visit(right,b)
    visit(tree,list(region))
    check(sum(v for _,v,_ in leaves)+len(keeps) == (k1-k0+1)*(d1-d0+1),
          "wrong partition volume")
    return keeps,leaves


def verify(axes, doc):
    validate_constants()
    check(set(doc) == {"version","charts"} and type(doc["version"]) is int and
          doc["version"] == 1 and len(doc["charts"]) == len(axes), "wrong ledger population")
    results = []
    for row,cert in zip(axes,doc["charts"]):
        check(set(cert) == {"tag","material","trace","tree"}, "unknown or missing chart field")
        stock = Stock(row)
        sheet = make_sheet(stock,cert["material"],cert["trace"])
        keeps,leaves = verify_region(sheet,cert["tree"],(0,K,0,K))
        check(keeps == [cert["tag"]], "tag or kept population mismatch")
        results.append((cert["tag"], sheet.material, list(sheet.heights), leaves))
    return results

if __name__ == "__main__":
    for tag,material,heights,leaves in verify(load_axes(sys.argv[1]),
                                            read_json(Path(sys.argv[2]).read_bytes())):
        print("tag",tag,"material",material,"height",heights)
        for box,c,details in leaves:
            print("  UNSAT",box,"size",c,"occupied slices",details)
