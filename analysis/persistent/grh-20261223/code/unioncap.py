"""Here: python3 -I -B -S code/unioncap.py 31 | cmp - code/receipts/unioncap31.txt"""
import csv,sys
from fractions import Fraction as F
from math import ceil,gcd,lcm,prod,isqrt
from collections import defaultdict,Counter
from pathlib import Path
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parent))
from diagcheck import root,fk,inflate,gamma16
S=1<<90
J=1<<20
K=10**20
def row(p,q,h,g):
    M=p//2;D=lcm(h,g);C=M//D;k=D//gcd(h,g);P=C*C*k
    r=D
    while r%q==0:r//=q
    t=gamma16(D,h,g)
    a=S*inflate(r)/D
    n,d=a.numerator,a.denominator
    assert p%4==3 and M==C*D and C%2 and t>=16 and P==(M//h)*(M//g)
    assert p>1<<41 and p<1<<43 and 300001<D<1<<42
    mask=(1 if p%12==7 else 0)|(2 if p%5 in (2,3) else 0)
    assert mask==int(pow(3,M,p)==p-1)+2*int(pow(5,M,p)==p-1)
    m=n*t//(16*d)
    small=None
    for l,b,v in [(100,515,515 if not gcd(h,g)%q else 718),(30,548,849),(20,571,1000)]:
        if P*P*l*l<=M:
            assert t==16
            small=(isqrt((v*n)**2//(C*(1000*d)**2)),(b*n)//(C*1000*d))
            break
    def weight(u):
        l=m
        if t>16:
            a0=D//u;b0=max(h//gcd(h,u),g//gcd(g,u))
            assert not a0%b0
            l=isqrt(n**2*t*min(t,16*(a0//b0))//(16*d)**2)
        return ((l,m),)+tuple((l,m) if small is None or (mask&c).bit_count()==1 else small for c in range(4))
    const=weight(1) if t==16 else None
    ds=[1]
    for a,b in fk.factorize(r).items():ds=[x*y for x in ds for y in [a**j for j in range(b+1)]]
    for u in ds:yield u,const if const else weight(u)
def main(qmax):
    assert 3<=qmax<=31
    src=Path('.work/selplus_4096_3_13.rows.csv')
    assert sha256(src.read_bytes()).hexdigest()==(root/'selplus_4096.txt').read_text().splitlines()[0].split()[-1]
    by=defaultdict(list)
    for line in csv.reader(src.open()):
        p,q,h,g=map(int,line)
        if (1<<41)<p and q<=qmax:by[q].append((p,h,g))
    tau={}
    for line in (root/'cellgrid.txt').read_text().splitlines():
        j,i,a,b=map(int,line.split())
        H=(a<<64)+b
        x,y=max(0,64-3*j-i),max(0,38-j-i)
        def check(m):
            return (6*m)**8<<x <= ((j+1)<<64)**8 or (m<=1<<64 and (72*m)**4<<(3*y)<=(73<<64)**4)
        assert check(H) and not check(H+1)
        tau[j,i]=H
    agg=[[0]*20 for _ in range(5)]
    H0=Counter()
    for q in sorted(by):
        data=defaultdict(list);hit=0
        for p,h,g in by[q]:
            for u,c in row(p,q,h,g):
                data[u].append(c);hit+=1
        print('q',q,len(by[q]),hit,len(data),flush=True)
        H0['labels']+=len(by[q]);H0['groups']+=len(data);H0['hits']+=hit
        for u,w in data.items():
            factors=fk.factorize(u)
            assert max(factors,default=1)<q
            j=J*prod(3*t-4 if e==1 else (t-1)*3*t**(e-1) for t,e in factors.items())//4**len(factors)
            assert j and J%4**len(factors)==0
            n=S*4**len(factors);d=u*3**len(factors)
            H=tau[q.bit_length()-1,u.bit_length()-1]
            c0=H*n//(q*d<<64);c1=1+(H+1)*n//(q*d<<64)
            for i,L in enumerate(agg):
                T=sum(a[i][0] for a in w);U=T+len(w)
                low=hi=c=e=0
                for a in w:
                    v,m=a[i]
                    assert v>0 and (i==0 or (v<=a[0][0] and m<=a[0][1]))
                    z=v*T;b=(v+1)*U;r=m*n//d;s=1+(m+1)*n//d
                    low+=min(z,r);hi+=min(b,s);c+=z>s;e+=b>r
                assert low<=T*T and hi<=U*U
                L[0]+=c;L[1]+=e;L[2]+=bool(c);L[3]+=bool(e)
                for k,b in enumerate([T*T,U*U,low,hi]):L[4+k]+=j*b
                for t in (1,2,3):
                    for k,b in enumerate([T*T,U*U,low,hi]):
                        L[8+4*(t-1)+k]+=j*max(0,b-(t*(c0 if k&1 else c1))**2)
    print('counts',*H0.values())
    print('integer x1e20: terms lo hi groups lo hi, each of raw & capped lo hi for price then excess at 1 2 3')
    out=[]
    for name,L in zip(['base','00','10','01','11'],agg):
        z=L[:4]+[(-1 if i%2 else 1)*(((-1 if i%2 else 1)*4*K*b)//(3*J*S*S)) for i,b in enumerate(L[4:])]
        for i in range(0,len(z),2):assert z[i]<=z[i+1]
        print(name,*z)
        out.append(z)
    if qmax==31:
        assert list(H0.values())==[24601,200571,6497774]
        l=next(x for x in (root/'weightbands4096_3.txt').read_text().splitlines() if x.startswith('over slice1'))
        b=list(map(int,l.split()[2:]))
        for k,f in enumerate((4,5,8,9)):
            assert (1 if k%2 else -1)*(out[0][f]-100*b[12+k])<=0
        print('old rho brackets PASS')
if __name__=='__main__':main(int(sys.argv[1]))
