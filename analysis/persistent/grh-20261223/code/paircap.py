"""Here after PAIRCAP §4: python3 -I -B -S code/paircap.py"""
from fractions import Fraction as F
from math import ceil,gcd
from pathlib import Path
from hashlib import sha256
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairmove import energy,primes
def rate(p):
    return (250 if p>2**19 else 500 if p>=16384 else 480 if p>=3001 else
            470 if p>=1471 else 450 if p>=751 else 424 if p>=401 else 353 if p>=151 else 304)
def suffix():
    p=Path('.work/pairsuffix_20_15015.txt')
    print('table',p.stat().st_size,sha256(p.read_bytes()).hexdigest())
    h,*r=p.read_text().splitlines()
    v=primes(20)[25:][::-1];S=1<<60
    assert list(map(int,h.split()))==[20,15015,len(v),2880,S]and len(v)==len(r)
    t=0;a=0;seen={};lookup={}
    for l,q in zip(r,v):
        w,y,z,b=map(int,l.split());assert w==q
        t+=S//(q*q)+1
        assert y==t and gcd(b,5005)==1
        a+=rate(q)*(S//(q*q)+1)
        if q<=2**19:
            assert 1000*z>=a
            g=rate(q)
            if g not in seen or 1000*z-a<seen[g][0]:
                seen[g]=(1000*z-a,q,b,z)
            lookup[q]=z
    # Independently recompute all minima where the integer slack is smallest
    # in one interval. Also check every row for all primes below 1200.
    test={q for _,q,_,_ in seen.values()}|{q for q in lookup if q<=1200}
    # Inclusion-exclusion: for each forbidden residue c=-1/(2b),
    # allow exactly the q with gcd(q-c,5005)=1.
    masks={1:1}
    for d in (5,7,11,13):masks.update({m*d:-a for m,a in masks.items()})
    acc={m:[0]*m for m in masks}
    units=[b for b in range(1,5005)if gcd(b,5005)==1]
    for q in v:
        for m in masks:acc[m][q%m]+=S//(q*q)
        if q in test:
            assert lookup[q]==min(sum(a*acc[m][b%m]for m,a in masks.items())for b in units)
            print('anchor',q,lookup[q])
    for g,y in sorted(seen.items()):
        print('min',g,*y)
def bridge():
    from math import isqrt
    from pairmove import up
    D=1<<90;v=D;s=0
    for p in primes(20)[1:]:
        a,b=(4,3)if p<=31 else(2,1)
        w=isqrt(isqrt(p*2**64))+1
        assert (w-1)**4<=p*2**64<w**4
        v+=up(v*a*w,b*(p*65536-w))
        if p>97:s+=up(v,p)
    loss=up(2*s*10**18,D*2**58)
    assert loss==31665476745
    for u,t in ((4,10391102099539264),(8,10589770613943052)):
        assert F(t-loss,10**18)>F('0.101473512206')**2
        print('bridge',u,s,loss,t-loss)
def check(u,root):
    k=f'40_{u}_20_5_9_14_4_4'
    path=Path(root)
    source=(path/('paircap_'+k+'.csv')).read_text().splitlines()[1:-1]
    *rows,end=(path/f'paircapcheck_{u}.csv').read_text().splitlines()
    _,n,hi,lo=end.split(',')
    assert len(rows)==int(n)==len(source)
    v=0
    for a,b in zip(rows,source):
        x,y,w,h=map(int,a.split(','))
        i,j,t,z,r,tot=b.split(',')
        assert (x,y)==(int(i),int(j))
        v+=w*h
    assert v==int(hi)*2**64+int(lo)
    target=F('0.101473512206')**2
    exact=F(v,2**104)
    assert int(exact*10**18)=={4:10391102099539264,8:10589770613943052}[u] and exact>target
    print('independent',u,n,v,int(exact*10**18),int((exact-target)*10**18))
def read(k,root):
    p=Path(root)/('paircap_'+k+'.csv')
    J,u,H,x,y,e,d,s=map(int,k.split('_'))
    h,*r,end=p.read_text().splitlines()
    assert h.startswith('cap,'+str(d)+','+str(s)+',pairmove,'+','.join(k.split('_')[:-2])+',')
    assert H==20
    ps=primes(19)
    assert int(h.split(',')[-2])==len(ps)-25
    i=25;tot=F()
    for l in r:
        a,b,t,A,w,v=l.split(',')
        a,b,t=map(int,(a,b,t))
        A,w,v=(F(float.fromhex(x))for x in (A,w,v))
        j=i;up=0
        while i<len(ps)and ps[i]<=b:
            assert (ps[i]**u).bit_length()==t+1
            up+=(1<<72)//ps[i]**2+1
            i+=1
        assert ps[j]==a and ps[i-1]==b and j<i and w<=F(up,1<<72)
        assert tot<=v<=tot+A*w
        tot=v
    assert i==len(ps) and F(float.fromhex(end.split(',')[1]))==tot
    z=energy(x,y,e,d,s)
    print(k,len(r),ceil(z*10**18),int(tot*10**18))
if __name__=='__main__':
    if sys.argv[1:]==['suffix']:suffix()
    elif len(sys.argv)>1:
        for k in sys.argv[1:]:read(k,'.work')
    else:
        for k in ['40_4_20_5_9_13_2_1','40_4_20_5_9_13_4_2','40_4_20_5_9_14_4_4','40_8_20_5_9_14_4_4']:read(k,'code/receipts')
        for u in (4,8):check(u,'code/receipts')
        bridge()
