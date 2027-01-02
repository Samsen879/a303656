"""Here: python3 -I -B -S code/midcheck.py 24 1 16 test
Here: python3 -I -B -S code/midcheck.py 45 3 38
Here: python3 -I -B -S code/midcheck.py 44 9 50
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import ceil,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gatecheck import root,outside,base,keys,Y,S
from markscheck import test
from moments import divisors
from offset import parse,val
import combinedparam as cp
def stages(path,rows,groups,j,u,mid):
    assert (j,u)==(24,1)
    read=[s[5:] for s in rows if s.startswith('half ')] if mid else rows
    steps={};bd={}
    for s in read:
        if s.startswith(('step ','root ')):
            a,*r=s.split()
            t=tuple(map(int,r))
            z=bd if a=='root' else steps
            assert t[:-1] not in z
            z[t[:-1]]=t[-1]
    num,=[r for r in rows if r.startswith('midinfo ' if mid else 'use ')]
    changes=int(num.split()[1 if mid else 3])
    assert all(steps[h,29,29,m,i,k]==v for (h,m,i,k),v in bd.items())
    info=((j,u,101,1),groups,steps,None,None)
    prices,beta=parse(root/'offset.txt')
    def fx(s,p,x):return F(val(prices,p)[1],1000) if p>=101 else F(0)
    tabs,n=test(path,info,cp.rate,fx,bonus=True,tangent=0,couple=True,
        shift=True,old=True,scale_mass=F(3,2) if mid else F(1))
    assert n==changes
    return tabs,beta
def replay(tabs,beta):
    # Every permitted order state. Compare all marginal savings without a heap.
    sums={k:0 for k in keys}
    B=16;L=19;moves=better=cases=0
    def gen(p):
        return [p**i for i in range(B+1) if p**i<=2**B]
    def cell(a,b,level):
        i,u=a;j,v=b
        A=tabs[level%2];m=level//2
        l=beta[u&v];r=beta[u];s=beta[v];t=min(r,s)
        x=(m*L+i)*L+j;y=(m*L+j)*L+i
        return ((550-l)*A[0][x]+(l-max(r,s))*A[3][x]+
            (r-t)*A[1][y]+(s-t)*A[1][x]+t*A[2][x])
    for e in product(*map(gen,base)):
        x=prod(e)
        if x>2**B or x%3:continue
        cases+=1
        pr=prod(F(4*(p-1),3*p*n) if n>1 else 1-F(4,3*p) for p,n in zip(base,e))
        key=(min(6,gen(3).index(e[0])),min(3,gen(5).index(e[1])),int(e[2]>1))
        labels=[(min(L-1,(d-1).bit_length()),sum(1<<i for i,p in enumerate(base[1:]) if d%p==0))
                for d in sorted(divisors(x)) if d%3==0]
        n=len(labels)
        m=n.bit_length()-1;l=max(0,m-3);r=m+4
        prices=[[cell(a,b,h) for h in range(2*r+1)] for a,b in zip(labels,reversed(labels))]
        fixed=sum(((2<<m)-n)*t[2*m]+2*(n-(1<<m))*t[2*m+2] for t in prices)
        unit=Y*pr/(550*S)
        trial=[ceil(unit*fixed/n)]
        for step in (2,1):
            top=2*r
            coin=[(3 if h%2==0 else 2)*2**(r-h//2) for h in range(top+1)]
            q=[top]*n
            left=3*2**r-3*n
            base_price=sum(t[top] for t in prices)
            while left:
                rate,i=max((F(t[h]-t[h-step],coin[h-step]-coin[h]),-i)
                           if h>2*l else (F(0),-i)
                           for i,(t,h) in enumerate(zip(prices,q)))
                if rate<=0:break
                i=-i;h=q[i];cost=min(left,coin[h-step]-coin[h])
                base_price-=int(cost*rate)
                left-=cost;q[i]-=step
                moves+=step==1
            trial.append(ceil(unit*base_price))
        sums[key]+=min(trial)
        better+=trial[-1]<min(trial[:-1])
    return sums,(moves,better,cases)
def run(j,u,b,*opt):
    tiny=bool(opt)
    stem=f'{j}_{u}_{b}'+('_test' if tiny else '')
    p=Path('.work')/f'mid_{stem}.txt'
    data=p.read_text().splitlines(True)
    old=''.join(r for r in data if not r.startswith(('half ','mid')))
    ref=Path('.work')/f'gate_{stem}.txt' if tiny else root/f'gate_{stem}.txt'
    if tiny or ref.exists():assert ref.read_text()==old
    if not tiny:
        for basefile,lines in [('gate',old),('combined_old',''.join(r for r in data if not r.startswith(('half ','mid','gate '))))]:
            for where in (root,Path('.work')):
                file=where/f'{basefile}_{stem}.txt'
                if file.exists():assert file.read_text()==lines
                elif where!=root:file.write_text(lines)
    info,=[list(map(int,r.split()[1:])) for r in data if r.startswith('midinfo ')]
    groups=[tuple(map(int,r.split()[1:])) for r in data if r.startswith('group ')]
    gates={};new={}
    for s in data:
        if s.startswith('gate '):
            a,d,h,y,z=map(int,s.split()[1:]);gates[a,d,h]=(y,z)
        if s.startswith('midcell '):
            a,d,h,x=map(int,s.split()[1:]);new[a,d,h]=x
    assert list(gates)==list(new)==keys
    assert all(0<=new[k]<=w for k,(y,w) in gates.items())
    if tiny:
        base0,b1=stages(p,data,groups,j,u,False)
        second,b2=stages(p,data,groups,j,u,True)
        assert b1==b2
        paid,(moves,better,total)=replay([base0,second],b1)
        assert paid==new and [moves,better]==info[1:] and total==618
        print('tiny PASS',total)
    t,=[int(s.split()[-1]) for s in data if s.startswith('initial ')]
    H={k:(y,new[k]) for k,(y,w) in gates.items()}
    V=outside(H,t)
    print('grid',stem,'mid-changes, moves, improved',*info)
    print('before, after, saved floor x1e15',*(ceil(F(sum(w for y,w in d.values())*10**15,Y)) for d in (gates,H)),
           sum(z-new[k] for k,(y,z) in gates.items())*10**15//Y)
    for k in keys:print('cell',*k,*H[k],*V[k])
    print('sum',sum(w for t,w in V.values()))
if __name__=='__main__':run(*map(int,sys.argv[1:4]),*sys.argv[4:])
