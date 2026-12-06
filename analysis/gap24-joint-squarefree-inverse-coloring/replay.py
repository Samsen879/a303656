from math import isqrt,gcd,prod
from fractions import Fraction as F
def prime(k):return k>=2 and all(k%i for i in range(2,isqrt(k)+1))
def iroot(n,k):
    a,b=0,1
    while b**k<=n:b*=2
    while b-a>1:
        c=(a+b)//2
        if c**k<=n:a=c
        else:b=c
    return a
M=216*169;p=2**127-1;ll=4
for i in range(125):ll=(ll*ll-2)%p
assert ll==0 and prime(127)
ps=[r for r in range(17,578) if prime(r)]
assert all(prime(t) and t not in ps for t in (104959,177967))
u=prod(ps);vs=[u*t for t in (104959,177967)]
qs=[p*v for v in vs]
n=iroot(4*qs[0]//15,12);X,H=27*n**30,9*n**20
assert p**125<=2**125*X**7 and 2**125*p**125>=X**7
groups={}; addresses={}
for v,q in zip(vs,qs):
    assert gcd(p,v)==gcd(q,M)==1
    for t in (1,2,3,4):
        ap=pow(v*t,-1,p); addresses.setdefault(t,[]).append(ap)
        a0=1+M*((ap-1)*pow(M,-1,p)%p)
        goal=3*q//5
        c=a0+(goal-a0+M*p-1)//(M*p)*(M*p)
        while gcd(c,q)>1:c+=M*p
        Q=c*c+q*q
        assert c%M==1 and pow(v*c,-1,p)==t and q<=2*c and 4*c<=3*q
        assert X**4<=Q**5<=4**5*X**4
        j=(c-ap)//p
        h=pow(48,-1,p)
        vexp=(-24*h*pow(p,-1,v)**2*pow(j+ap*pow(p,-1,v),-1,v))%v
        assert ((-24*h*t)*v+vexp*p+24*h*pow(c,-1,q))%q==0
        assert -24*h*(2*t)%p==(-t)%p
        for phase,ar,br in ((73,223,199),(181,61,37)):
            b=br+M*(((-24*pow(c,-1,q)-br)*pow(M,-1,q))%q)
            for sign in (-1,1):
                want=sign*7*n**15
                bb=b+(want-b+M*q-1)//(M*q)*(M*q)
                aa=(24+bb*c)//q
                mm=(aa-q)**2+(bb+c)**2
                m=mm//4
                assert aa*q-bb*c==24 and aa%M==ar and bb%M==br
                assert mm%(4*216)==4*phase and mm%13==0 and mm%169
                assert 3*(m-H)>=X and m<=X and sign*(aa*c+bb*q)>0
                groups.setdefault((phase,t%2),[]).append(m)
assert sum(map(len,groups.values()))==32
assert all(l[0]!=l[1] for l in addresses.values())
assert all(y-x>2*H for ms in groups.values() for x,y in zip(sorted(ms),sorted(ms)[1:]))
assert F(199,300)-F(606+662,2000)>F(36,10*128)
assert 64*F(2,125)>F(7,125)+F(1,25)
print("32 true phase/branch atoms, common inverse-coordinate labels across two squarefree q, parity sample max 1.")
print("Moment union-bound and class-balance arithmetic verified exactly.")
