from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod


def vp(x,p):
    assert x
    v=0
    while x%p==0:
        v+=1
        x//=p
    return v


def legal(x,p,e):
    r=x%p**e
    if not r:
        return True
    v=vp(r,p)
    return (v+1==e or (r>>v)%4==1) if p==2 else v%2==0


def crt(pairs):
    m=prod(q for q,x in pairs)
    return sum(x*(m//q)*pow(m//q,-1,q) for q,x in pairs)%m


def s5(d,p):
    s,q=0,p
    while pow(5,d,q)==1:
        s+=1
        q*=p
    return s


def compress(c,d,small,marked,K):
    # This fixture uses the class of 3**c+5**d+1**2.
    E={**small,**marked}
    assert len(E)==len(small)+len(marked)
    a=crt([(p**e,(pow(3,c,p**e)+pow(5,d,p**e)+1)%p**e)
           for p,e in E.items()])
    D0=lcm(2,K,*(p-1 for p in small if p!=2))
    D=lcm(D0,*((p-1)*p**(e-1) for p,e in marked.items()))
    R=prod(p**e for p,e in marked.items())
    G=prod(gcd(p-1,K) for p in marked)
    assert D*G<=D0*R
    s0={p:s5(D0,p) for p in small}
    s={p:s0[p]+vp(D//D0,p) for p in small}
    P=D*prod((p-1)*p**(k-1) for p,k in s0.items() if p!=3)
    J=prod(p**k for p,k in s.items())
    v=s.get(3,0)
    x=c if c<v else v+(c-v)%P
    y=d%D
    assert pow(3,x,J*R)==pow(3,c,J*R)
    assert pow(5,y,J*R)==pow(5,d,J*R)
    digits=[]
    for p,e in small.items():
        if e<=s[p]:
            continue
        k=min(e,s[p]+2)
        q=p**k
        for t in range(p*p):
            r=(a-pow(3,x,q)-pow(5,y+D*t,q))%q
            stable=r and (p!=2 or vp(r,2)+2<=k)
            if legal(r,p,k) and (e==k or stable):
                digits.append((p*p,t))
                break
        else:
            raise AssertionError(p)
    y+=D*crt(digits)
    for p,e in E.items():
        q=p**e
        assert legal(a-pow(3,x,q)-pow(5,y,q),p,e)
    assert pow(5,y,R)==pow(5,d,R)
    return x,y,D,G


def powers(b,X):
    a=[1]
    while a[-1]*b<=X:
        a.append(a[-1]*b)
    return a


def repeat_control():
    H=32
    S=sorted({x+y for x,y in product(powers(3,H),powers(5,H)) if x+y<=H})
    base=[h for h in S if legal(-h,2,5) and legal(-h,3,2)]
    assert base==[14,28,32]
    n=52057553184
    assert n==32+5456**2+228096**2
    assert (n%32,n%9,n%2401)==(0,0,371)
    assert [h for h in base if legal(28-h,7,2)]==[28,32]
    assert [h for h in base if legal(371-h,7,4)]==[32]

    first=[a for a in range(49) if not legal(a-14,7,2)]
    assert len(first)==6 and 28 in first
    assert [a for a in first if legal(a-28,7,2)]==[28]
    for r in (1,2):
        top=7**(2+2*r)
        hit=sum((a-28)%(top//7)==0 and (a-28)%top!=0
                for a in range(28,top,49))
        assert F(hit,7**(2*r))==F(6,7**(2*r))
    D0,K=6,3
    D1,D2=lcm(D0,6*7),lcm(D0,6*7**3)
    assert D1==42 and D2==2058 and D2//D1==49
    assert D2*K<=D0*7**4 and D2*K*K>D0*7**4
    print('true target',n,'actual exposure 14 then 28 at prime 7',
          'conditional digit probabilities',F(6,49),F(6,2401))


if __name__=='__main__':
    x,y,D,G=compress(10**12+17,10**12+31,
                     {2:17,3:12},{7:4,11:2},3*5)
    print('marked compression',x,y,'period and discount',D,G)
    repeat_control()
