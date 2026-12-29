"""Here: bash code/qbench.sh 4 16 3001 3012 list && bash code/qmask.sh 4 16 3001 3012 && python3 -I -B -S code/qmask.py"""
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qgrant import prime,read,BASE
scale=BASE<<20
cap=27

def get(path,intervals):
    v=Path(path).read_text().splitlines()
    tag,k,b,l,n,h=v[0].split()
    k,b,l,n,h=map(int,(k,b,l,n,h))
    assert tag=='mask' and b==cap and l==20 and k==len(intervals)==len(v)-2
    assert 0<n<=h<=k*n
    rows=[]
    for i,(r,edge) in enumerate(zip(v[1:-1],intervals,strict=True)):
        a,b,t,*w=map(int,r.split())
        assert (a,b)==edge and 0<=min(w)<=max(w)<=t and w[i]==0 and len(w)==k
        rows.append([t,*w])
    assert v[-1]==f'end {sum(row[0] for row in rows)}'
    return n,h,rows

def combine(N,s,v,logs,cols):
    assert N in (4096,4608) and s>=8
    t=8 if s<11 else 11
    root=Path(__file__).resolve().parent/'receipts'
    intervals=[tuple(map(int,r.split()[:2]))for r in
        (root/f'qmatrix_4608_{t}.txt').read_text().splitlines()]
    k=len(v)
    assert intervals[:k]==[(a,b)for a,b,_,_ in v]
    raw=[[0]*(k+1) for _ in v]
    files=[]
    for r in logs:
        path=Path(r.split()[1].replace('qgrant_','qmask_'))
        files.append(f'{sha256(path.read_bytes()).hexdigest()}  {path}')
        _,_,matrix=get(path,intervals)
        for a,m in zip(raw,matrix[:k],strict=True):
            for i in range(k+1):a[i]+=m[i]
    dest=Path('.work')/f'qmask_{N}_{s}.sha256'
    dest.write_text('\n'.join(files)+'\n')
    for (a,b,_,_),row in zip(v,raw,strict=True):
        g=cols[(a-1024)//2:(b-1024)//2]
        price=sum(sum(u[:14])for u in g)
        # qgrant truncates each 2-block, each top group and each w separately.
        assert price<=row[0]//scale<=(price+(b-a)*7*len(files))*131072//131071
        for u in g:u[:14]=[0]*14
    return [[x//scale for x in r]for r in raw]

def pilot():
    s='4_16_3001_3012.txt'
    g=Path('.work/qgrant_'+s)
    m=Path('.work/qmask_'+s)
    b=Path('.work/qbench_'+s)
    print('input sha256',sha256(b.read_bytes()).hexdigest())
    values=read(g)
    intervals=[(j,j+2)for j in range(4,16,2)]
    a,h,rows=get(m,intervals)
    # Direct product, no precomputed masks or repeated-exponent recursion.
    mod=prod(i for i in range(3,74,2) if prime(i))
    primes=[i for i in range(3,3002,2) if prime(i)]
    V=[[0]*7 for _ in range(6)]
    T=[[0]*7 for _ in range(6)]
    C=[[0]*7 for _ in range(6)]
    hits=alive=cnt=0
    for line in b.open():
        if line.startswith('stats'):break
        p,q,c,d=map(int,line.split())
        assert d%q==0 and p==2*c*d+1
        cnt+=1
        if c>27 or d%(q*q)==0:continue
        i=(p>>32)-2
        r=y=d//q
        div=[]
        for f in primes:
            if f*f>y:break
            if y%f==0:
                div.append(f)
                while y%f==0:y//=f
        if y>1:div.append(y)
        # Compute 3^20 I(r)^2 and multiply by (r/u)/I(r/u)
        # and the local corrections j(f)/(f/I(f)) or 1-1/f.
        t=BASE
        for f in div:t=t*16//9 if f<=31 else t*4
        m0=(1<<116)//(d*d)
        for u in range(1,28//c+1,2):
            w=u*c
            if w>27 or r%u:continue
            e=r//u
            score=t*e
            den=1
            for f in div:
                if e%f:continue
                x,z=(4,3) if f<=31 else (2,1)
                score*=z*(f-1) if e%(f*f)==0 else z*f-x
                den*=f*x
            n,rem=divmod(score,den)
            assert not rem
            v=(n*m0)>>24
            hits+=1
            x=q*e
            assert p==2*x*w+1
            V[i][0]+=v
            T[i][0]+=v
            C[i][0]+=v
            # For each other batch explicitly test every eligible integer odd multiple.
            for j,(l,r1) in enumerate(intervals,1):
                low=((l<<30)//x+1)|1
                high=((r1<<30)-1)//x
                if not any(gcd(2*x*k+1,mod)==1 for k in range(low,high+1,2)):
                    V[i][j]+=v
                else:alive+=1
                if high<low:T[i][j]+=v
                if ((l*w//(2*i+6)+1)|1)*(2*i+4)>=r1*w:C[i][j]+=v
    assert V==rows and (hits,alive)==(a,h)
    assert cnt==sum(o[0] for o in values)
    for i in range(6):
        assert sum(values[i][3][:14])<=V[i][0]//scale
        assert all(x<=y<=z for x,y,z in zip(C[i],T[i],V[i],strict=True))
    print('pilot',cnt,hits,alive,'entries',36)
    for key,Q in [('previous',C),('exact',T),('screen',V)]:
        print(key,'total excluded x2^72',sum(sum(r[1:]) for r in Q)//scale)
    print('PASS')
if __name__=='__main__':pilot()
