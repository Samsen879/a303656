"""Independent exact AP guards, physical endpoint and native Pell-grid controls."""
from fractions import Fraction as F
from math import gcd,isqrt,prod


def ap():
    ell=837533784
    m0=216*prod(p for p in range(7,35802,4)
                if not any(p%d==0 for d in range(2,isqrt(p)+1)))
    period=2*680*m0
    assert period.bit_length()==25820
    assert F(ell,1600)-3*25820-400==F(89119723,200)
    assert F(ell,8192)-4*25820-400==-F(1476597,1024)
    exponent=1-F(1,1600)
    spectrum=F(3,4)+F(1003,4004)*F(99,100)+F(2,1536)+F(2,2**17)
    boundary=1-F(1,1536)+F(1,2**17)
    assert exponent-spectrum==F(28247,447283200)
    assert exponent-boundary==F(181,9830400)
    assert 8*(10**27*2**36+288*2**18)<10**39<2**130
    assert ell==2*(418766661+231) and 849346562-ell==11812778
    for N in (4,8,12,15):
        first=[(a,c) for a in range(N) for c in range(N) if gcd(gcd(a,c),N)==1]
        for a,c in first:
            assert sum((a*d-b*c)%N==1 for b in range(N) for d in range(N))==N
        assert len(first)*N<=N**3

    H=25800
    T=2**29
    assert H<873**3 and 873**3<H**2 and 160**2<H
    assert 40*H<1501**2 and F(493,200)*H>250**2
    assert F(4,5*29)+F(40*H,T)<F(9,200)
    assert F(487,200)**6<F(91,200)**6*40*H
    assert F(57,5)**3<1501 and F(259,50)/F(57,5)<F(91,200)
    # The looser published directed bound uses the two band bit lengths.
    combined=36406578+68992162
    norm=F(891,3700)*(F(66,5)*(F(1,H*1501)+F(91,200*873*160))
                         +3*(29*F(693148,10**6)+3)/T)
    supplement=F(combined,29*(T-1))*norm*10**24
    ticks=-(-supplement.numerator//supplement.denominator)
    assert ticks==70862336433948874
    assert ticks+303400698639514451==374263035073463325

    c=F(99,100)*F(693147,10**6)*ell
    assert c==F(7184108618505819,12500000)
    assert c>2**29 and F(621,1000)*c>2**28
    assert ((1+F(20*37**2,9*2**29))*(32+F(240,2**29))
            *F(50,27)/F(157,50)**2)<F(61,10)
    # Both actual endpoints with a repeated label and one distinct-label pair.
    X=F(401,4)
    start,end=28,20
    h=start-end
    def r2(n):
        if n<0:
            return 0
        R=isqrt(n)
        return sum(a*a+b*b==n for a in range(-R,R+1) for b in range(-R,R+1))
    def w(n):
        return (n%7)**2
    def S(limit):
        return sum(w(n+start)*r2(n)*r2(n+h) for n in range(limit//1+1))
    literal=sum(w(n)*r2(n-start)*r2(n-end) for n in range(X//1+1,(2*X)//1+1))
    assert literal>0 and literal==S(2*X-start)-S(X-start)
    count=(2*X)//1-X//1
    assert count==100 and all((2*X-t)//1-(X-t)//1==count for t in (0,28,28,20))
    print("AP spectrum and boundary",exponent-spectrum,exponent-boundary)
    print("AP reserves and supplement",F(ell,1600)-3*25820-400,F(ell,8192)-4*25820-400,ticks)
    print("physical endpoint control",X,count,literal)


GA=(7969,2520)
BETA=(39480499,12484830)


def mul(x,y,m):
    a,b=x
    c,d=y
    return ((a*c+10*b*d)%m,(a*d+b*c)%m)


def power(a,n,m):
    result=(1,0)
    while n:
        if n&1:
            result=mul(result,a,m)
        a=mul(a,a,m)
        n//=2
    return result


def native(j,n,m):
    x,y=mul(power(GA,j,5*m),power(BETA,n,5*m),5*m)
    assert y%5==0
    return x%m,(y//5)%m


def vmod(j,n,m):
    a,b=native(j,n,m)
    return (5*a**4-2464*a*a*b*b+303600*b**4)%m


def pell():
    p=23
    assert pow(3*pow(5,-1,p)%p,(p-1)//2,p)==p-1
    for p in (11,23,47):
        assert not any(p%d==0 for d in range(2,isqrt(p)+1))
    step=4760034221002200000
    j,n=105,35100345
    assert step%24==0 and power(BETA,step,23)==(1,0)
    assert vmod(j,n,23**2)==19*23
    assert all(vmod(j,n+step*t,23**2)==19*23 for t in range(23))
    mods=(128,3125,3,7,11,13,19,31,41,43,59,103,9438893953)
    values=[]
    w=145136801226917022041956472894336429954
    for m in mods:
        assert power(BETA,step,5*m)==(1,0)
        a,b=native(j,n,m)
        d=a*a-250*b*b
        H=100*b*b+18*d
        u=a*b+w*d
        f=(11*u*u+2*H*u-16*d*d)%m
        values.append(f)
    assert tuple(values)==(16,2819,1,4,1,10,11,5,18,14,20,19,2127697801)
    for p,f in zip(mods[2:],values[2:]):
        assert not any(p%d==0 for d in range(2,isqrt(p)+1))
        assert pow(f,(p-1)//2,p)==1
    assert values[0]//16%8==1 and values[1]%5 in (1,4)
    assert vmod(100,9,47**2)==38*47 and vmod(100,921,47**3)==15*47**2
    p=47
    mm=p*p
    lift=power(BETA,48,mm)
    assert lift==(1,11*p)
    cells=[set() for _ in range(3)]
    for i in range(48):
        for k in range(48):
            for cell,q,gate in zip(cells,(11,23,47),
                  ((i-k)%6==3,(i+k)%12==6,(38*i+k)%48 in (7,17,31,41))):
                actual=vmod(i,k,q)==0
                assert gate==actual
                if actual:
                    cell.add((i,k))
    a,b,c=cells
    assert (len(a),len(b),len(c),len(a&b),len(a&c),len(b&c))==(384,192,192,0,0,16)
    for j,k in c:
        assert sum(vmod(j,k+48*t,mm)==0 for t in range(p))==1
    density=F(len(a|b),48**2)+F(len(c-(a|b)),48**2)*F(47,48)
    assert density==F(2245,6912)
    print("marked mod-23 value and literal local panel",19*23,tuple(values))
    print("native grid cells and one lift per root",len(a),len(b),len(c),len(b&c),density)


def d13_partitions():
    for n,D,limit in ((1917878398,65536,2147500032),(958939199,32768,958906368)):
        c,r=divmod(n,D)
        assert c==29264 and r in (32894,16447)
        actual=max(D,D*D//2+D//4,D//2+D*(c-1))
        assert actual==limit<4230241393
    assert 2*1917878398==3835756796 and 2*958939199==1917878398
    print("exact phase-47 partitions",2,14,3835756796)


if __name__=="__main__":
    ap()
    pell()
    d13_partitions()
