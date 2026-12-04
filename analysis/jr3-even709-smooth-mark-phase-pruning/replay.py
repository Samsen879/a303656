from math import gcd, isqrt


def check(condition, description):
    if not condition:
        raise ArithmeticError(description)


def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))


def vp(n,p):
    depth=0
    check(n!=0,"finite valuation")
    while n%p==0:
        n//=p
        depth+=1
    return depth


def lucas(p,base,fs):
    n=1
    for q,e in fs:
        check(prime(q) and gcd(pow(base,(p-1)//q,p)-1,p)==1,
              "Lucas factor and primitive order")
        n*=q**e
    check(n==p-1 and pow(base,n,p)==1,"full Lucas certificate")


def mul(a,b,p):
    x,y=a
    u,v=b
    return (x*u+15*y*v)%p,(x*v+y*u)%p


def power(a,n,p):
    b=(1,0)
    while n:
        if n&1:
            b=mul(b,a,p)
        a=mul(a,a,p)
        n>>=1
    return b


def lam(n,p):
    return power((4,1),n,p)


def res(b,j,p):
    x,y=lam(j,p)
    return (70*(x+3*y)**2+4-b)%p


def trace(a,n):
    x,y=2,a
    for _ in range(n):
        x,y=y,a*y-49*x
    return x


def C(n):
    return trace(56,n)-trace(-12,n)


def order(h,p,fs):
    remaining=h
    check(lam(2*h,p)==(1,0),"scalar order upper bound")
    for q,e in fs:
        check(remaining%q**e==0 and lam(2*(h//q),p)!=(1,0),"minimal scalar order")
        remaining//=q**e
    check(remaining==1,"scalar order factorization")


def phase_gate(p,h,a,J=20514,F=31482):
    d=h//gcd(h,F)
    return lam(2*a*d,p)==lam(2*J*d,p)


def masks(h,j):
    m=h//gcd(h,j)
    other=h//gcd(h,j+1)
    a,b,c=(vp(m,q) for q in (3,11,53))
    check(vp(h,3)==a+1 if a else vp(h,3)<=1,"forced 3-depth")
    check(vp(h,11)==b and vp(h,53)==c,"forced unit clocks")
    check(vp(other,3)==vp(h,3) and vp(other,11)<=max(b-1,0)
          and vp(other,53)==c,"opposite marked order profile")
    return m,other


def main():
    p=24368996952367
    q=50489158364333516389
    fs=((3,1),(11,1),(41,1),(401,1),(22457711,1))
    check(prime(67),"small factor")
    lucas(p,3,((2,1),*fs))
    lucas(q,6,((2,2),(3,1),(11,1),(29,1),(74161,1),(177848671261,1)))
    Q=82434799802637225263484460938465121
    check(C(33)*C(1)==Q*C(3)*C(11) and Q==67*p*q,"primitive 33 factorization")
    check(p%4==67%4==3 and q%4==1,"eligible Gaussian primes")
    check(20514%106==56 and 20514%297==21 and 31482==106*297,"forced phases")

    for z,h,a,H,unit,data in ((67,33,29,2240,58,((3,1),(11,1))),
                             (p,12184498476183,1846136132755,
                              296924006232225728671107916,20140764505422,fs)):
        check(pow(15,(z-1)//2,z)==pow(-13,(z-1)//2,z)==1 and vp(z-1,3)==1,
              "split torus has no 9-clock")
        order(h,z,data)
        check(h//gcd(h,a)==33 and res(6,a,z)==res(6,(-1-a)%h,z)==0,
              "true mark and its opposite")
        check(H==a+z*h and lam(H,2)==(1,0) and res(6,H,z*z)==unit*z,
              "actual even full return and depth one")
        check(not phase_gate(z,h,a) and not phase_gate(z,h,(-1-a)%h),
              "both orientations miss shared phase")
        # Verify the exact two-order trace formula on clock divisors.
        reflected=h//gcd(h,a+1)
        for d in (1,3,11,33,66,99,3*reflected,reflected):
            if d>1000:
                continue
            check((C(d)%z==0)==(d%33==0 or d%reflected==0),"raw trace branch support")
        print(f"{z}: primitive 33, full modulo-2 depth one, forced phase rejected")

    # This old witness passes the phase locks but remains outside k divisible by 709.
    h=48921
    a=48645
    p=97843
    check(phase_gate(p,h,a) and h//gcd(h,a)==709 and a%709!=0,
          "scope control for forced phase versus full return")
    # Address arithmetic for the infinite mask, without assuming a native prime.
    J=20514
    h=9*11*53**2
    m,other=masks(h,J)
    check((m,other)==(3*11*53**2,9*53**2),"mixed-clock mask")
    for d in (53**2,3*11*53,3*11*53**2,9*53**2):
        if vp(d,3)<1 or vp(d,53)<2:
            check(d%m and d%other,"neither mark can contribute")
    print("exact phase gate scope and infinite clock-mask controls passed")


if __name__=="__main__":
    main()
