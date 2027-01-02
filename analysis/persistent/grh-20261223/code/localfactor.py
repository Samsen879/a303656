"""Here: python3 -I -B -S code/localfactor.py | cmp - code/receipts/localfactor.txt"""
from fractions import Fraction
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import localorder


def parts(x,p):
    t=0
    while x%p==0:
        x//=p
        t+=1
    return t,x


def wild(t,i,j,p):
    if t==0:
        return 0
    if p in (3,5):
        return i+j
    def height(r,h):
        if not h:
            return 0
        residue=pow(r,p-1,p**(h+1))
        if residue==1:
            return 0
        return h+1-parts(residue-1,p)[0]
    return max(height(3,i),height(5,j))


def local(a,u,v,p,s,plus):
    """Return ramification index, then whether the residue degree divides s."""
    assert a%2 and a%u==a%v==0 and s>=1
    if p==2:
        return (2 if plus else 1),pow(2,s,a)==1%a
    t,a0=parts(a,p)
    i,u0=parts(u,p)
    j,v0=parts(v,p)
    e=(p**(t-1)*(p-1) if t else 1)*p**wild(t,i,j,p)
    if p==3:
        e*=u0
    elif p==5:
        e*=v0
    ok=pow(p,s,a0)==1%a0 and (not plus or pow(p,s,4)==1)
    for b,k in ((3,u0),(5,v0)):
        if b==p or not ok:
            continue
        z=pow(p,s,k*(p-1))-1
        assert z>=0 and z%k==0
        ok=pow(b,z//k,p)==1
    return e,ok


def euler(a,u,v,p,s):
    e,h=local(a,u,v,p,s,False)
    g,k=local(a,u,v,p,s,True)
    return Fraction(int(h),e)-Fraction(int(k),g)


def old():
    fp=Path(__file__).resolve().parent/'receipts'/'localorder.txt'
    checks=0
    for line in fp.read_text().splitlines()[1:-1]:
        a,u,v,p,n,idx,steps,e,f,r=map(int,line.split())
        for s in range(1,n+1):
            assert local(a,u,v,p,s,False)==(e,s%f==0)
            checks+=1
    print("old rows",len(fp.read_text().splitlines())-2,"checks",checks)


def integer_ring():
    # A direct maximal-order computation in small fields.
    cases=[(1,1,1,2),(3,3,3,2),(5,1,5,2),(7,1,7,2),
           (3,1,3,3),(5,5,5,5),(7,7,1,7),(9,9,1,3),
           (11,11,1,11),(15,5,1,3),(15,1,3,5),(21,1,3,7)]
    count=0
    print("a u v p degree index_val steps e f places")
    for a,u,v,p in cases:
        n,r,f=localorder.residue(a,u,v,p)
        for s in range(1,2*n+1):
            assert local(a,u,v,p,s,False)==(n//r,s%f==0)
            count+=1
    print("new rows",len(cases),"checks",count)


def classes():
    pairs=cases=0
    for p,max_t in [(3,5),(5,3),(7,3),(11,2),(13,2),(17,2),(19,2),(23,1),(29,1)]:
        for t in range(1,max_t+1):
            for i in range(t+1):
                for j in range(t+1):
                    counted=0
                    for x in range(p**i):
                        r=x*p**(t-i)
                        for y in range(p**j):
                            w=y*p**(t-j)
                            pairs+=1
                            if p==3 and r or p==5 and w:
                                continue
                            den=p**(t+1)
                            a=pow(3,r,den)*pow(5,w,den)%den
                            counted+=pow(a,p-1,den)==1
                    cases+=1
                    assert counted*p**wild(t,i,j,p)==p**(i+j)
    print('characters',cases,pairs)


def exact_terms():
    columns=0
    for a in range(1,74,2):
        for u in range(1,a+1,2):
            if a%u:
                continue
            for v in range(1,a+1,2):
                if a%v:
                    continue
                for p in (2,3,5,7,11,13,17,19,23,29,31):
                    for s in range(1,25):
                        e,h=local(a,u,v,p,s,False)
                        val=euler(a,u,v,p,s)
                        z=p**s
                        assert val>=0
                        if p==2:
                            assert val==Fraction(int((z-1)%a==0),2)
                        elif 30*a%p:
                            assert e==1
                            assert val==int(z%4==3 and (z-1)%a==0 and
                               pow(9,(z-1)//u,p)==pow(25,(z-1)//v,p)==1)
                        else:
                            assert val==Fraction(int(z%4==3 and h),e)
                        columns+=1
    print("local differences",columns)

def obstruction():
    n=0
    for p in (2,7,11,19,23,31,43,47,59,67,71,79):
        for w in range(7 if p>2 else 1):
            b=2 if p==2 else w+2+(w%2==0)
            assert b>=w+2 and (p==2 or b%2)
            for j in range(40,256,5):
                s=b*(2*j+1)
                if s<2*b+256:
                    continue
                N=p**s
                m=p**w*((N-1)//(p**b-1))
                assert m%2 and m>2**63 and 2*m<=N<=min(2*m**6,3*m**4)
                c=euler(m,m,m,p,s)
                assert c>0 and c*2*p**(2*w)>=1
                assert m*c*p**(2*(b+w))*2>=N
                assert (2*c)**3*m**4*p**(6*(b+w))>=N**4
                n+=1
    print('positive powers',n,'p7 w1',euler(7*(7**303-1)//342,7*(7**303-1)//342,
                                              7*(7**303-1)//342,7,303))


if __name__=="__main__":
    old()
    classes()
    exact_terms()
    obstruction()
    integer_ring()
    print("PASS")
