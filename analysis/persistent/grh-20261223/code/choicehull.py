"""Here: python3 -I -B -S code/choicehull.py 31 | cmp - code/receipts/choicehull31.txt"""
from collections import Counter,defaultdict
from itertools import product
from functools import cmp_to_key
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from freqprice import supply,run,pay

def ratio(a,b):
    t=a[0]*b[1]-a[1]*b[0]
    return (t>0)-(t<0)
order=cmp_to_key(ratio)

def solve(N,groups,c):
    # Return max N(Z)^2 + sum A_i^2 + c A, with one attaining set.
    # Each group has rows (y,x,row index), with y,x strictly positive.
    # Scan t from +infinity toward zero, adding prefixes when they switch.
    moves=[]
    for group in groups.values():
        if len(group)>1:group.sort(key=order)
        a=y=0;stack=[(0,0,0)]
        for i,(r,w,j) in enumerate(group,1):
            a+=w;y+=r;h=a*(a+c)
            while len(stack)>1:
                v,b,l=stack[-1];u,d,_=stack[-2]
                if (h-b)*(v-u)<(b-d)*(y-v):break
                stack.pop()
            stack.append((y,h,i))
        for (w,b,l),(z,h,i) in zip(stack,stack[1:]):
            if h-b<=0:break
            moves.append((h-b,z-w,group,l,i))
    moves.sort(key=order,reverse=True)
    val=N*N;best=val;end=0
    for k,(rise,loss,group,first,last) in enumerate(moves,1):
        val+=rise-loss*(2*N-loss);N-=loss
        assert N>=0
        if val>best:best=val;end=k
    chosen=set()
    for rise,loss,group,first,last in moves[:end]:
        chosen.update(group[i][2] for i in range(first,last))
    return best,chosen

def price(rows,c,top,div,stats):
    old,total,pair,row,up,lo=pay(rows,c,top,div,stats,True)
    if c==0 or up-lo<=1:return old,total,pair,up,up,lo
    groups=defaultdict(list);N=R=0
    for j,((key,L),(v,y,b,a,m,z)) in enumerate(rows):
        N+=y+1;R+=min(m,y,L)+1
        if (z&c).bit_count()==1:
            groups[key].append((y+1,v+1,j))
    if not groups:return old,total,pair,up,up,lo
    val,Z=solve(N,groups,2*R)
    stats['tightened']+=val<up
    A=T=H=0;mass=Counter()
    for j,((key,L),(v,y,b,a,m,z)) in enumerate(rows):
        if j in Z:mass[key]+=v;A+=v
        else:T+=y;H+=min(m,y,L)
    z0=0
    for j,((key,L),(v,y,b,a,m,z)) in enumerate(rows):
        if j in Z:z0+=min((mass[key]+H)*v,v*top//div)
        else:z0+=min(y*T+min(y,m,L)*A,m*top//div)
    stats['improve lower']+=z0>lo
    below=max(z0,lo)
    assert below<=min(val,up)
    return old,total,pair,up,min(val,up),below

def check():
    import random
    R=random.Random(2253)
    tab=Counter()
    cases=tests=0
    for n in range(1,11):
        for _ in range(45):
            m=R.randrange(-50,50);f=R.randrange(0,30)
            groups=defaultdict(list);N=f
            rows=[]
            for j in range(n):
                y=R.randrange(1,30);x=R.randrange(1,30)
                key=R.randrange(4)
                groups[key].append((y,x,j))
                N+=y;h=R.randrange(1,30)
                rows.append(((key,h),(x,y,y,max(x,y),R.randrange(1,40),1)))
            val,Z=solve(N,groups,m)
            z=0
            H=R.randrange(1,800);d=R.randrange(1,10)
            bound=price(rows,1,H,d,tab)
            for choices in product((False,True),repeat=n):
                T={j for j in range(n) if choices[j]}
                A=Y=G=0;C=Counter()
                for j,((k,l),(x,y,_,_,a,_)) in enumerate(rows):
                    if j in T:A+=x;C[k]+=x
                    else:Y+=y;G+=min(l,y,a)
                t=(Y+f)**2+sum(w*w for w in C.values())+m*A
                assert val>=t and (Z!=T or val==t)
                b=0
                for j,((k,l),(x,y,_,_,a,_)) in enumerate(rows):
                    if j in T:b+=min((C[k]+G)*x*d,H*x)
                    else:b+=min((Y*y+min(l,y,a)*A)*d,H*a)
                z=max(z,b);tests+=1
            assert bound[-1]*d<=z<=bound[-2]*d
            cases+=1
    print('sweep',cases,tests,'PASS',*sorted(tab.items()))
if __name__=='__main__':
    check()
    q=int(sys.argv[1])
    if q:run(q,price,'old sum pair quantile upper lower',supply)
