# Replay here: python3 -I -B -S code/lowexception_support.py
# Joint quotas for a short list of common-order support sizes and high multiplicities.
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path("code").resolve()))
from lowexception_tail import P,Q,V,U,S,reciprocal,ceil,mass
from lowexception_low import weight
A=1<<72
N=8
XPS=(F(0),F(1,10),F(1,8),F(1,7),F(3,20),F(1,6),F(1,5),F(2,9),F(1,4),F(1,3))
T=(0,1,2,3,4,8,12,16,24,32,48,64,80,96,128)
BASE=list(range(18,255))
def moments(a):
    # The last bucket is the unrestricted tail and can be applied to omega(D)>8.
    y=255*U+1
    H=[[0]*(y+1) for _ in range(N+1)]
    H[0][0]=V
    W=[[0]*256 for _ in range(N+2)]
    for i,p in enumerate(P):
        z=reciprocal(p,a)
        k=(p**U).bit_length()
        for n in range(min(i+1,N),0,-1):
            v=H[n-1]
            u=[(v[0]*z+V-z-1)//(V-z)]
            for j in range(1,y+1):
                h=max(0,j-k)
                u.append((z*(v[h]+u[h])+V-1)//V)
            if p>=37:
                for b,x in enumerate(u[1::U]):W[n][b]+=x
            H[n]=([x+2*t for x,t in zip(H[n],u)] if p>31
                  else [x+(4*t+2)//3 for x,t in zip(H[n],u)])
    W[-1]=list(map(sum,zip(*mass(a,0).values())))
    assert all(all(x>=y>=0 for x,y in zip(v,v[1:])) for v in W)
    return W
def test_moments(W,a):
    test=[[F(0)]*16 for _ in W]
    count=0
    for D in range(37,1<<16,2):
        k=D
        ps=[]
        for p in P:
            if k%p==0:ps.append(p)
            while k%p==0:k//=p
            if k==1:break
        if k!=1 or ps[-1]<37:continue
        count+=1
        v=weight(ps[:-1])*(reciprocal(D,a)-1)
        for b in range(D.bit_length()):
            test[len(ps)][b]+=v;test[-1][b]+=v
    for x,y in zip(test,W):
        assert all(h<=u for h,u in zip(x,y))
    print("test_moments",a,count,(N+1)*16)
@lru_cache(maxsize=65536)
def scaled(v,mu,up):
    # A * v^mu, rounded down or up.
    if not v:return 0
    m,n=mu.numerator,mu.denominator
    k=A**n*v**m
    h=1<<((k.bit_length()+n-1)//n)
    while True:
        u=((n-1)*h+k//(h**(n-1)))//n
        if u>=h:break
        h=u
    assert h**n<=k<(h+1)**n
    return h+int(up and h**n<k)
def after(z):
    return 1 if z<0 else 1+(1<<z)
@lru_cache(maxsize=8192)
def cmax(b,mu,mode):
    x=((b+2)*mu+mode*(F(b+1,3)-1))/(1-mu)
    return scaled(1<<x.numerator,F(1,x.denominator),False)//A
@lru_cache(maxsize=196608)
def envelope(b,J,K,mu,mode):
    # (mode 0) C<=X^mu and C*Lambda<=X^mu; (mode 1) only C*Lambda<=X^mu.
    if J>=K or K<=b+1:return 0
    c0=max(min(509,after(51-b)),min(251,after(55-b)),after(J-2-b))|1
    c1=min((1<<(K-1-b))-1,cmax(b,mu,mode))
    c1=(c1-1)|1
    if c1<c0:return 0
    z=F(A if c0==1 else 0)
    if c1>=3:
        u=max(c0,3)-1
        if mu>0:z+=(scaled(c1+1,mu,True)-scaled(u,mu,False))/(2*mu)
        else:z+=A*F(347,1000)*(c1//u).bit_length()
    return ceil(z*scaled(1<<(b+2),mu,True)/A)
def test_caps():
    tests=0
    for mu in XPS:
        m,n=mu.numerator,mu.denominator
        for b in [18,25,31,37,40,46,53,54,60,70,79,250,254]:
            for J,K in [(41,49),(48,59),(56,256),(68,74),(249,256)]:
                for mode in [0,1]:
                    total=0
                    for c in range(1,1024,2):
                        if (c<<b)>=(1<<(K-1)):break
                        if c<509 and (c<<(b+1))<=1<<52:continue
                        if c<251 and (c<<(b+1))<=1<<56:continue
                        if (c<<(b+1))<=1<<(J-1):continue
                        if mode:
                            if (2*c)**(3*n)>=((c<<(b+2))**(3*m))<<((b+1)*n):continue
                        elif c**n>=(c<<(b+2))**m and (m or c>1):continue
                        total+=scaled(c<<(b+2),mu,False)//c
                        tests+=1
                    assert total<=envelope(b,J,K,mu,mode)
    print("test_caps",tests)
def cost(W,values):
    assert len(values)==len(BASE)
    x=h=0
    for b,k in zip(BASE,values):
        if k>h:x+=5*W[b]*(k-h);h=k
    return x
def menu(W1,W2,r):
    def windows(mu,mode):
        def fee(j):
            return cost(W1,[envelope(b,j,256,mu,mode) for b in BASE])
        l,h=40,256
        while l+1<h:
            j=(l+h)//2
            if fee(j)*(1<<r)<=V*A:h=j
            else:l=j
        assert fee(h)*(1<<r)<=V*A
        assert h==41 or fee(h-1)*(1<<r)>V*A
        return h
    J=[[windows(mu,m) for mu in XPS] for m in [0,1]]
    assert all(u<=v for u,v in zip(*J))
    B=[0]*len(BASE)
    for m in [0,1]:
        for i,mu in enumerate(XPS):
            j=J[m][i]
            k=min([256 if m else J[1][i]]+J[m][i+1:])
            if j>=k:continue
            for h,b in enumerate(BASE):B[h]+=envelope(b,j,k,mu,m)
    def stage(W,n):
        idx=[next((b for b in BASE if 5*n*W[b]*(1<<(r+t))<=8*V),255) for t in T]
        assert idx==sorted(idx)
        amounts=[max([1<<t for t,d in zip(T,idx) if b>=d]+[0]) for b in BASE]
        return idx,F(n*cost(W,amounts),8*V)
    H,w=stage(W1,8)
    K,z=stage(W2,21)
    return J[0],J[1],H,K,[F(cost(W1,B),V*A),w,z]
def power():
    rows=[]
    for q in Q:
        x=q
        while x<10**6:x*=q
        assert x>10**6 and x%q==0 and x//q<=10**6
        rows.append(F(5*q,x*(q-1)))
    return sum(rows)
def selected(X,Y):
    pp=power()
    print("pure",ceil(pp*S))
    names=("windows","open","unit","general")
    for r in (12,14,16,18,20,22,24):
        prices=[F(0)]*3
        acc=[[] for _ in names]
        for i in range(1,N+2):
            J,L,H,K,w=menu(X[i],Y[i],r)
            if i==1:
                K=H.copy()
                w[-1]=F(0)
            prices=[a+b for a,b in zip(prices,w)]
            for h,data in enumerate((J,L,H,K)):
                acc[h].append(data)
                print(names[h],r,i,*data)
        for h,key in enumerate(names):
            print("any",r,key,*map(max,zip(*acc[h])))
        print("price",r,*(ceil(t*S) for t in prices),ceil(sum(prices)*S),ceil((pp+sum(prices))*S))
def main():
    print("params",U,V,A,S,N)
    print("mu",*XPS)
    print("powers",*T)
    X=moments(3);Y=moments(2)
    test_moments(X,3);test_moments(Y,2)
    test_caps()
    selected(X,Y)
if __name__=="__main__":
    assert __debug__
    main()
