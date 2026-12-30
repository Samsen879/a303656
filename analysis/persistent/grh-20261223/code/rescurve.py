"""Here after the short-table commands in RESCURVE.md:
python3 -I -B -S code/rescurve.py check | cmp - code/receipts/rescurve_check.txt
python3 -I -B -S code/rescurve.py price 105_105_4_43_2_97_40_97_4_251"""
from fractions import Fraction as F
from math import gcd,ceil,prod
from pathlib import Path
from collections import Counter
from array import array
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstprice import read,S,fk
PP=(3,5,7,11,13,17,19,23)
L=(11,13,17,19,23)
scale=1<<96
grid=1<<28
def common(mod):
    # Enumerate positive prime powers in the common factor, not the
    # shifted recurrence. The total infinite mass is computed exactly.
    d={(1,0):scale}
    a=F(1)
    for p in PP:
        i=F(4,3)
        a*=1+i/p*(1-i/p)+i/p**2
        b=(p**4).bit_length()
        powers=[]
        x=p
        while x<=1<<84:
            w=i/x*(1-i/p if x==p else 1-F(1,p))
            powers.append((x%mod,b,int(w*scale)))
            x*=p;b+=(p**4).bit_length()
        r=Counter(d)
        for (v,t),y in d.items():
            for m,j,w in powers:
                x=(y*w)>>96
                if not x:break
                r[v*m%mod,min(48,t+j)]+=x
        d=r
    err=ceil(a*scale)-sum(d.values())
    assert 0<err<1<<35,err
    return d,err

def getdata(name):
    r=Path('code/receipts')/name
    return (r if r.exists() else Path('.work')/name).read_text().splitlines()
def curves():
    base='105_15_4_23_2_23_12'
    key=base+'_23_4'
    t=getdata('rescurve_'+key+'.csv')
    assert t[0]=='curve,105,4,23,2,23,48,23,16,17592186044416'
    profile={}
    for s in t[1:]:
        if not s.startswith('profile,'):continue
        l,k,g,*u=map(int,s.split(',')[1:])
        assert len(u)==l-1 and u==sorted(u) and u[0]>=0 and u[-1]<=grid
        profile[l,k,g]=u
    assert len(profile)==len(L)*4*8
    W,bound=common(105)
    n=pos=classes=0
    for l in L:
        D,b=common(l*105)
        for (a,i),y in W.items():
            w=sorted(D[x,i] for x in range(a,l*105,105) if x%l)
            assert len(w)==l-1
            assert sum(D[x,i] for x in range(a,l*105,105))<=y+bound
            total=0
            for k,p in enumerate(profile[l,i//16,gcd(a,105)]):
                total+=w[k]
                assert (y+bound)*p<=total*grid,(l,a,i,k,y,p,total)
                n+=1;pos+=p>0
            classes+=1
    print('profiles',len(profile),'supported states',classes,'inequalities',n,'positive',pos)
    raw=array('I');raw.frombytes(Path('.work/firstexpose_'+base+'.bin.units').read_bytes())
    low=array('I');low.frombytes(Path('.work/firstsieve_'+base+'.bin').read_bytes())
    assert sys.byteorder=='little'
    rows=49*105;offset=0;checked=0
    for j,l in enumerate(L):
        for a in range(105):
            for i in reversed(range(49)):
                z=offset+(48-i)*105*l
                V=[raw[z+x] for x in range(a,105*l,105) if x%l]
                assert min(V)==low[rows*j+i*105+a]
                if i!=48:
                    assert all(raw[z+x]>=raw[z-105*l+x] for x in range(a,105*l,105))
                checked+=1
        offset+=rows*l
    assert offset==len(raw)
    print('retained minima',checked,'source units',offset)
    verify_price(key+'_137')

def verify_price(key):
    h,*rows=getdata('resprice_'+key+'.csv')
    assert h=='curves,105,4,2,23,23,48,16,137,'+str(S)
    pure=Counter()
    total=Counter()
    for line in rows:
        t,*v=line.split(',');v=list(map(int,v))
        if t=='direct':
            group,p,x=v;pure[p]+=x
        else:
            assert t=='fee'
            for k,x in enumerate(v[1:]):total[k]+=x
    L,d,D=read('105_15_4_23_2_23_12_137')
    assert set(pure)=={q for q,i,j in D}
    assert sum(pure.values())<=total[1]
    print('direct groups',len(pure),'main before',ceil(F(d[1,1][1]*10**18,S)),
          'main after',ceil(F(total[1]*10**18,S)))

def show(key):
    r,r0,u,z,c,p,j,h,w,q=map(int,key.split('_'))
    l,d,_=read('_'.join(map(str,(r,r0,u,z,c,p,j,q))))
    head,*rows=getdata('resprice_'+key+'.csv')
    assert head=='curves,'+','.join(map(str,(r,u,c,p,h,u*j,w*u,q,S)))
    bands=[]
    for line in rows:
        t,a,*row=line.split(',')
        assert t=='fee' and int(a)==len(bands) and len(row)==11
        bands.append(list(map(int,row)))
    assert len(bands)==j//w+1
    new=list(map(sum,zip(*bands)))
    del d[-1,-1]
    old=[sum((1+(a!=b))*v[i] for (a,b),v in d.items()) for i in range(11)]
    assert h in (p,q) and (h==p or q<=997)
    deduct=[max(0,a-b) if i>1 or h==p else 0 for i,(a,b) in enumerate(zip(d[1,1],new))]
    answer=[a-b for a,b in zip(old,deduct)]
    def fmt(a):
        print(*[ceil(F(n*10**18,S)) for n in [*a[1:7],sum(a[:7]),sum(a)]])
    print(key,'to997 to9973 to2^18 to2^21 to2^24 to2^28 sum24 sum64')
    fmt(d[1,1]);fmt(new);fmt(deduct);fmt(answer)

    return old,d[1,1],new

def join(u):
    src=f'105_105_{u}_43_2_97_40'
    a=src+'_97_4_251'
    b=src+'_251_2_251'
    old,main,A=show(a)
    old2,main2,B=show(b)
    assert old==old2 and main==main2 and A[0]==B[0]==0
    low={}
    for s in getdata('resprice_'+a+'.direct'):
        tag,i,p,x=s.split(',')
        assert tag=='direct' and (int(i),int(p)) not in low
        low[int(i),int(p)]=int(x)
    primes=[p for p in fk.primes_upto(251) if p>97]
    assert set(low)=={(i,p) for i in range(11) for p in primes}
    assert 0<sum(low.values())<=A[1]
    B[1]+=sum(low.values())
    joint=[t-x+min(x,y,z) for t,x,y,z in zip(old,main,A,B)]
    print('joint',u,'direct',len(primes),'low',ceil(F(sum(low.values())*10**18,S)))
    print('final',*[ceil(F(n*10**18,S)) for n in [*joint[1:7],sum(joint[:7]),sum(joint)]])

if __name__=='__main__':
    if sys.argv[1]=='check':curves()
    elif sys.argv[1]=='join':join(int(sys.argv[2]))
    else:
        for key in sys.argv[2:]:show(key)
