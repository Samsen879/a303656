"""Independent aggregate probes and finite controls for Wave 346."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor,isqrt
from pathlib import Path
from runpy import run_path

ROOT=Path(__file__).resolve().parent
SCALE=10**12
CAPS=[F(n,SCALE) for n in (99537873191,42208741467,42315221375)]


def cycle(base,q):
    x=1%q
    track=[]
    visited=set()
    while x not in visited:
        visited.add(x)
        track.append(x)
        x=x*base%q
    return track[track.index(x):]


def histogram(q):
    # Work at the single joint modulus and project afterward. Use 24-bit
    # digit lanes, giving an independent route from the producer's d-clock split.
    a,b=(cycle(k,q) for k in (3,5))
    blocks=[]
    for orbit in (a,b):
        digits=bytearray(3*q)
        for x in orbit:
            digits[3*x]=1
        blocks.append(int.from_bytes(digits,"little"))
    raw=(blocks[0]*blocks[1]).to_bytes(6*q,"little")
    folded=[int.from_bytes(raw[3*j:3*j+3],"little")+
            int.from_bytes(raw[3*(j+q):3*(j+q)+3],"little") for j in range(q)]
    count=len(a)*len(b)
    assert sum(folded)==count<2**48 and min(len(a),len(b))<2**24
    if q<70:
        direct=Counter((x+y)%q for x,y in product(a,b))
        assert folded==[direct[x] for x in range(q)]
    return folded,count


def band(value):
    k,rem=divmod(value.numerator*SCALE,value.denominator)
    return [k,k+bool(rem)]


def weight(q):
    return F(1,16*q) if q%2 else (F(3,8*q) if q%4==0 else F(0))


def prefix_and_bounds():
    sums=[F(0)]*3
    base_ledger=deep_ledger=F(0)
    for q in range(1,4097):
        w=weight(q)
        if not w or q%3==0 and q%9:
            continue
        u=q
        while u%3==0:
            u//=3
        env=F(1,len(cycle(3,u)))
        if q%3:
            joint,total=histogram(3*q)
            # Orient the two coordinates by residues, since q may be -1 mod 3.
            pairs=[(next(joint[x] for x in range(r,3*q,q) if x%3==1),
                    next(joint[x] for x in range(r,3*q,q) if x%3==2))
                   for r in range(q)]
            assert all(joint[x]==0 for x in range(0,3*q,3))
            assert all(a+b<=env*total for a,b in pairs)
            assert 2*sum(a for a,_ in pairs)==2*sum(b for _,b in pairs)==total
            # Independent quadratic forms using both joint counts, no d-parity branch.
            sums[0]+=w*F(2*sum((a+b)**2 for a,b in pairs),3*total**2)
            sums[1]+=w*F(sum(b*(a+2*b) for a,b in pairs),3*total**2)
            sums[2]+=w*F(sum(a*(b+2*a) for a,b in pairs),3*total**2)
            base_ledger+=w*env
        else:
            h,total=histogram(q)
            assert max(h)<=total*env
            for j in (1,2):
                sums[j]+=w*F(sum(x*x for x in h[j::3]),total**2)
            deep_ledger+=w*env
    # Re-evaluate the frozen order certificate, which is byte-identical to #2756.
    k=run_path(str(ROOT/"sources/2776/order_input.py"))
    smooth,rough=k["by_order"]()
    e=smooth[1]+rough[1]+F(3773,8*122880)
    base,deep=e-base_ledger,e/6-deep_ledger
    assert band(base)==[6367272588,6367272589] and band(deep)==[2123243440,2123243441]
    ups=[sums[0]+2*base/3,*[v+base/3+deep/2 for v in sums[1:]]]
    assert [band(v)[0] for v in sums]==[95293024798,39024695549,39131175457]
    assert [band(v)[1] for v in ups]==[99537873191,42208741467,42315221375]
    print("independent CRT projections: all 4096-prefix coefficient bounds and directed tails reproduced")
    print("directed moment brackets (scale 10^12)",list(zip([band(v)[0] for v in sums],[band(v)[1] for v in ups])))


def solve_support():
    shifts,total=histogram(60)
    norms=Counter((x*x+y*y)%60 for x,y in product(range(60),repeat=2))
    profiles=[F(sum(shifts[s]*norms[(j-s)%60] for s in range(60)),3600*total) for j in range(60)]
    assert sum(profiles)==1
    atan=lambda d,n:sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(n))
    # Two more terms than the frozen computation.
    pi_l=4*(atan(2,26)+atan(3,26))
    pi_u=4*(atan(2,27)+atan(3,27))
    m_l,m_u=(pi_l/8)**2,(pi_u/8)**2
    support=F(0)
    for j,cap in enumerate(CAPS):
        group=sorted(profiles[j::3],reverse=True)
        particular=[]
        for k in range(len(group)):
            A,B=group[:k],group[k:]
            floor_energy=60*sum(x*x for x in A)
            free_mass=sum(B)
            low=(cap/m_u-floor_energy)/free_mass
            high=(cap/m_l-floor_energy)/free_mass
            if low>=60*B[0] and (not A or high<=60*A[-1]):
                particular.append((k,free_mass,floor_energy))
        assert len(particular)==1
        k,mass,energy=particular[0]
        assert k==(12,4,4)[j]
        support+=F(k,60)+m_l*mass*mass/(cap-m_l*energy)
        print("classwise active set",j,k,mass,energy)
    assert band(support)==[874940550065,874940550066] and support>F(87494055,10**8)
    print("directed support (scale 10^12)",band(support))


def local_lifts():
    hist={3:Counter(),6:Counter()}
    fibers={3:Counter(),6:Counter()}
    for a,b,c,d in product(range(9),repeat=4):
        k=(a*d-b*c)%9
        if k in hist:
            hist[k][(a*a+b*b+c*c+d*d)%9]+=1
            fibers[k][tuple(x%3 for x in (a,b,c,d))]+=1
    for k in hist:
        assert [hist[k][x] for x in range(9)]==[0,144,144]*3
        assert len(fibers[k])==32 and set(fibers[k].values())=={27}
        assert (0,0,0,0) not in fibers[k]
    # Negative cofactor: fixed base [1,2;1,2], coefficient on c is -2.
    for k in hist:
        hits=[(1,2,1+3*j,2) for j in range(3) if (2-2*(1+3*j))%9==k]
        assert len(hits)==1
    print("mod9: independent 6561-matrix enumeration, 32 fibers of 27 for each target")


def canonical(r):
    a=[]
    for x in range(isqrt(max(0,r//2))+1):
        n=r-x*x
        if n>=0 and n==isqrt(n)**2:
            a.append((x,isqrt(n)))
    return a


def interval_controls():
    X=F(107,4)
    lo,hi=floor(X),floor(2*X)
    ls=[3**c+5**d for c,d in product(range(6),range(6)) if 3**c+5**d<=hi]
    assert len(ls)==12 and ls.count(28)==2
    assert sum(1 for s,t in product(ls,repeat=2) if s==t==28)==4
    equal=Counter()
    for s,t in product(ls,repeat=2):
        b=max(s,t)
        points=[n for n in range(lo+1,hi+1) if n>=b]
        assert len(points)==max(0,hi-b+1)-max(0,lo-b+1)
        if s==t:
            for n in points:
                equal[n%3]+=len(canonical(n-b))**2
    assert [equal[i] for i in range(3)]==[73,56,72]
    all_vectors=lambda u:{(r*x,s*y) for x,y in (u,u[::-1]) for r,s in product((-1,1),repeat=2)}
    counts=Counter()
    for u,v in product(all_vectors((1,4)),all_vectors((2,3))):
        dx,dy=(u[i]-v[i] for i in range(2))
        sx,sy=(u[i]+v[i] for i in range(2))
        p=dx%2
        assert (dy%2,sx%2,sy%2)==(p,p,p)
        if p:
            a,b,c,d=(dx+dy)//2,(dx-dy)//2,(sy-sx)//2,(sy+sx)//2
            assert (a*d-b*c, a*a+b*b+c*c+d*d)==(2,30)
            diff=(a+b,a-b); summ=(d-c,d+c)
            assert (tuple((x+y)//2 for x,y in zip(summ,diff)),
                    tuple((x-y)//2 for x,y in zip(summ,diff)))==(u,v)
        else:
            a,b,c,d=dx//2,dy//2,-sy//2,sx//2
            assert (a*d-b*c, a*a+b*b+c*c+d*d)==(1,15)
            assert (d+a,b-c)==u and (d-a,-c-b)==v
        counts[p]+=1
    assert counts=={0:32,1:32}
    print("literal (26,53] retains equal-label square totals",[equal[i] for i in range(3)],
          "and n=19 has signed even/odd",counts[0],counts[1])


if __name__=="__main__":
    interval_controls()
    local_lifts()
    prefix_and_bounds()
    solve_support()
