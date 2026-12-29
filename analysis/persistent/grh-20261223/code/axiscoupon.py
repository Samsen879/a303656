"""Here: python3 -I -B -S code/axiscoupon.py 3072 3 | cmp - code/receipts/axiscoupon3072_3.txt"""
from math import gcd,lcm,prod,ceil
from pathlib import Path
from collections import defaultdict
from hashlib import sha256
from fractions import Fraction as F
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import S,J,factor,inflate,root,fk
from needle import gamma16
from divcheck import divisors
from rangesquare import read
def parse(n,s):
    out=[[0]*6 for _ in range(3)]
    seen=[];m=parts=t=0
    for path in sorted(root.glob(f'axiscoupon_{n}_{s}_*.txt')):
        i,j=map(int,path.stem.split('_')[-2:])
        assert not parts or parts==j
        assert (root/f'rangesquare_{n}_{s}_{i}_{j}.csv').exists()
        parts=j;seen.append(i)
        a,*b=path.read_text().splitlines()
        key,*c=a.split();assert key=='caps'
        num,cells,peak=map(int,c)
        assert 0<=peak<=num<=cells<=8192*num
        m+=num;t+=cells
        for r,line,k in zip(out,b,['diag','both','one'],strict=True):
            key,*c=line.split();assert key==k
            u,v,w,x,y,z=map(int,c)
            assert u>=v>=0 and w>=x>=y>=0 and z>=y and bool(z)==bool(y)==bool(v)
            if k=='diag':assert u==v==num
            if k=='both':assert u%2==0 and v%2==0 and u<=num*max(0,peak-1)
            if k=='one':assert u<=cells
            r[:]=[a+int(b) for a,b in zip(r,c,strict=True)]
    assert parts>=1 and sorted(seen)==list(range(parts))
    special=0
    for a in root.glob(f'rangesquare_{n}_{s}_*.csv'):
        for r in csv.reader(a.open()):
            if r[0]=='group':special+=int(r[4])
    assert special==m==out[0][0]
    return out,m,t
def direct(n):
    # Literal oriented pairs on all tiny tops which include >=1 exceptional label.
    path=Path(f'.work/selplus_{n}_3_13.rows.csv')
    note=(root/f'selplus_{n}.txt').read_text().splitlines()[0]
    assert sha256(path.read_bytes()).hexdigest() in note
    def unit(r):return J*r/inflate(r)
    def loss(r,h,g,G,w,u,d):
        D=lcm(h,g)
        k=D//d//max(h//gcd(h,d),g//gcd(g,d))
        assert D==d*k*max(h//gcd(h,d),g//gcd(g,d))
        return F(w*max(0,G-16*k),G)
    a=defaultdict(list)
    for row in csv.reader(path.open()):
        p,q,h,g=map(int,row)
        if p<=1<<41:continue
        assert p<n<<31 and q<=31
        D=lcm(h,g);G=gamma16(D,h,g);r=D
        while r%q==0:r//=q
        g1=S*inflate(r)/D
        a[q].append((r,h,g,G,ceil(g1*G/16),ceil(g1)))
    for s in [0,1]:
        chk,m,t=parse(n,s)
        ans=[[0]*6 for _ in range(3)]
        N=U=V=0
        for q,rows in a.items():
            if (q>3)!=bool(s):continue
            N+=len(rows)
            for i,y in enumerate(rows):
                r,h,g,G,w,u=y
                if G==16:continue
                U+=len(divisors(r))
                for d in divisors(r):
                    b=loss(*y,d)
                    assert b>=0
                for H in [h,g]:
                    Q=lcm(h,g)//r
                    if H%Q:continue
                    K=lcm(h,g)//H
                    # Exact local mean in (1879), before the truncation by Gamma.
                    f=fk.factorize(r)
                    z=prod(1+F(p-1,p)*(v+(inflate(p)-1)*(v==f[p])) for p,v in fk.factorize(K).items())
                    z0=F()
                    for d in divisors(r):
                        dd=F(1)
                        for p,b in fk.factorize(d).items():
                            dd*=p**b/inflate(p)-p**(b-1)/inflate(p**(b-1))
                        z0+=dd*K*gcd(H,d)/d
                    assert z==z0*inflate(r)/r
                indexed=defaultdict(int)
                def charge(s,d,v,t,b):
                    a=loss(*y,d)
                    c=unit(d);assert int(c)==c
                    vals=[1,int(a>0 or b>0),w*v*c,(w*v-u*t)*c,max(v*int(a),w*int(b))*c,max(v*ceil(a),w*ceil(b))*c]
                    ans[s][:]=[k+int(l) for k,l in zip(ans[s],vals)]
                for k,x in enumerate(rows):
                    d=gcd(r,x[0])
                    V+=1
                    if x[3]==16:indexed[d]+=x[4]
                    else:charge(int(k!=i),d,x[4],x[5],loss(*x,d))
                for d,v in indexed.items():charge(2,d,v,v,F())
        assert ans==chk and U==t
        print('tiny',s,N,m,t,V,'PASS')
def main(n,h):
    direct(n)
    count=vis=0;total=diag=F()
    parts=[[F()]*4 for _ in range(3)]
    for s in range(h):
        (a,b),_=read(n,s)
        x=sum(map(sum,a))
        rows,labels,t=parse(n,s)
        count+=labels;vis+=t
        for i,r in enumerate(rows):
            c=factor(s)*(2 if i==2 else 1)
            for j,v in enumerate(r[2:]):parts[i][j]+=c*v
        total+=x;diag+=b
        print('lift',s,labels,t,*(r[1] for r in rows))
    assert sum(t[0] for t in parts)<=total and parts[0][0]<=diag
    assert parts[0][2]*33>=parts[0][1]*17*(1-F(1,1<<20))
    scale=10**18
    err=(1+F(1,1<<22))**2
    print('total labels with G>16 and divisor cells',count,vis)
    print('x1e18 price and increment (rounded inputs upper), saving (true endpoints)')
    for i,(v,u,a,b) in enumerate(parts):print(i,ceil(v*scale),ceil(u*scale),int(a*scale/err),ceil(b*scale))
    v,u,a,b=map(sum,zip(*parts))
    assert 0<a<=b and b<total
    for label,lo,hi in [('old',total,total),('unit',total-u,total-u),('new',total-b,total-a),
                        ('saving',a,b),('newdiag',diag-parts[0][3],diag-parts[0][2])]:
        print(label,int(lo*scale/err),ceil(hi*scale))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
