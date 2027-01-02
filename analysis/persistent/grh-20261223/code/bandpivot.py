"""Here: python3 -I -B -S code/bandpivot.py base | cmp - code/receipts/bandpivot_base.txt
Here: python3 -I -B -S code/bandpivot.py verify | cmp - code/receipts/bandpivot_verify.txt"""
from fractions import Fraction as F
from math import ceil,sqrt
from pathlib import Path
import sys,io,contextlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from polarprice import reprice
from frontbands import fees,cuts,b as premium
from cellsharp import sharp,R
P=[1,5,7,10,12,14,16,18,21,24,28,32,40,255]
J=len(P)-1
G=[sum(x>=t for t in [18,21,24,28,32]) for x in P[:-1]]
assert len(fees)==6 and G[0]==0 and G[-1]==5
U=10**18
W=10**11
GOAL=(F(1,5)-F('.000369633'))**2
def base():
    ref=(R/'signprice_1024_4_12.txt').read_text()
    with contextlib.redirect_stdout(io.StringIO()) as f:
        sm,v=reprice(1024,[4,12],'sign')
    assert f.getvalue()==ref
    q=sharp(4096)
    assert len(q)==41 and sum(q)<F(260803,10**8)
    A=[ceil(U*sum(q[l:h])) for l,h in zip(P,P[1:])]
    print('A',*A)
    print('G',*G)
    rows=[]
    for i in [0]+list(range(2,len(cuts)-1)):
        z=[ceil(U*(sm[c] if not i else v[c][i]**2)) for c in range(4)]
        rows.append(z)
        print(i,cuts[i],cuts[2 if not i else i+1],*z)
    for c,x in enumerate(ref.splitlines()[-4:]):
        assert sum(t[c] for t in rows)<=1000*int(x.split()[1])+34
def get():
    t=(R/'bandpivot_base.txt').read_text().splitlines()
    A=[F(int(a),U) for a in t[0].split()[1:]]
    assert len(A)==J and min(A)>0
    assert list(map(int,t[1].split()[1:]))==G
    Fset=[]
    for i,line in zip([0]+list(range(2,len(cuts)-1)),t[2:],strict=True):
        l,y,z,*a=map(int,line.split())
        assert l==i and y==cuts[i] and z==cuts[i+1 if l else 2]
        ix=[j for j in range(J) if 1<<P[j]<(z if i else 32) and 1<<P[j+1]>y]
        assert ix
        Fset.append((ix,[F(r,U) for r in a]))
    return A,Fset

def assign(mass,lower,weight):
    # maximize sum of weight[i] * sqrt(added[i] + lower[i])
    k=[v*v for v in weight];order=sorted(range(len(k)),key=lambda j:lower[j]/k[j])
    i=0;t=0
    for j in order:
        if i and t*k[j]<=lower[j]:break
        i+=k[j];mass+=lower[j];t=mass/i
    return [max(0,t*a-b) for a,b in zip(k,lower)]
def plan(A,B,c,scale,target,n=25,profile=None):
    L=[[0.] * J for _ in range(4)]
    tasks=[]
    for ix,v in B:tasks.append([0,ix,float(v[c]),[0.]*len(ix)])
    for g,z in enumerate(fees):
        ix=[j for j,h in enumerate(G) if g==h]
        tasks.append([1,ix,float(z*z),[0.]*len(ix)])
    ix=[j for j,h in enumerate(G) if h>=2]
    tasks.append([2,ix,float(premium**2),[0.]*len(ix)])
    L[3]=[float(x)*a*a for x,a in zip(A,scale)]
    if profile is not None:
        for j in range(J):L[3][j]+=target*profile[j]
    else:
        tasks.append([3,list(range(J)),target,[0.]*J])
    for step in range(n):
        for t,ix,mass,pos in tasks:
            if len(ix)==1 and step:continue
            lo=[max(0.,L[t][j]-r) for j,r in zip(ix,pos)]
            if len(ix)==1:v=[mass]
            else:
                k=[sum(sqrt(row[j]) for i,row in enumerate(L) if i!=t) for j in ix]
                v=assign(mass,lo,k)
            for j,x,b in zip(ix,v,lo):L[t][j]=b+x
            pos[:]=v
    res=[]
    for j in range(J):
        x=[sqrt(row[j]) for row in L]
        y=sum(x)
        t=[max(1,int(W*z/y)) if z else 0 for z in x]
        t[-1]=W-sum(t[:-1])
        res.extend(t)
    return res
def verify(A,B,c,scale,res):
    assert len(res)==4*J
    a=[res[4*j:4*j+4] for j in range(J)]
    assert all(sum(k)==W and min(k)>=0 and k[3] for k in a)
    y=sum(v[c]*W/min(a[j][0] for j in ix) for ix,v in B)
    u=sum(f*f*W/min(a[j][1] for j,g in enumerate(G) if g==i) for i,f in enumerate(fees))
    w=premium**2*W/min(a[j][2] for j,g in enumerate(G) if g>=2)
    l=sum(z*r*r*W/k[3] for z,r,k in zip(A,scale,a,strict=True))
    rem=GOAL-y-u-w-l
    return rem,[F(W,k[3]) for k in a],(y,u,w,l)
def solve(A,B,c,scale,profile=None):
    l=0;h=.04
    for _ in range(25):
        t=(l+h)/2
        r=plan(A,B,c,scale,t,6,profile)
        rem,z,_=verify(A,B,c,scale,r)
        v=max(z) if profile is None else sum(x*y for x,y in zip(profile,z))
        if rem/v>t:l=t
        else:h=t
    return plan(A,B,c,scale,l,35,profile)
def show(mode):
    A,B=get()
    if mode=='plans':
        for c in range(4):
            for k in (1,2,3):
                print(c,k,*solve(A,B,c,[k]*J))
        return
    src=(R/'bandpivot_plans.txt').read_text().splitlines()
    assert len(src)==12
    for n,row in enumerate(src):
        c,k,*r=map(int,row.split())
        assert (c,k)==(n//3,n%3+1)
        rem,z,terms=verify(A,B,c,[k]*J,r)
        assert rem>0
        s=int(rem/max(z)*10**9)
        assert F(s,10**9)*max(z)<rem
        print('cap',c,k,s,'rem',int(rem*U),'terms',*(ceil(t*U) for t in terms))
        print('all in one',*(int(rem/v*10**9) for v in z))
if __name__=='__main__':
    if sys.argv[1]=='base':base()
    else:show(sys.argv[1])
