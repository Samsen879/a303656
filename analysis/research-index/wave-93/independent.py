from itertools import product
from math import gcd,isqrt

def mul(a,b,p):
    return ((a[0]*b[0]+250*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)

def pw(k,p):
    a=(1,0)
    b=(39480499%p,2496966%p)
    for bit in bin(k)[2:]:
        a=mul(a,a,p)
        if bit=="1":
            a=mul(a,b,p)
    return a

def W(z):
    return 100*z**4+36*z*z+5

def local():
    import runpy
    base=runpy.run_path("sources/pr-1400/verify.py")
    R,M=base["R"],base["M"]
    CRT=[]
    for p,k0,T,expected,unit in (
        (823,42,103,[790,117,11,272],393),
        (5483,2,2741,[1657,2006,3863,1915],1527),
    ):
        assert p%4==3 and all(p%d for d in range(2,isqrt(p)+1))
        j=0
        digits=[]
        for level in range(4):
            modulus=p**(level+2)
            state=pw(2*(R+M*(k0+T*j)),modulus)
            step=pw(2*M*T*p**level,modulus)
            residues=[]
            for _ in range(p):
                z=state[1]
                assert W(z)%p**(level+1)==0
                residues.append(W(z)//p**(level+1)%p)
                state=mul(state,step,modulus)
            assert all(v==(residues[0]+unit*i)%p for i,v in enumerate(residues))
            digit=residues.index(0)
            digits.append(digit)
            if level==1:
                # Determinant valuations at this fixed first-digit address,
                # before and after the next root correction.
                raw=residues[0]
                assert raw==(107 if p==823 else 1835)
                CRT.append((k0+T*j,T*p*p))
            j+=digit*p**level
        assert digits==expected
        counts=[]
        for L in range(1,6):
            total=1+sum((p-1)*p**(L-r-1) for r in range(1,L,2))
            recurrence=p*counts[-1] + (0 if L%2==0 else -(p-1)) if counts else 1
            assert total==recurrence
            counts.append(total)
        print("transverse lifts",p,digits,"surviving index counts L=1..5",counts)
    (a,m),(b,n)=CRT
    assert gcd(m,n)==1
    k=(a*n*pow(n,-1,m)+b*m*pow(m,-1,n))%(m*n)
    assert (k,m*n)==(4106150004439784423,5748869132177293163)
    for p,unit in ((823,107),(5483,1835)):
        for l in (0,1,7):
            z=pw(2*(R+M*(k+l*m*n)),p**3)[1]
            assert W(z)%p**3==p*p*unit
    print("CRT freeze",k,m*n)

def bil(Z,a,b):
    return (4*Z*Z+1)*a[0]*b[0]-3*Z*(a[0]*b[1]+a[1]*b[0])+(25*Z*Z+5)*a[1]*b[1]

def det(a,b):
    return a[0]*b[1]-a[1]*b[0]

def reduced(a,b,H):
    d=gcd(a,b)
    assert d and H%d==0
    return a//d,b//d,H//d

def descent():
    for Z,x,y,P,goal in (
        (4,159,-30,(-66,-1,531),(-6,-1,51)),
        (60,8671,34942,(-4064798,-13665,487789427),(-41,48,15241)),
    ):
        a,b,H=P
        A,B=10*Z*Z+1,4*Z
        W0=W(Z)
        assert x*x+y*y==W0 and reduced(2*(y-B)+5*Z*(x-A),x-A,W0-A*x-B*y)==P
        # Recover a lattice line from the two independently reported
        # isotropic directions, avoiding any use of the source reduction.
        aa,bb,HH=goal
        c=0 if abs(a)==1 else (-pow(b,-1,abs(a)))%abs(a)
        d=(1+b*c)//a
        assert det((a,b),(c,d))==1
        projected=(H*aa-HH*a,H*bb-HH*b)
        i,j=det(projected,(c,d)),det((a,b),projected)//H
        g=gcd(i,j)
        i,j=i//g,j//g
        Y=(j*c,j*d,-i)
        q=bil(Z,Y[:2],Y[:2])-Y[2]**2
        pair=bil(Z,P[:2],Y[:2])-H*Y[2]
        out=tuple(q*u-2*pair*v for u,v in zip(P,Y))
        w=1 if q%2 else 2
        assert all(v%w==0 for v in out)
        assert out[2]**2<=w*w*W0 and reduced(*out)==goal
        m=[]
        for i,j in product(range(1-5*Z,5*Z),range(1-2*Z,2*Z)):
            if gcd(i,j)==1:
                val=bil(Z,(i,j),(i,j))
                h=isqrt(val)
                if h*h==val and val<=W0:
                    m.append(h)
        assert min(m)==HH
        assert isqrt(1+250*Z*Z)**2!=1+250*Z*Z
        print("descent reflection",Z,Y,"weight",w,"primitive minimum",HH)

if __name__=="__main__":
    local()
    descent()
