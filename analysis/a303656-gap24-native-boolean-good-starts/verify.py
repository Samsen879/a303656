from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod

V = 337
SCALE = 8
X, H = V**(96*SCALE), V**(64*SCALE)
Q1, Q2 = 41, 73
# beta = 1/(96*SCALE) and b = 5/(768*SCALE).
assert Q2**8 < 2**8*V**5 < (2*Q1)**8
PRIMES = [p for p in range(5, V+1, 4)
          if all(p % d for d in range(2,isqrt(p)+1))]
BINS = defaultdict(list)
for p in PRIMES:
    i = 0
    while p**(2**(i+1)) <= V:
        i += 1
    BINS[i].append(p)


def crt(base, step, value, modulus):
    return base+step*((value-base)*pow(step,-1,modulus) % modulus)


def optional_weight(s, t, q):
    a = s*s+t*t
    roots = {p: 4-2*(a % p == 0)-((a-6) % p == 0)-((a+6) % p == 0)
             for p in PRIMES}
    y = {p: F(p+1,2*p-1) for p in PRIMES}
    variables = {p: y[p]*F(roots[p],p) for p in PRIMES}
    upper, correction = {}, {}
    for i, primes in BINS.items():
        marked = int(q in primes)
        cap = 13+2*i-marked
        e = [F(1)]+[F(0)]*cap
        for p in primes:
            if p != q:
                for r in range(cap,0,-1):
                    e[r] += variables[p]*e[r-1]
        upper[i] = sum((-1)**(r+marked)*e[r] for r in range(cap))
        correction[i] = e[cap]
    brun = prod(upper.values())-sum(
        value*prod(u for k,u in upper.items() if k != i)
        for i,value in correction.items()
    )
    assert brun < 0
    return -y[q]*brun*(1-F(roots[q],q))

def disk_count(row, j, y):
    Q, u, z0, w0 = row
    z, w = z0+j*Q, w0+j*u
    a = Q*Q+u*u
    a0 = a+F(36,a)-12
    return int(F((Q*z+u*w)**2,a) <= y-a0)



LO,HI=F(X-V**(84*SCALE),2),F(X+V**(84*SCALE),2)


def sq(v):
    return sum(x*x for x in v)


def det(v,w):
    return v[0]*w[1]-v[1]*w[0]


def legs(row):
    Q,u,z,w=row
    return (Q-w,u+z),(Q+w,u-z)


def row_at(c,d,t,u):
    Q=c*u+d
    z,rz=divmod(t*Q+6*c,d)
    w,rw=divmod(t*u+6,d)
    assert (rz,rw)==(0,0)
    return Q,u,z,w



def isqrt_floor(x):
    return isqrt(x.__floor__())

def native_row(k,j):
    Q,u=11+216*k,8+216*k
    return Q,u,2+j*Q,2+j*u

def first_norm(row):
    Q,u,z,w=row
    return (Q-w)**2+(u+z)**2

def previous_index(f,end):
    lo,hi=0,1
    assert f(0)<end
    while f(hi)<=end:
        hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m)<=end:
            lo=m
        else:
            hi=m
    return lo

def choose(phase,residue,q,target):
    j={(73,0):154,(73,1):162,(73,3):270,
       (181,0):216,(181,1):108,(181,3):100}[phase,residue]
    for k in range(q):
        m=first_norm(native_row(k,j))
        if (m*(m+24))%q==0:
            root=k
            break
    else:
        raise AssertionError("native anchor root absent")
    base=crt(3,5,root,q)
    index=previous_index(lambda n:first_norm(native_row(base+5*q*n,j)),target)
    row=native_row(base+5*q*index,j)
    Q,u,z,w=row
    m=first_norm(row)
    A=Q*Q+u*u
    assert (Q%1080,u%1080,m%216,m%5)==(659,656,phase,residue)
    assert Q*w-u*z==6 and gcd(Q,u)==1 and 0<u<Q
    assert X//10**6<A<X//1000 and 0<=target-m<H//100
    assert (m*(m+24))%q==0 and (Q+w)**2+(u-z)**2==m+24
    assert LO<m-H<m<HI and A+F(36,A)-12+H<LO
    wt=optional_weight(Q,u,q)
    assert wt>0
    return (row,m,residue,q,wt)

def hit(witness,start):
    row,m,_,_,_=witness
    Q,u,_,_=row
    A=Q*Q+u*u
    exact=LO<=start<=HI and A+F(36,A)-12+H<=start and start<m<=start+H
    assert exact==(LO<=start<=HI and A+F(36,A)-12+H<=start
                   and disk_count(row,0,start+H)-disk_count(row,0,start)==1)
    return exact

def overlap(i,j):
    mi,mj=i[1],j[1]
    return max(F(0),min(HI,mi,mj)-max(LO,mi-H,mj-H))/(HI-LO)

def pair_ok(i,j):
    # All unequal pair norms in each held residue are between H/4 and H/2
    # apart. This lies inside the true B,H-B band since G>4.
    if i[2]!=j[2] or i[3]==j[3] or i[0][:2]==j[0][:2]:
        return False
    d=abs(i[1]-j[1])
    assert F(H,4)<d<F(H,2)
    return True

def physical(data,Z=None):
    S=[F(0)]*5
    for i in data:
        for j in data:
            if pair_ok(i,j):
                ov=overlap(i,j) if Z is None else hit(i,Z)*hit(j,Z)
                S[i[2]]+=i[4]*j[4]*ov
    return S[0],S[1],S[3]

def actual_profiles(data,Z):
    return tuple(sum(i[4] for i in data if i[2]==r and hit(i,Z)) for r in (0,1,3))

def comparison(data,Z):
    F0,F1,F3=actual_profiles(data,Z)
    S0,S1,S3=physical(data,Z)
    E0,E1,E3=F0**2-S0,F1**2-S1,F3**2-S3
    assert min(E0,E1,E3)>=0
    value=S0+S1-4*S3
    assert value==F0**2+F1**2-4*F3**2-E0-E1+4*E3
    D=F0+F1-3*F3
    if D>=0:
        assert value>=D**2/2-E0-E1
    return value

def expected(data,theta,modes,left):
    # Core block has length 2H in the finite control. Old mode variables
    # are keyed by actual norm or actual norm block, never by sign.
    keys=[(r,(m-left)//(2*H) if modes[r]=="block" else m)
          for _,m,r,_,_ in data]
    uniq=list(dict.fromkeys(keys))
    masses={k:F(0) for k in keys}
    sums=[F(0)]*3
    for mask in range(1<<len(uniq)):
        k=mask.bit_count()
        prob=theta**k*(1-theta)**(len(uniq)-k)
        kept={key for i,key in enumerate(uniq) if mask&(1<<i)}
        selected=[i for i,key in zip(data,keys) if key in kept]
        for i,key in zip(data,keys):
            if key in kept:
                masses[key]+=prob*i[4]
        for l,w in enumerate(physical(selected)):
            sums[l]+=prob*w
    for key in uniq:
        assert masses[key]==theta*sum(i[4] for i,z in zip(data,keys) if z==key)
    full=physical(data)
    assert all(x==theta**(1 if modes[r]=="block" else 2)*s
               for x,s,r in zip(sums,full,(0,1,3)))
    return sums[0]+sums[1]-4*sums[2]

def run(phase):
    center=X//2
    data=[choose(phase,r,q,m) for r in (0,1,3)
          for q,m in ((41,center+H//10),(73,center+H//10+H//3))]
    assert X>3**81  # Thus G=log log X>4, using e<3.
    for i in data:
        m=i[1]
        assert [hit(i,m-H-F(1,7)),hit(i,m-H),hit(i,m-F(1,7)),hit(i,m)]==[
            False,True,True,False]
    Z=center-F(H,4)+F(1,7)
    assert all(hit(i,Z) for i in data)
    assert len({i[1] for i in data})==6
    assert comparison([i for i in data if i[2]!=3],Z)>0
    assert comparison([i for i in data if i[2]==3],Z)<0
    s0,s1,s3=physical(data)
    assert min(s0,s1,s3)>0
    top=s0+s1
    theta=min(F(1,4),top/(8*s3),2*s3/top)
    left=center-H//2
    assert expected(data,theta,{0:"block",1:"block",3:"norm"},left)>0
    assert expected(data,theta,{0:"norm",1:"norm",3:"block"},left)<0
    later=choose(phase,3,41,center+3*H)
    subset=[i for i in data+[later] if (i[1]-left)//(2*H)==1]
    assert not any(hit(i,Z) for i in subset) and any(hit(i,later[1]-H) for i in subset)
    print(f"phase {phase}: six native values, genuine middle-band pairs, "
          "equal-first-mass selection expectations straddle four")

def main():
    run(73)
    run(181)
    assert 2*(F(17,20)-F(1,320))-1-F(11,16)==F(1,160)
    print("PASS: native Brun profiles, original endpoint atoms, and sign-blind Boolean control")

if __name__=="__main__":
    main()
