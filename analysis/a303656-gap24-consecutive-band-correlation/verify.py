from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

fixture=Path(__file__).resolve().parent.parent/"a303656-gap24-macroscopic-quotient-packing"/"verify.py"
assert sha256(fixture.read_bytes()).hexdigest()==(
    "dcddf5174d4e9352c2161367244ea30f95c847c80e4a9d786c1c6186566b25eb"
)
pinned=run_path(str(fixture))
native=pinned["native"]
X,H=pinned["X"],pinned["H"]
dot,det=pinned["dot"],pinned["det"]
mul,conj=pinned["gaussian_product"],pinned["conj"]


def exponents():
    def degree(p):
        return max(F(13,18)-2*p/3,F(7,9)-p)
    assert degree(F(1,8))==F(47,72)==F(2,3)-F(1,72)
    assert degree(F(1,5))==F(53,90)==F(2,3)-F(7,90)
    assert (F(1,6)-F(7,90)-F(1,9))/2==-F(1,90)


def read_row(s,rho,bot,q,phase,residue,Z):
    Q,u=rho
    z,w=bot
    A=dot(rho,rho)
    r=(Q,u,z,w)
    m=native["first_norm"](r)
    theta=F(dot(rho,s),dot(s,s))
    assert det(rho,s)==3 and det(rho,bot)==6 and gcd(*s)==gcd(Q,u)==1
    assert 2*abs(dot(rho,s))<A and dot(s,s)>X//10**8
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,residue)
    assert 0<u<Q and X//10**6 < A < X//1000
    assert m%q==0 and (Q+w)**2+(u-z)**2==m+24
    assert Z+F(H,3)<m<m+24<Z+F(2*H,3)
    a0=A+F(36,A)-12
    assert a0+H<min(Z,m-H-1)
    disk_count=native["disk_count"]
    assert [disk_count(r,0,T+H)-disk_count(r,0,T)
            for T in (m-H-1,m-H,m-1,m)]==[0,1,1,0]
    wq=native["optional_weight"](Q,u,q)
    assert wq>0 and q in native["DYAD"]
    return m,theta,F(u,Q),F(a0+H),wq


def positive_rows(Z):
    g1,g2,h0=(296866,24705),(303346,42849),(297751,114046)
    h1=mul(mul(g1,g2),h0)
    h2=mul(mul(conj(g1),g2),h0)
    D=dot(h1,h1)
    assert D==dot(h2,h2)
    result=[]
    for h,k,phase,q in ((h1,405,73,41),(h2,0,181,61)):
        pencil=pinned["Pencil"].make(h,k,phase,0,q)
        root=pencil.roots()[0][0]
        leading=pinned["C1"]*D
        index=native["previous_index"](
            lambda i:leading*(1080*(root+q*i))**2,Z+H//2
        )
        t=1080*(root+q*index)
        result.append(read_row(*pencil.vectors(t),q,phase,0,Z))
    return result


def adverse_row(Z):
    rho0=(659,656)
    s0=tuple(1-108*x for x in rho0)
    h=tuple(6*s-r for s,r in zip(s0,rho0))
    assert all(x<0 for x in h) and det(rho0,s0)==3

    def vectors(n):
        t=-1080*n
        s=tuple(x+t*y for x,y in zip(s0,h))
        rho=tuple(x+6*t*y for x,y in zip(rho0,h))
        bot=tuple(2*x+216*y for x,y in zip(s,rho))
        return s,rho,bot

    def norm(n):
        _,rho,bot=vectors(n)
        return dot(rho,rho)+dot(bot,bot)-12

    q=53
    root=next(n for n in range(q) if norm(n)%q==0)
    index=native["previous_index"](lambda i:norm(root+q*i),Z+H//2)
    return read_row(*vectors(root+q*index),q,181,3,Z)


def control():
    Z=X//2
    background,left=positive_rows(Z)
    right=adverse_row(Z)
    h=F(H,X)
    assert [(r[1]-6)//h for r in (background,left,right)]==[-1,-1,0]

    def near(a,b,power):
        # This uses exact rational arithmetic for P=X^{-1/power}.
        return abs(a[2]-b[2])**power*X<=1

    assert not near(left,right,5) and not near(background,right,8)
    M=native["V"]**100
    assert M**6==X
    assert sum(r+1 in range(31) for r in range(31))==30
    multiplicity=M-1  # The residues r=0,...,M-2 are precisely the admissible r.
    lo=Z-native["V"]**520
    hi=Z+native["V"]**520

    def overlap(a,b):
        return max(F(0),min(hi,a[0],b[0])-max(lo,a[0]-H,b[0]-H,a[3],b[3]))

    length=overlap(left,right)
    assert 2*length>H
    triangular=2*multiplicity*left[4]*right[4]*length
    sidon=2*left[4]*right[4]*length
    assert triangular==(M-1)*sidon>sidon>0
    assert -3*triangular<0

    def signed_cross(start):
        if not start<background[0]<=start+H:
            return F(0)
        return background[4]*sum(
            coef*r[4] for coef,r in ((1,left),(-3,right))
            if start<r[0]<=start+H and abs(r[1]-background[1])<h
        )

    assert signed_cross(Z)==background[4]*(left[4]-3*right[4])
    assert signed_cross(background[0])==0
    assert signed_cross(max(left[0],right[0],background[0])-H)==signed_cross(Z)


def main():
    exponents()
    control()
    print("consecutive-band degrees: both angular scales and the triangular Cauchy saving")
    print("native transverse pair: adjacent quotient cells, original adverse sign and exact triangular factor")
    print("shared integer start, literal entry and exit, true anchors and rational Brun weights")
    print("PASS")


if __name__=="__main__":
    main()
