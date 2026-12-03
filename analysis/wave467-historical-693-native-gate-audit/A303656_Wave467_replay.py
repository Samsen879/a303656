#!/usr/bin/env python3
"""Independent original-equation checks for A303656 #693, with pinned #686 witness replay."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter
from hashlib import sha1, sha256
from itertools import combinations, product
from json import dumps, loads
from pathlib import Path
import re
from subprocess import run
import sys

P = 11
LABELS = (1740, 1722, 1688, 1362)
HERE = Path(__file__).resolve().parent
PR_BLOBS = {
    678: "b0fddac5f1bcae14d9ed74ffa37da1752ea92b26",
    683: "77c9f0afb52c5982601ebe81082eb96393b67f76",
    686: "027b5be71f78498ed2366a2c0e0d7483763b7a71",
}
BASE_BLOBS = {
    "replay.py": "4c57415427658f58be4efb616a771a3ba3ca55af",
    "sixth121.py": "d688269f0d8f7d6806c74eb3afaa5960020d36df",
    "seventh_rankzero.py": "4de475369951765af090a5fb9275432faafd88bb",
    "frozen/ramified.py": "02c01b7acf71a29916fcf21407b3e48e46b1e25f",
    "frozen/final_cpp_canonical.json": "bdabf88c71afebf15d5d1afe687163e7bb321a13",
}
PROOF_COHORT = {
    (1,0,3):(6,2), (1,1,6):(4,2), (2,1,2):(8,6), (2,8,1):(7,6),
    (3,2,1):(2,10), (3,4,7):(0,10), (5,1,1):(2,8), (5,10,6):(6,8),
    (8,3,6):(4,10), (8,10,5):(5,10),
}


def git_blob(path, expected):
    data = path.read_bytes()
    assert sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest() == expected, path
    return data


def digest(data):
    return sha256((dumps(data, separators=(",",":"))+"\n").encode("ascii")).hexdigest()


def convolution(left, right):
    return [
        sum(left[i]*right[j-i] for i in range(max(0,j-len(right)+1),min(j,len(left)-1)+1))
        for j in range(len(left)+len(right)-1)
    ]


def residual(address, modulus):
    # Twist one means ordinary convolution, in the frozen coefficient order.
    rows = [(k,*address[8*i:8*(i+1)]) for i,k in enumerate(LABELS)]
    squares = [convolution(row,row) for row in rows]
    first = [sum(c*row[j] for c,row in zip((705,-571,-189,55),squares))
             for j in range(1,17)]
    for row, correction in zip(squares[1:],(5*81,25,125*729)):
        row[0] -= correction
    inverse = pow(-22560,-1,modulus)
    matrices = ((100,-120,20),(-728,648,80),(-18100,-6480,2020))
    a,b,k = [
        [inverse*sum(c*row[j] for c,row in zip(weights,squares[1:])) % modulus
         for j in range(17)]
        for weights in matrices
    ]
    target = convolution(a,b)
    target[:17] = [x-y for x,y in zip(target,k)]
    c = [609]
    denom_inv = pow(1218,-1,modulus)
    for j in range(1,17):
        c.append((target[j]-sum(c[i]*c[j-i] for i in range(1,j)))*denom_inv % modulus)
    second = convolution(c,c)
    tail = [target[j]-second[j] for j in range(17,33)]
    return tuple(x % modulus for x in (*first,*tail,address[0]-1))


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def weighted_shift(base, columns, digits, step):
    return tuple(x+step*dot(row,digits) for x,row in zip(base,zip(*columns)))


def vector_shift(x,d,step):
    return tuple(a+step*b for a,b in zip(x,d))


def unit(n,i):
    return tuple(int(j==i) for j in range(n))


class Reduction:
    """Mod-11 elimination retaining a left and right kernel and a solver."""
    def __init__(self,matrix):
        cols = len(matrix[0])
        rows = len(matrix)
        work = [list(a)+list(unit(rows,i)) for i,a in enumerate(matrix)]
        active = 0
        self.pivots = []
        for c in range(cols):
            choices = [i for i in range(active,rows) if work[i][c]%P]
            if not choices:
                continue
            # Choose the last nonzero row to keep this pivot route independent.
            j = choices[-1]
            work[active], work[j] = work[j], work[active]
            row = [x*pow(work[active][c],-1,P)%P for x in work[active]]
            work[active] = row
            for i in range(rows):
                if i != active and work[i][c]%P:
                    factor = work[i][c]
                    work[i] = [(a-factor*b)%P for a,b in zip(work[i],row)]
            self.pivots.append(c)
            active += 1
        self.rank = active
        self.width = cols
        self.ops = [r[cols:] for r in work]
        self.left = self.ops[active:]
        self.right = []
        for j in range(cols):
            if j in self.pivots:
                continue
            v = list(unit(cols,j))
            for i,c in enumerate(self.pivots):
                v[c] = -work[i][j] % P
            self.right.append(tuple(v))
        assert all(dot(row,v)%P==0 for row in matrix for v in self.right)
        assert all(dot(column,v)%P==0 for column in zip(*matrix) for v in self.left)

    def solve(self,y):
        rhs = [dot(r,y)%P for r in self.ops]
        if any(rhs[self.rank:]):
            return None
        out = [0]*self.width
        for j,value in zip(self.pivots,rhs):
            out[j] = value
        return tuple(out)


def exact_divide(x,d):
    assert all(v%d==0 for v in x)
    return tuple(v//d for v in x)


def derivatives(x,step):
    f0 = residual(x,step*P)
    cols = [
        exact_divide(tuple((f-g)%(step*P) for f,g in zip(
            residual(vector_shift(x,unit(32,i),step),step*P),f0)),step)
        for i in range(32)
    ]
    return list(zip(*cols))


def first_gate(x0):
    jac = derivatives(x0,P)
    linear = Reduction(jac)
    assert linear.pivots == list(range(25))
    b = exact_divide(residual(x0,P**2),P)
    x1 = vector_shift(x0,linear.solve(tuple(-v for v in b)),P)
    assert not any(residual(x1,P**2))
    assert x1[25:]==(10,9,6,2,7,0,0)

    def parent(t):
        return weighted_shift(x1,linear.right,t,P)

    def gate(t):
        value = exact_divide(residual(parent(t),P**3),P**2)
        return tuple(dot(row,value)%P for row in linear.left)

    # The literal equations are p-integral polynomials, so on this chart
    # terms of order >=3 in the p-step vanish mod p^3. The quotient is degree <=2.
    n=7
    units=[unit(n,i) for i in range(n)]
    zero=gate((0,)*n)
    one=[gate(e) for e in units]
    two=[gate(tuple(2*x for x in e)) for e in units]
    diag=[tuple((c-2*b+a)*pow(2,-1,P)%P for a,b,c in zip(zero,v,w))
          for v,w in zip(one,two)]
    affine=[tuple((b-a-c)%P for a,b,c in zip(zero,v,d)) for v,d in zip(one,diag)]
    cross={}
    for i,j in combinations(range(n),2):
        value=gate(tuple(x+y for x,y in zip(units[i],units[j])))
        cross[i,j]=tuple((d-b-c+a)%P for a,b,c,d in zip(zero,one[i],one[j],value))

    coeff_rows=list(zip(*affine))
    for i in range(n):
        dcol=[tuple(2*x%P for x in diag[i]) if i==j
              else cross[min(i,j),max(i,j)] for j in range(n)]
        coeff_rows.extend(zip(*dcol))
    translation=Reduction(coeff_rows)
    assert translation.pivots==[0,1,3]
    ell=(3,-2,5,1,2,8,9)
    assert all(dot(ell,v)%P==0 for v in translation.right)
    assert Reduction([*translation.right, *(units[j] for j in translation.pivots)]).rank==7

    def value(t):
        z=list(zero)
        for i,x in enumerate(t):
            z=[r+x*a+x*x*d for r,a,d in zip(z,affine[i],diag[i])]
        for (i,j),coef in cross.items():
            z=[a+t[i]*t[j]*c for a,c in zip(z,coef)]
        return tuple(x%P for x in z)

    roots=[]
    for a,b,c in product(range(P),repeat=3):
        t=(a,b,0,c,0,0,0)
        pol=value(t)
        assert pol==gate(t)
        assert (not any(pol))==(dot(ell,t)%P==9)
        if not any(pol):
            roots.append(t)
    assert len(roots)*P**len(translation.right)==P**6

    for t,ok in (((0,1,0,0,0,0,0),True),((0,1,0,7,0,0,0),False)):
        X=parent(t)
        assert gate(t)==value(t)
        f=exact_divide(residual(X,P**3),P**2)
        correction=linear.solve(tuple(-v for v in f))
        assert (correction is not None)==ok
        if ok:
            point=vector_shift(X,correction,P**2)
            assert not any(residual(point,P**3))
            print("third-layer original positive digest",digest(point))
        else:
            assert Reduction([(*row,c) for row,c in zip(jac,f)]).rank==26
            print("third-layer wrong-sign negative left residual",gate(t))
    print("rank 25; chart 11^7; third-layer gate (3,-2,5,1,2,8,9).t=9; survivors",P**6)
    return linear,x1


def read_terminal(data):
    parsed={}
    pattern=re.compile(r"^original (\([^)]*\)) (\([^)]*\)) (\([^)]*\))$")
    for line in data.splitlines():
        result=pattern.fullmatch(line)
        if result is None:
            continue
        label,carry,address=map(literal_eval,result.groups())
        assert label not in parsed
        parsed[label]=(carry,address)
    assert list(parsed)==list(PROOF_COHORT) and data.splitlines()[-1]=="N10 0"
    return parsed


def terminal_checks(parsed, x0, linear, x1, plane):
    plane_records=[
        literal_eval(line.removeprefix("parent "))
        for line in plane.splitlines() if line.startswith("parent ")
    ]
    old_plane={row[3] for row in plane_records}
    assert len(old_plane)==len(plane_records)==121
    assert sorted(Counter(row[4] for row in plane_records).items())==[
        (6,33),(7,44),(8,11),(10,22),(11,11)
    ]
    charts=[]
    for z,(reported,x) in parsed.items():
        mod_parent=tuple(a%P**2 for a in x)
        a=(0,0,1,9,0,3,9)
        b=(1,0,0,3,5,4,2)
        c=(0,1,3,9,8,7,3)
        e=(7,7,3,0,6,3,-4)
        u,v,w=z
        t=tuple(A+u*E+v*B+w*C for A,B,C,E in zip(a,b,c,e))
        match=tuple(i%P**2 for i in weighted_shift(x1,linear.right,t,P))
        assert match==mod_parent and mod_parent not in old_plane
        assert tuple(v%P for v in x)==x0 and x[0]==1
        assert not any(residual(x,P**9))
        carry=exact_divide(residual(x,P**10),P**9)
        j=derivatives(x,P**9)
        assert carry[30:32]==reported==PROOF_COHORT[z]
        assert not any(j[31]) and carry[31]!=0
        assert Reduction(j).rank==25
        assert Reduction([(*row,c) for row,c in zip(j,carry)]).rank==26
        charts.append((z,mod_parent,reported,0))
        print("terminal native",z,reported,"parent",digest(mod_parent))
    assert len({r[1] for r in charts})==10
    assert digest(charts)=="f5c683e0e86a058018fc13b91ac4b49f24f8189e98816121b3fef9915e95936b"
    assert digest([(z,x) for z,(_,x) in parsed.items()])==(
        "a47e63c6086a0fbdb43dc6779246ae4eed1113322e3a10ac610ca996cdae5eff"
    )

    # Construct another literal p^9 root of the exceptional parent by changing
    # its p^7 digit, then correct p^8 using a newly calculated original-system lift.
    x=parsed[(3,4,7)][1]
    viable=[]
    for i,v in enumerate(linear.right):
        y=vector_shift(x,v,P**7)
        f=exact_divide(residual(y,P**9),P**8)
        J=Reduction(derivatives(y,P**8))
        correction=J.solve(tuple(-w for w in f))
        if correction is not None:
            viable.append(i)
            new=vector_shift(y,correction,P**8)
            assert tuple(a%P**7 for a in new)==tuple(a%P**7 for a in x)
            assert tuple(a%P**8 for a in new)!=tuple(a%P**8 for a in x)
            assert not any(residual(new,P**9))
            payment=exact_divide(residual(new,P**10),P**9)
            mat=derivatives(new,P**9)
            assert payment[30:32]==(0,10) and not any(mat[31])
            assert Reduction([(*row,c) for row,c in zip(mat,payment)]).rank==26
            print("new noncanonical root",i,digest(new),"carry rows 30 and 31",payment[30:32])
    assert viable==list(range(7))
    for direction in linear.right:
        top=vector_shift(x,direction,P**8)
        assert not any(residual(top,P**9))
        assert exact_divide(residual(top,P**10),P**9)[30:32]==(0,10)
    # The p^7 step squared vanishes mod p^10. Lifted low directions and
    # the p^8 kernel span the complete mod-p^9 fibre above x mod p^7.
    print("fresh terminal witnesses verified",len(viable),"seventh-digit directions",viable)
    print("independent literal fibre",P**14,"roots at p^9 and zero lifts at p^10")


def main():
    parser=ArgumentParser(description=__doc__)
    stage=HERE/"a303656-wave456-693-stage/a303656-codex-audit/evidence/693"
    parser.add_argument("--base",type=Path,default=stage/"base")
    parser.add_argument("--plane",type=Path,default=stage/"input-345")
    parser.add_argument("--sources",type=Path,default=HERE/"A303656_Wave467_sources")
    parser.add_argument("--terminal",type=Path,default=HERE/"A303656_Wave467_terminal.txt")
    parser.add_argument("--fresh-kernel",action="store_true",help="Rerun bounded #686 (about two minutes)")
    args=parser.parse_args()
    for name,blob in BASE_BLOBS.items():
        git_blob(args.base/name,blob)
    for pr,blob in PR_BLOBS.items():
        git_blob(args.sources/f"{pr}-replay.py",blob)
    plane=git_blob(args.plane,"52fcfbed273e6c644e9a56e38ca04c03d4725c99").decode("ascii")
    raw=(args.base/"frozen/final_cpp_canonical.json").read_bytes()
    seed=loads(raw)[76][0]
    assert tuple(row[0] for row in seed)==tuple(k%P for k in LABELS)
    x0=tuple(x for row in seed for x in row[1:])
    assert len(x0)==32 and x0[0]==1 and not any(residual(x0,P))
    linear,x1=first_gate(x0)
    term=args.terminal.read_bytes()
    if args.fresh_kernel:
        cmd=[sys.executable,"-I","-B",*(str(args.sources/f"{n}-replay.py") for n in (686,683,678)),
             str(args.base)]
        assert run(cmd,capture_output=True,check=True).stdout==term
        print("bounded #686 replay matched full terminal stdout")
    terminal_checks(read_terminal(term.decode("ascii")),x0,linear,x1,plane)


if __name__=="__main__":
    main()
