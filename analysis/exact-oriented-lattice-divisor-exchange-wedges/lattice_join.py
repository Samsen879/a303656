"""Orientation-preserving rational lattice wedge certificates, Python 3.10+."""
import argparse
import json
from fractions import Fraction as Q
from functools import cache
from itertools import combinations
from math import gcd,isqrt,prod
from pathlib import Path


def need(ok):
    if not ok:
        raise ValueError("invalid chart or certificate")


def exact(a,b):
    need(b>0 and a%b==0)
    return a//b


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def dot(v,w):
    return v[0]*w[0]+v[1]*w[1]


def basis(M,r):
    """Gauss reduction with orientation-preserving swaps."""
    v,w=(M,0),(r,1)
    while True:
        if dot(w,w)<dot(v,v):
            v,w=w,(-v[0],-v[1])
        q=round(Q(dot(v,w),dot(v,v)))
        if q==0:
            return v,w
        w=(w[0]-q*v[0],w[1]-q*v[1])


def floor_sum(n,m,a,b):
    """Sum floor((a*i+b)/m) for 0<=i<n, including signed a,b."""
    ans=0
    while True:
        q,a=divmod(a,m)
        r,b=divmod(b,m)
        ans+=q*n*(n-1)//2+r*n
        nn,b=divmod(a*n+b,m)
        if not nn:
            return ans
        n,m,a=nn,a,m


def count(seg,stop):
    i,_,l,h=seg
    n=stop-i
    if l is None:
        return 0
    a,b,c=h
    d,e,f=l
    return n+floor_sum(n,c,a,a*i+b)+floor_sum(n,f,-d,-d*i-e)


def line(q,i):
    a,b,c=q
    return Q(a*i+b,c)


def inputs(chart,bb):
    M,c,f,vlo,vhi,lo,hi=chart
    need(all(type(n) is int for n in (M,c,f,vlo,vhi)) and M>0 and
         0<=c<M and f>0 and 1<=vlo<=vhi and 0<lo<=hi)
    r=c*f%M
    v,w=bb
    need(all(type(n) is int for n in (*v,*w)))
    D=[(exact(u-r*t,M),t) for u,t in bb]
    need(det(*D)==1)
    tl=(vlo+f-1)//f
    th=vhi//f
    if tl>th:
        return 0,-1,[],[]
    # Coordinates i = det((u,t),w)/M. Extrema are at the four vertices.
    corners=[Q(t*(z*f*w[1]-w[0]),M) for t in (tl,th) for z in (lo,hi)]
    imin,imax=min(corners).__ceil__(),max(corners).__floor__()
    lower,upper=[],[]
    # Each condition is PU + QT <= R, with U=u and T=t.
    cons=[(0,-1,-tl),(0,1,th),(-lo.denominator,f*lo.numerator,0),
          (hi.denominator,-f*hi.numerator,0)]
    for P,Q0,R in cons:
        a=P*v[0]+Q0*v[1]
        b=P*w[0]+Q0*w[1]
        if b>0:
            upper.append((-a,R,b))
        elif b<0:
            lower.append((a,-R,-b))
        elif a>0:
            imax=min(imax,R//a)
        elif a<0:
            imin=max(imin,-((-R)//a))
        elif R<0:
            imax=imin-1
    need(lower and upper)
    return imin,imax,lower,upper


def issue(chart,bb=None):
    M,c,f,*_=chart
    bb=basis(M,c*f%M) if bb is None else bb
    a,b,L,H=inputs(chart,bb)
    if a>b:
        return bb,[]
    cuts={a,b+1}
    for (p,q,s),(r,t,u) in combinations(L+H,2):
        if p*u!=r*s:
            root=Q(t*s-q*u,p*u-r*s)
            cuts.update((root.__floor__(),root.__floor__()+1))
    cuts=sorted(x for x in cuts if a<=x<=b+1)
    rows=[]
    for x,y in zip(cuts,cuts[1:]):
        mid=Q(x+y-1,2)
        l=max(range(len(L)),key=lambda j:line(L[j],mid))
        h=min(range(len(H)),key=lambda j:line(H[j],mid))
        rows.append((x,y-1,l,h))
    return bb,rows


def verify(chart,proof):
    bb,rows=proof
    a,b,L,H=inputs(chart,bb)
    out=[]
    if a>b:
        need(not rows)
        return bb,out
    for i,j,l,h in rows:
        need(all(type(x) is int for x in (i,j,l,h)) and
             a==i<=j<=b and 0<=l<len(L) and 0<=h<len(H))
        ls,hs=L[l],H[h]
        need(all(line(ls,k)>=max(line(x,k) for x in L) and
                 line(hs,k)<=min(line(x,k) for x in H) for k in (i,j)))
        signs=[line(ls,k)>line(hs,k) for k in (i,j)]
        need(signs[0]==signs[1])
        out.append((i,j,None,None) if signs[0] else (i,j,ls,hs))
        a=j+1
    need(a==b+1)
    return bb,out


def point(bb,seg,k,f):
    """Unrank a raw wedge point by monotone floor-sum prefixes."""
    i,j,L,H=seg
    need(0<=k<count(seg,j+1))
    lo,hi=i,j
    while lo<hi:
        mid=(lo+hi)//2
        if count(seg,mid+1)>k:
            hi=mid
        else:
            lo=mid+1
    t0=line(L,lo).__ceil__()+k-count(seg,lo)
    v,w=bb
    return lo*v[0]+t0*w[0],f*(lo*v[1]+t0*w[1])


def divisors(chart,cert,a0,b0,limit=100000):
    bb,segments=verify(chart,cert)
    M,c,f,vl,vh,lo,hi=chart
    total=sum(count(s,s[1]+1) for s in segments)
    need(total<=limit)
    hits=[]
    for s in segments:
        for rank in range(count(s,s[1]+1)):
            u,v=point(bb,s,rank,f)
            need(vl<=v<=vh and lo*v<=u<=hi*v and (u-c*v)%M==0 and v%f==0)
            if gcd(u,v)!=1 or a0%v or b0%u:
                continue
            need(gcd(v,M)==1)
            # Exact cancellation first, including when v is nonunit at a mark.
            hits.append((u,v,exact(a0,v)*u,exact(b0,u)*v))
    return total,sorted(hits)


def height(A,R,Uhi):
    T=26*Uhi-R
    if T<26*A:
        return None
    s=isqrt(T*T-676*A*A)
    return isqrt((T-s-1)//338)+1,isqrt((T+s)//338)


def oriented(a,b,d,e):
    xx=3*b+2*e-13*(3*a+2*d)
    yy=-2*b+3*e-13*(-2*a+3*d)
    if xx%26 or yy%26:
        return None
    x,y=xx//26,yy//26
    B,C=a*b+d*e,d*e-a*b
    U=B+2*(x*x+y*y)
    need(26*U==169*(a*a+d*d)+b*b+e*e)
    norm=lambda z,w:2*(z*z+w*w)
    need((norm(x,y),norm(x+3*a,y-2*a),norm(x+2*d,y+3*d),
          norm(x+3*a+2*d,y-2*a+3*d))==(U-B,U-C,U+C,U+B))
    return U


@cache
def phi(n):
    ds={d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)}
    return exact(3**n-1,prod(phi(i) for i in ds if i<n))


def native(proof=None):
    B,C=3**92378,3**22610
    A,S=(B-C)//2,(B+C)//2
    J=(3,4,6,8,9,12,17,18,34,36,38,54,57,68,72,76,102,114,136,152,153,
       204,306,342,456,513,612,969,1026,1292,1368,1836,1938,2052,2584,5814,17442,34884)
    a0=2*C*exact(prod(phi(j) for j in J)*gcd(phi(918),3**153+1+3**77),
        4*19927*956353*3886548956077*1162320517*58207944947919348661687*42433591867081431926031613)
    d=exact(3**13*23676985187207678801*prod(phi(j) for j in
        (272,304,816,2448,2736,8208,139536)),1155979998277555969873265235621575441*5641553)
    b0,e=exact(A,a0),exact(S,d)
    R=169*d*d+e*e
    V=isqrt(2*B*B+25)
    L,H=height(A,R,V)
    need(R+26*A>26*B)
    lo=max(Q(L,a0),Q(70510,56795))
    hi=min(Q(H,a0),Q(70550,56795))
    chart=(416,1,5,56795,56795,lo,hi)
    cert=issue(chart) if proof is None else proof
    total,hits=divisors(chart,cert,a0,b0)
    need(total==len(hits)==1 and hits[0][:2]==(70523,56795))
    u,v,a,b=hits[0]
    U=oriented(a,b,d,e)
    need(B<U<=V and U%2**32==1621374171 and (U%64,U%3)==(27,2))
    need(gcd(a0,phi(323))==1 and gcd(a,phi(323))==647)
    need(2*v*min(abs(u-k*v) for k in (1,2))>=5*416)
    need((a%25,b%25,U%25)==(6,20,4))
    print("native control:",u,v,"tag",U%2**32,"marked mod-25",a%25,b%25,U%25)
    return cert


def toy(receipts=None):
    A,S=47760,20880
    a0,b0,d,e=48,995,40,522
    B=A+S
    R=169*d*d+e*e
    L,H=height(A,R,isqrt(2*B*B+25))
    need(R+26*A>26*B)
    c=(5,0,2,2,24,Q(L,a0),Q(H,a0))
    proof=issue(c) if receipts is None else receipts[0]
    n,hits=divisors(c,proof,a0,b0)
    oracle=[]
    raw=0
    for v in range(2,25,2):
        for u in range((c[-2]*v).__ceil__(),(c[-1]*v).__floor__()+1):
            if u%5==0:
                raw+=1
                if gcd(u,v)==1 and a0%v==b0%u==0:
                    oracle.append((u,v,a0//v*u,b0//u*v))
    need(n==raw and hits==sorted(oracle)==[(5,4,60,796),(5,6,40,1194)])
    need([oriented(a,b,d,e) for _,_,a,b in hits]==[68650,None])
    print("toy:",n,"lattice points,",hits,"original orientation retains a=60")
    cc=(10**20,0,1,1,10**9,Q(1),Q(2))
    p=issue(cc) if receipts is None else receipts[1]
    need(divisors(cc,p,1,1)[0]==0)
    print("billion-denominator empty wedge:",len(p[1]),"affine runs")
    bad_unit=(5,1,5,5,5,Q(1),Q(1))
    need(divisors(bad_unit,issue(bad_unit),5,5)==(1,[]))
    (v,w),rows=proof
    for bad in ((((v[0]+1,v[1]),w),rows),
                (((2*v[0],2*v[1]),w),rows),((w,v),rows),((v,w),rows[:-1])):
        try:
            verify(c,bad)
        except ValueError:
            pass
        else:
            raise ValueError("accepted bad lattice certificate")
    for a in range(-9,10):
        for b in range(-7,8):
            for m in range(1,10):
                need(floor_sum(23,m,a,b)==sum((a*j+b)//m for j in range(23)))
    print("wrong coset, incomplete basis, sign reversal, dropped run, and nonunit CRT ratio rejected")
    return proof,p


def main():
    p=argparse.ArgumentParser(description=__doc__)
    group=p.add_mutually_exclusive_group()
    group.add_argument("--emit",metavar="JSON")
    group.add_argument("--verify",metavar="JSON")
    a=p.parse_args()
    old=None
    if a.verify:
        old=json.loads(Path(a.verify).read_text())
        need(type(old) is list and len(old)==3 and all(type(x) is list and len(x)==2 for x in old))
    pair=toy(None if old is None else old[:2])
    real=native(None if old is None else old[2])
    if a.emit:
        Path(a.emit).write_text(json.dumps([*pair,real],separators=(",",":"))+"\n")


if __name__=="__main__":
    try:
        main()
    except (ValueError,TypeError) as e:
        raise SystemExit("REJECT: "+str(e))
