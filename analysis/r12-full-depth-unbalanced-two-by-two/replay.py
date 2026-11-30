from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

M, P0 = 432*343, 134217757
def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))
assert prime(P0)
def cert(p):
    if p < 2**34:
        return prime(p)
    return (P0*P0>p and (p-1)%P0==0 and pow(2,p-1,p)==1
            and gcd(pow(2,(p-1)//P0,p)-1,p)==1)
def crt(a,m,b,d):
    return a if d==1 else a+m*((b-a)*pow(m,-1,d)%d)
def local(z):
    return z%7!=0 or z%49==0 and z%343!=0
def subsets(ps):
    for bits in product((0,1),repeat=len(ps)):
        yield prod(p for p,e in zip(ps,bits) if e), (-1)**sum(bits)

def replay(L,A,B,b,ex,ps,n,ks,mode):
    X,Z=2**L,2**(3*L//5)
    s,t=A**ex[0]+B**ex[1],A**ex[2]+B**ex[3]
    q,w,x,y=ps
    R,Q,k=x*y,q*w,prod(ks)
    K=R*Q
    assert all(cert(p) and p%4==3 and p**5>X for p in ps)
    assert all(prime(p) and p%4==3 and p>7 for p in ks)
    assert prod(ps[1:])**15<=X**16<K**15 and K*q>Z**2 and K>2*X
    assert gcd(K*k,(t-s)*M)==1 and 0<s<X and 0<t<X
    assert s%3==t%3==2 and (b-s)%16==(b-t)%16==4
    low=n%M
    assert low%432==b and local(n-s) and local(n-t) and X<n<=2*X
    assert (n-s)%R==(n-t)%Q==0
    splits=[(q*p,K//(q*p)) for p in ps[1:] if max(q*p,K//(q*p))<=Z]
    cap=max(Z//min(a,b) for a,b in splits)
    if mode=="all":
        assert R**1000>X**701
    elif mode=="prime":
        assert (4*Q*cap)**2<=X
    else:
        assert min(Q,R)**2>X

    def count(c,d,j=1,actual=False):
        rr=R*c*j
        dd=Q*d if actual else d
        a=crt(crt(low,M,s,rr),M*rr,t,dd)
        m=M*rr*dd
        return (2*X-a)//m-(X-a)//m

    phi=(q-1)*(w-1)
    pref=prod(F(-p,p-2) for p in ks)
    raw=projected=F(0)
    for side in product((0,1),repeat=len(ks)):
        left=tuple(p for p,r in zip(ks,side) if not r)
        right=tuple(p for p,r in zip(ks,side) if r)
        ss=sp=ground=F(0)
        for c,mu in subsets(left):
            for d,nu in subsets(right):
                pp=F(sum(sg*count(c,d,j) for j,sg in subsets((q,w))),phi)
                main=F(X,M*K*c*d)
                assert abs(pp-main)<=F(4,phi)
                mult=F((-1)**len(ks)*mu*nu*c*d,k)
                ss+=mult*count(c,d,actual=True)
                sp+=mult*pp
                ground+=mult*main
        assert ground==0
        assert ss==prod(int((n-s)%p==0)-F(1,p) for p in left)*prod(
                        int((n-t)%p==0)-F(1,p) for p in right)
        raw+=pref*ss
        projected+=pref*sp
    eta=prod(F(2,p-2)*(1-F(p,2)*((n-s)*(n-t)%p==0)) for p in ks)
    assert raw==eta

    zmax=max(Z//max(a,b) for a,b in splits)
    tab={1:F(1)}
    for p in range(11,zmax+1,4):
        if prime(p) and gcd(p,k*(t-s))==1:
            tab.update({m*p:g*F(2,p-2) for m,g in tab.items() if m*p<=zmax})
    coeff=[]
    for a,b in splits:
        total=F(0)
        for es in product((0,1,2),repeat=len(ks)):
            u=prod(p for p,i in zip(ks,es) if i!=1)
            v=prod(p for p,i in zip(ks,es) if i!=0)
            g=prod(F(2,p-2)-1 for p,i in zip(ks,es) if i==2)
            total+=g*sum(val for m,val in tab.items() if a*u*m<=Z and b*v*m<=Z)
        coeff.append(total)
    assert any(coeff)
    hist=[0,2,2,1,2,1,1] if A==3 else [0,9,0,0,0,0,0]
    weight=(F(8,7)-F(hist[n%7],9))**-2
    print(A,B,low%432,k,[(int((n-s)%p==0),int((n-t)%p==0)) for p in ks],
          list(map(str,coeff)),weight*eta,projected)

replay(90,3,5,220,(23,27,13,13),(324763,340111,1065576691,1107707371),
       1818063636095755241051492092,(11,),"prime")
replay(90,3,5,4,(5,3,55,29),(332251,340447,1071418771,1100346127),
       2453011349118651345397095796,(43,),"prime")
replay(150,3,5,220,(49,33,43,11),(1075664467,1075742947,4510521136435459,11291664466030567),
       2511135786828215556157974083196264894923037436,(11,19,23),"all")
replay(150,3,5,4,(59,13,1,23),(1080638011,1081441159,4514802146012731,11293975695806107),
       2328565415860246803942605677663192361960531764,(11,19,23),"all")
replay(150,7,13,4,(29,26,3,6),(1077277183,1077292603,4525641572068051,11291830359178219),
       1927087612771911582229272738369391465266636820,(11,19,23),"all")
replay(120,3,5,220,(33,41,41,33),(4304109499,4322983723,4315119463,4326129427),
       1428056216230616132961699010649753788,(19,),"balanced")
