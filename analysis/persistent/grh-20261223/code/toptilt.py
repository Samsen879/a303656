"""Here: python3 -I -B -S code/toptilt.py | cmp - code/receipts/toptilt.txt"""
import csv
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import ceil, gcd, isqrt, lcm
from pathlib import Path
import os, subprocess, sys, tempfile
sys.path.insert(0,str(Path(__file__).resolve().parent))
import selector as sc
from selector import S,N,R

SOURCE=R/'toptilt.rows.csv'
FILES=('3_19','23_29','31_31')

def rows():
    assert sha256(SOURCE.read_bytes()).hexdigest()=='db1c52ec22bbe1ad146af1bf43cec75a72767ff8a9ffa4634a36650b9530fbd5'
    groups=defaultdict(list)
    for p,q,h,g in map(lambda v:map(int,v),csv.reader(SOURCE.open())):
        groups[q].append((p,h,g))
    assert sum(map(len,groups.values()))==64785
    assert tuple(groups)==(3,5,7,11,13,17,19,23,29,31)
    return groups

def rt(a):
    return isqrt(a-1)+1

@lru_cache(None)
def cost(p):
    _,q,h,g,n,D,m,l,r=sc.params(p)
    Z,B,C,H,G,Q,lin,diag=sc.coeff(p)
    k=D//n
    bound=16*D//max(h,g)
    if D>300001:
        if 16*k*k<=D:bound=16
        else:
            j=1
            while j**3*D<41**3*k*k:j*=2
            a=j//2
            while a+1<j:
                mid=(a+j)//2
                if mid**3*D>=41**3*k*k:j=mid
                else:a=mid
            assert (j-1)**3*D<41**3*k*k<=j**3*D
            bound=min(bound,j)
    assert bound>=16
    b=min(B,ceil(F(bound*Z,16)))
    return (Z,b,C,H,G,Q,lin,diag)

def once(p,i):
    x=sc.params(p)
    a=N*sc.infl(x,x)*cost(p)[i]/S
    assert a.denominator==1 and 0<a<2**88
    return int(a)

@lru_cache(None)
def edge(p,t):
    x,y=sc.params(p),sc.params(t)
    q=x[1]
    assert q==y[1] and p>=t
    u,v,d=[gcd(i,j) for i,j in zip(x[-3:],y[-3:])]
    lo,hi=sc.cut(x,y,d)
    def mixed(x,y):
        Z,B,C,H,G,Q,_,_=cost(y[0])
        # Compute from the actual rectangular widths.
        w=gcd(u*(x[5]//x[2]),v*(x[5]//x[3]))
        assert w==sc.w(x,y,d)
        z=C*(w-1)-(gcd(v,x[5]//x[2])-1)*H-(gcd(u,x[5]//x[3])-1)*G-(lo-1)*Q
        assert z>=0
        return cost(x[0])[0]*(B+z)
    def moment(x):
        *_,lin,diag=cost(x[0])
        div=4 if p==t and x[2]==x[3] else 2
        return rt(ceil(F(diag,div))+lin*u*v)
    xz,xb,xc,*_=cost(p)
    yz,yb,yc,*_=cost(t)
    Q=x[5]//x[-1]
    T=y[5]//y[-1]
    a=xz*yz*hi
    if p!=t:
        step=1
        while step*q<=min(Q,T,4096):
            A,B=sc.gen(t,step*q)
            if pow(9,A*(x[5]//(step*q)),p)!=pow(25,B*(x[5]//(step*q)),p):break
            step*=q
        a=ceil(F(a*(Q-step),Q))
        a=ceil(F(a*(T-step),T))
    c=min(moment(x)*moment(y),xb*yb+xc*yc*(u*v-1))
    k=sc.infl(x,y)*3**10
    assert k.denominator==1
    basic=[int(k)*ceil(F(z,2**38)) for z in (a,mixed(x,y),mixed(y,x),c)]
    assert all(0<=e<=f for e,f in zip(basic,sc.formula(p,t,True)))
    for m,(i,j) in enumerate(product(range(2),repeat=2)):
        if p==t and i!=j:continue  # Unused entries on the diagonal.
        basic[m]=min(basic[m],ceil(F(once(p,i),T)),ceil(F(once(t,j),Q)))
        if p!=t:basic[m]=min(basic[m],rt(edge(p,p)[3*i])*rt(edge(t,t)[3*j]))
    return tuple(basic)

def audit(v,parity,actual):
    active={p:sc.active(p,parity) for p in v}
    def idx(p,x):return int(x or not active[p])
    def d(p,x):return edge(p,p)[3*idx(p,x)]
    def value(p,t,x,y):
        if t>p:return value(t,p,y,x)
        return edge(p,t)[2*idx(p,x)+idx(t,y)]
    pairs=[(p,t)for p in v for t in v if p>t]
    def price(z):
        return sum(d(p,z[p]) for p in v)+2*sum(value(p,t,z[p],z[t]) for p,t in pairs)
    r=price(dict.fromkeys(v,0))
    m=price(dict.fromkeys(v,1))
    star=sum(max(d(p,x)+sum(max(value(p,t,x,y) for y in (0,1)) for t in v if t!=p)
                 for x in (0,1)) for p in v)
    J={(p,t):sum((-1)**(a+b)*value(p,t,a,b) for a,b in product((0,1),repeat=2)) for p,t in pairs}
    slope={p:price({t:int(t==p) for t in v})-r+sum(max(J[q],0) for q in pairs if p in q) for p in v}
    first=r+sum(max(x,0)for x in slope.values())
    a0=r
    count=down=0
    for (p,t),j in J.items():
        v1=max(0,min(j,max(slope[p],slope[t]),-min(slope[p],slope[t])))
        v2=max(0,min(-2*j,slope[p],slope[t]))
        count+=v1>0
        down+=v2>0
        a0+=v2
        s=1 if slope[p]>=slope[t] else -1
        slope[p]-=s*v1+v2
        slope[t]+=s*v1-v2
    last=a0+sum(max(x,0)for x in slope.values())
    assert actual==[m,r,star,first,last,min(star,last),count,down,sum(x>0 for x in slope.values())]
    prices=[]
    for flags in product(*[(0,1) if active[p] else (1,) for p in v]):
        z=dict(zip(v,flags))
        y=price(z)
        assert y<=a0+sum(slope[p]*z[p]for p in v)
        prices.append(y)
    assert min(star,last)>=max(prices)>=max(r,m)
    return len(prices)

def sample(groups):
    table={}
    nm=cases=0
    for q,lines in groups.items():
        def k(row):return lcm(*row[1:])//gcd(*row[1:])
        choices=[lines[j*(len(lines)-1)//7] for j in range(8)]
        choices+=sorted(lines,key=k)[-2:]+[min(lines,key=lambda r:lcm(*r[1:]))]
        choices+=sorted((row for row in lines if row[1]==row[2]),key=k)[:1]
        batch=sorted(set(choices))
        v=[p for p,h,g in batch]
        nm+=len(v)
        for p,h,g in batch:assert (q,h,g)==sc.params(p)[1:4]
        table[q]=v
    data=''.join(','.join(map(str,sc.params(p)[:4]))+'\n' for v in table.values() for p in v)
    Path('.work').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir='.work') as folder:
        exe=Path(folder)/'toptilt'
        subprocess.run(['g++','-O3','-std=c++17','-Wall','-Wextra','code/toptilt.cpp','-o',exe],
                       check=True,env=dict(os.environ,TMPDIR=str(Path(folder).resolve())))
        out=subprocess.run([exe,'3','31','detail'],text=True,input=data,
                           capture_output=True,check=True)
    seen=set()
    ne=0
    for r in csv.reader(out.stdout.splitlines()):
        if r[0]=='pair':
            p,t,*a=map(int,r[1:])
            assert (p,t)not in seen and tuple(a)==edge(p,t)
            seen.add((p,t))
        else:
            assert r[0]=='row'
            q,n,z,_,*line=map(int,r[1:])
            assert z==n*(n-1)//2 and len(line)==36 and n==len(table[q])
            ne+=z+n
            for j in range(4):cases+=audit(table[q],j,line[9*j:9*j+9])
    assert ne==len(seen)==sum(len(v)*(len(v)+1)//2 for v in table.values())
    print('fibrekit labels, pair tables, enumerated choices',nm,ne,cases)
    print('small D, reduced means, distinct pairs same orders one side',
          sum(sc.params(p)[5]<=300001 for v in table.values() for p in v),
          sum(cost(p)[1]<sc.coeff(p)[1] for v in table.values() for p in v),
          sum(p!=t and any(sc.params(i)[2]==sc.params(i)[3] for i in (p,t)) for p,t in seen))

def aggregate(groups=None):
    groups=groups or rows()
    old={}
    for a in ('3_13','17_31'):
        for row in csv.reader((R/f'topsel_1024_{a}.csv').open()):
            q,n,z,u,_,_,*other=map(int,row[1:])
            assert row[0]=='row' and q not in old and n==len(groups[q])
            old[q]=(z-n,u,other)
    result={}
    for a in FILES:
        for row in csv.reader((R/f'toptilt_{a}.csv').open()):
            q,n,z,u,*costs=map(int,row[1:])
            assert row[0]=='row' and q not in result and n==len(groups[q])
            assert z==n*(n-1)//2 and (z,u)==old[q][:2] and len(costs)==36
            v=[]
            for i in range(4):
                vals=costs[i*9:i*9+9]
                m,r,s,h,l,t,plus,minus,rem=vals
                assert 0<=max(m,r)<=t==min(s,l) and l<=h
                assert 0<=plus+minus<=z and 0<=rem<=n
                assert i or m==r==s==h==l==t
                orig=old[q][2][i*6:i*6+6]
                assert m<=orig[0] and r<=orig[1] and s<=orig[3]
                v.append(vals)
            result[q]=v
    assert old.keys()==result.keys()==groups.keys()
    return result

def prices(data):
    return [F(sum(data[q][i][5] for q in data),N) for i in range(4)]

def display(data):
    from paidcheck import prefix
    old,_=prefix(16)
    print('q, n of prices 4, denominator',N)
    for q in data:print(q,*[p[5] for p in data[q]])
    print('columns: c, up e-18 old all ref star first last best, counts + - rem, saving down e-18')
    for i,new in enumerate(prices(data)):
        v=[sum(z) for z in zip(*(x[i] for x in data.values()))]
        assert new<old[i] and new==F(v[5],N)
        print(i,ceil(old[i]*10**18),*[ceil(F(z*10**18,N)) for z in v[:6]],*v[6:],int((old[i]-new)*10**18))
    print('PASS')

if __name__=='__main__':
    groups=rows()
    sample(groups)
    if sys.argv[1:]!=['sample']:display(aggregate(groups))
