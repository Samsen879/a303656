from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path

fixture = Path(__file__).resolve().parent.parent / "a303656-gap24-log-scale-transfer-audit" / "verify.py"
assert sha256(fixture.read_bytes()).hexdigest() == (
    "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"
)
native = run_path(str(fixture))
X,H = native["X"],native["H"]


def diff_counts(offsets):
    return Counter(b-a for a in offsets for b in offsets if a!=b)


def convolution_identity(array, offsets):
    shifted=defaultdict(F)
    for n,w in array.items():
        for r in offsets:
            shifted[n-r]+=w
    actual=sum(w*w for w in shifted.values())
    diagonal=len(offsets)*sum(w*w for w in array.values())
    off=sum(mult*sum(w*array.get(n+d,0) for n,w in array.items())
            for d,mult in diff_counts(offsets).items())
    assert actual == diagonal+off
    return diagonal,off


def sidon_control():
    for P in (3,5,11,29,61):
        offsets=[4*(2*P*i+i*i%P) for i in range(P)]
        assert len(set(offsets))==P
        assert all(b-a>2 for a,b in zip(offsets,offsets[1:]))
        counts=diff_counts(offsets)
        assert len(counts)==P*(P-1) and max(counts.values())==1
    M=7
    consecutive=list(range(M))
    assert diff_counts(consecutive)[1]==M-1
    diagonal,off=convolution_identity({i:F(1) for i in range(M)},consecutive)
    assert diagonal==M*M and off>M*M


def native_row(a,k,phase,residue,q,start):
    top0=(659,656)
    origin0=tuple(1+k*v for v in top0)
    h=tuple(a*s-v for s,v in zip(origin0,top0))
    jump=216

    def row(t):
        top=tuple(v+a*t*d for v,d in zip(top0,h))
        origin=tuple(s+t*d for s,d in zip(origin0,h))
        bottom=tuple(2*s+jump*v for s,v in zip(origin,top))
        return (*top,*bottom),origin

    def norm(t):
        return native["first_norm"](row(t)[0])

    root=next(n for n in range(q) if norm(1080*n)%q==0)
    step=native["previous_index"](lambda k:norm(1080*(root+q*k)),start+H//2)
    t=1080*(root+q*step)
    (Q,u,z,w),s=row(t)
    A=Q*Q+u*u
    inner=Q*s[0]+u*s[1]
    theta=F(inner,s[0]*s[0]+s[1]*s[1])
    m=norm(t)

    assert Q*w-u*z==6 and Q*s[1]-u*s[0]==3
    assert gcd(Q,u)==gcd(*s)==1 and 2*abs(inner)<A
    assert s[0]*s[0]+s[1]*s[1]>X//10**8
    assert 0<u<Q and (Q%1080,u%1080)==(659,656) and X//10**6<A<X//1000
    assert (m%216,m%5)==(phase,residue)
    assert start<m<m+24<=start+H and (Q+w)**2+(u-z)**2==m+24
    assert m%q==0 and q in native["DYAD"]
    a0=A+F(36,A)-12
    assert a0+H<m-H-1 and a0+H<start

    r=(Q,u,z,w)
    disk=native["disk_count"]
    assert [disk(r,0,Z+H)-disk(r,0,Z) for Z in (m-H-1,m-H,m-1,m)]==[0,1,1,0]
    weight=native["optional_weight"](Q,u,q)
    assert weight>0
    return m,theta,weight,Q


def shared_start_control():
    start=X//2
    data=[native_row(a,k,phase,residue,q,start) for a,k,phase,residue,q in
          [(6,405,73,0,53),(7,540,181,0,61),(8,432,181,3,41)]]
    norms,thetas,weights,pivots=zip(*data)
    assert len(set(pivots))==3 and len(set(norms))==3
    step=F(H,X)
    M=step.denominator
    assert step.numerator==1
    offsets={M,2*M,4*M}
    assert max(diff_counts(offsets).values())==1
    assert [theta//step for theta in thetas]==[6*M-1,7*M-1,8*M-1]
    signed=[weights[0],weights[1],-3*weights[2]]

    def active(Z,d=F(0)):
        result={}
        for i in (1,2):
            if not (Z<norms[0]<=Z+H and Z<norms[i]<=Z+H):
                continue
            for offset in offsets:
                if abs(thetas[i]-thetas[0]-d-offset*step)<=step:
                    assert offset not in result
                    result[offset]=signed[0]*signed[i]
        return result

    both=active(start)
    assert set(both)=={M,2*M} and both[M]>0>both[2*M]
    assert both[M]==weights[0]*weights[1] and both[2*M]==-3*weights[0]*weights[2]
    assert not active(start,3*step)
    assert not active(norms[0])
    upper=max(norms)-H
    assert active(upper)==both and active(upper-1)!=both
    b={thetas[i]//step:weights[i] for i in (1,2)}
    diagonal,off=convolution_identity(b,offsets)
    assert diagonal==3*(weights[1]**2+weights[2]**2)
    assert off==2*weights[1]*weights[2]
    signed_b={thetas[i]//step:signed[i] for i in (1,2)}
    _,signed_off=convolution_identity(signed_b,offsets)
    assert signed_off==-6*weights[1]*weights[2]


def main():
    sidon_control()
    shared_start_control()
    print("Sidon offset differences and exact convolution identity; consecutive-offset countercontrol")
    print("both phases at one integer start: two separated live bands with opposite Brun signs")
    print("literal endpoint entry/exit and translated positive-band miss")
    print("PASS")


if __name__ == "__main__":
    main()
