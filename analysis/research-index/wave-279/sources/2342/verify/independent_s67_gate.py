"""Independent exact arithmetic reconstruction of the #2219 finite gate.

The mathematical bridge is inherited. New tail input BH=3/10**15 must be
justified separately. This program does not import or execute the old verifier.
It uses atanh log boxes, a linear prime sieve, coefficientwise outward rounding,
and pool-adjacent-violators for the signed band allocation.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import factorial, isqrt
from time import monotonic

DEN=10**35
RG=10**40
CAP=180
TICKS=10**18
BASE=224201585006408

def ceilq(x): return -(-x.numerator//x.denominator)
def down(x):return Q(x.numerator*DEN//x.denominator,DEN)
def up(x):return Q(ceilq(x*DEN),DEN)

def sqrtq(x,upper=True,grid=RG):
    n=isqrt((x.numerator*grid*grid)//x.denominator)
    return Q(n+int(upper),grid)

def unitlog(x):
    z=(x-1)/(x+1);zz=z*z;t=z;ans=Q(0)
    for k in range(50):
        ans+=2*t/(2*k+1);t*=zz
    err=2*t/(101*(1-zz))
    return ans,ans+err

L2,U2=unitlog(Q(2))
@lru_cache(None)
def logq(x):
    x=Q(x);k=0
    while x>=2:x/=2;k+=1
    while x<1:x*=2;k-=1
    lo,hi=unitlog(x)
    lo+=k*(L2 if k>=0 else U2)
    hi+=k*(U2 if k>=0 else L2)
    return down(lo),up(hi)

def linear_primes(n):
    least=[0]*(n+1);ps=[]
    for i in range(2,n+1):
        if not least[i]:least[i]=i;ps.append(i)
        for p in ps:
            if p>least[i] or p*i>n:break
            least[p*i]=p
    return ps

def add_product(out, source, shift, coefficient):
    # Every source coefficient is rounded upward separately, including overflow.
    # This is a slightly looser valid update than aggregating the overflow first.
    num,den=coefficient.numerator,coefficient.denominator
    for i,value in enumerate(source):
        out[min(CAP,i+shift)]+=(value*num+den-1)//den

@lru_cache(None)
def initial_mass():
    row=[DEN]+[0]*CAP
    count=0
    for p in linear_primes(2**20):
        if p<7 or p%4!=3:continue
        shift=(((p-1)//2)**2-1).bit_length()
        new=row[:]
        add_product(new,row,shift,Q(1,p))
        row=new;count+=1
    print('prime_count',count,flush=True)
    return tuple(row)

def cycle_envelope(x):
    return max(min(x/4,Q(171573,10**6)),1-1/x)

def signed_payment(c,cs,Dtest,PhiI,row,three_halves=False):
    L3,L5=Q(9,10)*c,Q(3,5)*c
    heights=[sqrtq(Q(2**j)) for j in range(CAP)]
    e3=[cycle_envelope(2*h/(L3-3)) for h in heights]+[Q(1)]
    e5=[[cycle_envelope(2*3**max(e-1,0)*h/L5) for h in heights]+[Q(1)]
        for e in range(4)]
    def norm(z):
        D3=Q(100,27)*sum((n*f for n,f in zip(z,e3)),Q())/(DEN*L3)
        D3+=Q(40,9)*sum(z)/(DEN*L3**2)
        D5=Q(5,2)*sum((sum((n*f for n,f in zip(z,ee)),Q())/3**e
                       for e,ee in enumerate(e5)),Q())/(DEN*L5)
        if three_halves:
            transient=sqrtq(Q(50,9)*sum(z)/DEN)/L3
            return (sqrtq(Q(3,2)*(D3+D5))+transient)**2
        return (sqrtq(D3)+sqrtq(D5))**2
    def clipped_tail(x):
        z=Q(31,100)*Q(217,100)*(cs/Q(8,225))**2
        return min(Dtest,z/sqrtq(x*logq(x)[0],False))
    Rs=[Dtest];ds=[norm(row)];x=2**20
    for j in range(41,101):
        y=isqrt(2**j)
        Lx,Ux=logq(x);Ly,Uy=logq(y)
        epsilon=Q(1,840) if x>=8*10**9 else Q(3,125)
        prime_mass=up(logq(Uy/Lx)[1]/2+
            epsilon*(Q(3,2)/Lx**2+Q(1,2)/Ly**2+1/Lx-1/Uy))
        assert 0<prime_mass<1 and 9*(j-2)>=CAP
        z=[0]*(CAP+1)
        for r in range(1,9):
            add_product(z,row,r*(j-2),prime_mass**r/factorial(r))
        z[CAP]+=ceilq(2*prime_mass**9*sum(row)/factorial(9))
        Rs.append(clipped_tail(x));ds.append(norm(z))
        row=[a+b for a,b in zip(row,z)];x=y
    Rs.extend([clipped_tail(x),Q()]);ds.append(PhiI)
    assert len(Rs)==len(ds)+1
    # Least concave majorant of cumulative d and cumulative released R mass.
    # Pool adjacent increasing slopes; this differs from the inherited
    # repeated maximum-prefix-slope search but computes the same allocation.
    pools=[]
    for j,weight in enumerate(ds):
        mass=Rs[j]-Rs[j+1]
        assert mass>=0 and weight>0
        pools.append([mass,weight,1])
        while len(pools)>1:
            x1,y1,n1=pools[-2];x2,y2,n2=pools[-1]
            if x1*y2>x2*y1:break
            pools[-2:]=[[x1+x2,y1+y2,n1+n2]]
    out=sum((2*sqrtq(x*y) for x,y,n in pools),Q())
    print('signed_pool_lengths',[n for x,y,n in pools],flush=True)
    return out

def run(s=67,Z=19*2**61,H3=38000**2,H5=35000**2,w=Q(53,500),
        BH=Q(3,10**15),three_halves=False,assert_default=True):
    started=monotonic()
    C=Q(693147,10**6)*2**s;c=Q(99,100)*C
    L,U=logq(Z);lc,uc=logq(c)
    K=Q(167,500)*H3**2+Q(49,100)*H5**2
    assert 44<L<U<52 and Z>2**64
    assert c>Z/2 and c>2*U+140 and c*c>9*Z and U/L2<76
    assert 2**(s-13)>4*60001+400
    assert Q(3,4)+Q(1003,4004)*Q(99,100)+Q(2,4096)+Q(2,16384)<Q(8191,8192)
    assert C/2-Q(1001,1000)*Z-K-230*U2>0
    for b,length in [(3,Q(9,10)*c),(5,Q(3,5)*c)]:
        assert (c-logq(4)[1])/logq(b)[1]>length
    omega=K/((Z-1)*L)
    assert 0<omega<Q(1,100)
    G=Q(891,500)*(2*uc+1/(4*lc))
    Sminus=Q(89,50)*(L-1/(2*L))*(1-Q(3,isqrt(Z)))
    MH=5*G/37-2*Sminus/15
    assert MH>Q(1,2)>Q(891,1850)
    EH=Q(50,9)*MH/c+Q(125,444)*G/c**2
    pi_inv=Q(2500,24649)
    EL=Q(50*8*1917,9)*pi_inv*G/(Z*c)+Q(1915*2950,81)*pi_inv*G/c**2
    TL=(360000*U+4500000)*pi_inv/Z**2
    high=(sqrtq(BH)+sqrtq(EH))**2+26*(1+2*uc)/c
    low=(sqrtq(TL)+sqrtq(EL))**2+Q(208*1915,3)*(1+2*uc)/(Z*c)
    SQ=Q(891,500)*(U+1/(2*L))/(1-omega)
    WI=sqrtq(Q(761,100)*U,grid=10**12)/(1-omega)
    Phi=Q(50,9)*(Q(3,2)*(SQ-L)+Q(8,5))/c+Q(325,108)*Z/c**2+Q(775,72)*SQ/c**2
    PhiI=Q(50,9)*WI/c+Q(80,27)*WI/c**2
    assert 0<Phi<Q(1,16)
    A=1/(1-Q(291803558458345998,10**24))
    beta=A*Q(271772074279126736580-759407019371064967,10**24)
    cs=sqrtq(Q(301,500)*U/(1-2*omega),grid=10**6)
    k=Q(8,225);t=k*w/cs
    delta=Q(1123,200)*Q(4*11**11,13**13)*(w-beta)**13/(A**12*w**2)
    test=(cs/k)**2/A**3*(Q(7,20)*(A-1)+Q(31,100)*beta)+delta/t**2
    V=Q(137,20)*(cs/(k*A))**2
    assert Q(137,20)**3>Q(19,100)*41**2
    f=1+Q(1,TICKS);eps=Q(1,2**220)
    if three_halves:
        PhiI=(sqrtq(Q(3,4)*PhiI)+sqrtq(Q(3,2)*WI)/(Q(9,10)*c))**2
    signed=signed_payment(c,cs,test,PhiI,initial_mass(),three_halves)
    ledger=[delta,f*V*high,2*f*low/t**2,
            f*512*C/(c*c*t*t),f*Phi/t**2,f*signed,
            10*f*eps*(1/t**2+1/t)]
    ticks=[ceilq(x*TICKS) for x in ledger]
    payment=ceilq(sum(ledger,Q())*TICKS)
    print('cs',cs,'t',t,flush=True)
    print('ledger_ticks',ticks,flush=True)
    print('payment',payment,'cap_numerator',BASE+payment+2,flush=True)
    print('modulus_slack_lower',float(C/2-Q(1001,1000)*Z-K-230*U2),flush=True)
    print('elapsed_seconds',monotonic()-started,flush=True)
    if assert_default:
        assert payment==697870091
        assert BASE+payment+2==224202282876501
    return {'ledger':ledger,'ticks':ticks,'payment':payment,'V':V,'EH':EH,
            'rough':26*(1+2*uc)/c,'f':f,'BH':BH,'cap':BASE+payment+2,
            'cs':cs,'t':t}

if __name__=='__main__':run()
