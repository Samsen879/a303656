"""Here: python3 -I -B -S code/caprange.py > .work/caprange.txt
All tables are rational upper bounds. No floating-point decisions.
"""
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import fk
D=1024
K=2048
MAX=128
slopes=list(range(13))+list(range(16,129,4))
S=1<<128
L=K+400
JLIST=[128,192,256,320,384,448,512,576,600,640,704,768,832,896,960,1000,1024,
       1152,1280,1408,1536,1664,1792,1920,2048,2304,2560,2816,3072,3328,3584,3840,
       4096,4352,4608,4864,5120,5632,6144,7168,8192,10240,12288,14336,16384,
       20480,24576,28672,32768,40960,49152,57344,65536]
def div(n,d):
    assert n>=0 and d>0
    return (n+d-1)//d
def mul(a,b):return div(a*b,S)
def basic(p):
    # Round every square root upward, independently of previous rounding.
    w=p*S
    for _ in range(12):w=1+isqrt(w*S-1)
    assert w**(4*D)>=p*S**(4*D) if p in (2,3,65521) else True
    return w
def powers(v,n):
    y=[S]
    for _ in range(n):y.append(mul(y[-1],v))
    return y
def ep(y):
    # exp(y/S) <= (1-y/(S*2^40))^(-2^40)
    d=S<<40
    t=div(S*d,d-y)
    for _ in range(40):t=mul(t,t)
    return t
def factor(p,u,v):
    # u and v in units of S; evaluates the nonempty local sum.
    P=p*S
    return div(S*(u*(P-v)+2*P*v),(P-u)*(P-v))
def check():
    # Compare to the directly enumerated (i,j) sum at rational powers.
    n=0
    for p in list(fk.primes_upto(67))[1:]:
        for u,v in [(F(1),F(1)),(F(3,2),F(5,4)),(F(81,64),F(6,5))]:
            t=F(factor(p,int(S*u),div(S*v.numerator,v.denominator)),S)
            exact=(u*(p-v)+2*p*v)/((p-u)*(p-v))
            small=sum(F(u**min(i,j)*v**abs(i-j),p**max(i,j)) for i in range(10) for j in range(10) if i+j)
            assert small<exact<=t<exact+F(1,1<<120)
            n+=1
    assert ep(div(7*S,K))<S*102//100
    print('local and tail tests',n)
def tab(angle):
    # angle=0 or 1 corresponds to eta=0 or s/4.
    out=[[] for _ in range(K+1)];pref=[S]*len(slopes)
    base=powers(basic(2),4*D)
    def dy(n):
        k,j=divmod(n,4*D)
        return base[j]<<k
    assert dy(4*D)==2*S
    primes=list(fk.primes_upto(65536))[1:]
    assert len(primes)==6541 and primes[-1]==65521
    for p in primes:
        k=p.bit_length()-1
        z=powers(basic(p),MAX*4)
        P=p*S
        if not out[k]:out[k]=[0]*len(slopes)
        for ix,y in enumerate(pref):
            j=slopes[ix]
            u=z[4*j];v=z[(2+angle)*j]
            li,ld=(4,3) if p<=31 else (2,1)
            # q=p is paid before the prime p enters the local product.
            ni,nd=(4,3) if p<=31 else (1,1)
            out[k][ix]+=div(ni*y*u*S,nd*(P-z[2*j])**2)
            pref[ix]=mul(y,S+div(li*factor(p,u,v),ld))
    # out[k][j] bounds 2^k times the part at this top, in units of S.
    for k in range(1,16):
        assert len(out[k])==len(slopes)
        out[k]=[v<<k for v in out[k]]
    assert pref[4]<S*(1<<32) and slopes[4]==4
    for k in range(16,K+1):
        z=1<<(k//4)
        s1=div(S*(100*z+162),100*z*k)
        s2=div(S*(722*z+1530),1000*z*k)
        for ix,j in enumerate(slopes):
            if j*(k+1)>12*D:break
            e=j*(k+1)
            u=dy(4*e);v=dy((2+angle)*e)
            # R*f(R;u,v) also bounds p*f(p;u,v) for all p>=R.
            h=1<<k
            x=div(S*v*h,S*h-v)
            w=div(S*h*(u+2*x),S*h-u)
            pref[ix]=mul(pref[ix],ep(mul(2*s1,w)))
            b=dy(2*e)
            t=div(u*S*S*h*h,(S*h-b)**2)
            assert t>=u>=S and w>=u+2*v
            out[k].append(mul(mul(pref[ix],s2),t))
    return out,base
def cost(t,b,J):
    total=0;maxv=(0,0,0)
    for k in range(1,K+1):
        vals=[]
        for j,v in zip(slopes,t[k]):
            # S-scaled entry times 2^(-k-jJ/D), rounded up to unit 2^-L.
            h,r=divmod(-j*J,D)
            shift=L-k+h-256
            q=v*b[4*r]
            vals.append(q<<shift if shift>=0 else div(q,1<<-shift))
        # For k>=K use s=0 and sum the geometric tail including k=K.
        a=min(vals) if k<K else 3*vals[0]
        total+=a
        maxv=max(maxv,(a,k,slopes[vals.index(min(vals))]))
    h=L-(total-1).bit_length()
    assert 0<total<=1<<(L-h)
    return h,maxv[1],maxv[2],div(total*10**8,1<<(L-h))
def infinite_lines():
    # (M + j*r/D)^2 >= r*log_2(r) on all r >= 65536.
    pts=[1<<16]
    for h in range(1025,26*64+1):
        v=1<<h
        for i in range(6):v=isqrt(v)
        pts.append(v)
    assert pts[-1]==1<<26
    def works(j,M):
        for idx,(a,b) in enumerate(zip(pts,pts[1:])):
            y=1025+idx
            # 64*(D*M+j*r)^2 - D*D*y*r >= 0, a<=r<=b+1
            A=64*j*j;B=128*j*D*M-D*D*y;C=64*(D*M)**2
            if 2*A*a<=-B<=2*A*(b+1):
                if 4*A*C<B*B:return False
            else:
                for z in (a,b+1):
                    if A*z*z+B*z+C<0:return False
        return True
    vals=[0]
    for j in range(1,9):
        hi=8000;lo=0
        assert works(j,hi)
        while hi>lo+1:
            mid=(lo+hi)//2
            if works(j,mid):hi=mid
            else:lo=mid
        vals.append(hi)
    vals.extend(1024-64*j for j in slopes[9:])
    assert slopes[9]==9 and len(vals)==len(slopes)
    return vals
def beyond(t,M):
    # k>=2048 is treated analytically and costs at most 2^-178.
    total=1<<(L-178)
    winner=(0,0,0)
    for k in range(1,K):
        vals=[]
        for m,v in list(zip(M,t[k]))[1:]:
            e=L-k+m-128
            vals.append(v<<e if e>=0 else div(v,1<<-e))
        total+=min(vals)
        winner=max(winner,(min(vals),k,slopes[1+vals.index(min(vals))]))
    h=L-(total-1).bit_length()
    assert total<=1<<(L-h)
    print('beyond',h,*winner[1:],div(total*10**8,1<<(L-h)))
def main():
    check()
    out=[]
    M=infinite_lines()
    print('slopes 1 to 8 supports',*M[1:9])
    for c in [0,1]:
        table,b=tab(c)
        beyond(table,M)
        out.append([cost(table,b,j) for j in JLIST])
    print('J; h, peak k, peak slope x1024, fraction x1e8; same for eta=s/4')
    for j,a,b in zip(JLIST,*out):
        assert a[0]>=b[0]
        print(j,*a,*b)
if __name__=='__main__':main()
