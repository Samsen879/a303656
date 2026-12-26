"""Here: bash code/append_test.sh, which does
python3 -I -B -S code/append.py test
After bash code/append.sh 256 0 3 4 22: python3 -I -B -S code/append.py .work/add256_0_3.csv
"""
from collections import defaultdict
from math import ceil
from fractions import Fraction as F
from pathlib import Path
import sys,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import root,toy,correction,readcost,factor,profile
from windows import read,total,exact,band
from bill import merge

def formula(groups):
    d=defaultdict(lambda:[0,F()])
    t=defaultdict(lambda:[0,F()])
    S=1<<180
    def inc(y,z):
        y[0]+=1;y[1]+=int(S*z)
    for q,rows in groups.items():
        for v in rows:
            p,_,h,g=v
            k=band(q);i=int(p>1<<38)
            inc(d[k,i],exact(v,v))
            for w in rows:
                a,_,u,b=w
                j=int(a>1<<38)
                m=0 if h==g and u==b else 1 if h==g or u==b else 2 if h*b==g*u else 3
                inc(t[k,min(i,j),max(i,j),m],exact(v,w))
    for cut in (1,7,16,100000):
        with open('.work/addtoy.csv','w') as out:
            subprocess.run(['.work/addtoy','256','0','35','2','18',str(1<<39),str(cut),'.work/mix'],
                           stdout=out,stderr=subprocess.DEVNULL,check=True)
        h,g,z,r=read('.work/addtoy.csv')
        assert h==(10000000,1<<39,38,3)
        assert sum(v[0] for v in g.values())==len(groups)
        for a,b in ((d,r),(t,z)):
            assert a.keys()==b.keys()
            for key,(n,x) in a.items():
                m,l,u=b[key]
                assert n==m and l*S<=x+n and x<=u*S
        print('cut',cut,'terms',total(z)[0],'cells',len(z),'PASS')

def early():
    h,_,a,_=read('.work/add8_0_4.csv')
    assert h==(10**7,1<<34,33,3)
    tab={}
    for f in ('fee128_0_3.csv','fee128_3_4.csv'):
        _,_,t,_=read(root/f)
        assert tab.keys().isdisjoint(t)
        tab.update(t)
    delta=correction()
    y=readcost('.work/cost8_4_0_4.csv')
    for s in range(4):
        for k,col in enumerate(('inner','cross')):
            m,lo,hi=total(tab,lambda c:c[0]==s and c[2]==11 and (c[1]<11)==k)
            if s==3:
                m+=delta[2*k];lo+=delta[2*k+1];hi+=delta[2*k+1]
            n,x,z=total(a,lambda c:c[0]==s and c[2]==1 and (c[1]==0)==k)
            assert n==m==y[s][col] and x<=hi and z>=lo and y[s]['Li' if not k else 'Lc']*factor(s)<=z
            assert y[s]['Ui' if not k else 'Uc']*factor(s)>=x
    print('early prices',total(a,lambda c:c[2]==1)[0],'PASS')
def bounds(x):
    n,l,u=x
    return n,int(10**18*l),ceil(10**18*u)
def cells(p):
    n,i,j=map(int,Path(p).stem[3:].split('_'))
    assert n==256 and 0<=i<j<=35
    h,b,t,d=read(p)
    assert h==(10**7,1<<39,38,3)
    full=profile(256,root);base=profile(128,root)
    for s in range(6):
        ix=[k for k in range(i,j) if band(full[k]['q_min'])==s]
        assert b[s]==tuple(sum(full[k][z] for k in ix) for z in ('groups','ordered'))
        assert total(t,lambda k:k[0]==s and k[2]==0)[0]==sum(base[k]['ordered'] for k in ix)
        assert total(d,lambda k:k[0]==s and k[1]==0)[0]==sum(base[k]['labels'] for k in ix)
        assert total(d,lambda k:k[0]==s)[0]==sum(full[k]['labels'] for k in ix)
    return i,j,b,t,d
def collect(folder,stop):
    pos=0;tab={};diag={}
    files=sorted(Path(folder).glob('add256_*_*.csv'),key=lambda p:int(p.stem.split('_')[1]))
    for p in files:
        if pos==stop:break
        i,j,_,a,b=cells(p)
        assert i==pos and i<j<=stop
        merge(tab,a);merge(diag,b)
        pos=j
    assert pos==stop
    return tab,diag
def compare_base(t,d,stop):
    base={};base_d={};pos=0
    for f in sorted(root.glob('fee128_*_*.csv'),key=lambda p:int(p.stem.split('_')[1])):
        if pos==stop:break
        i,j=map(int,f.stem.split('_')[1:])
        assert i==pos and i<j<=stop
        _,_,a,b=read(f)
        merge(base,a);merge(base_d,b)
        pos=j
    assert pos==stop
    for s in range(6):
        for u,v in ((t,base),(d,base_d)):
            x,l,h=total(u,lambda k:k[0]==s and not (k[2] if len(k)==4 else k[1]))
            n,a,b=total(v,lambda k:k[0]==s)
            assert n==x and a<=h and b>=l
    print('base intersections per band, cells and diagonal PASS')
    return base,base_d

def brief(t,d):
    print('labels',total(d)[0],total(d,lambda k:k[1]==1)[0])
    for name,m in (('total',t),('diagonal',d)):
        print(name,*bounds(total(m)))
    for name,f in (('old',lambda k:k[2]==0),('added',lambda k:k[2]==1),
                   ('cross',lambda k:k[2]>k[1]),('inner',lambda k:k[1]==1)):
        print(name,*bounds(total(t,f)))
    for s in range(6):print('band',s,*bounds(total(t,lambda k:k[0]==s and k[2]==1)))
def assemble(stop):
    t,d=collect(root,stop)
    base,_=compare_base(t,d,stop)
    print('stop',stop,'bounds in units of 1e-18')
    brief(t,d)
    x=total(base,lambda k:k[2]>8)
    y=total(t,lambda k:k[2]==1)
    print('increment from F',*bounds(tuple(a+b for a,b in zip(x,y))))
    if stop==35:
        print('W5 sufficient remainder',38818519988250877-bounds(tuple(a+b for a,b in zip(x,y)))[2])
if __name__=='__main__':
    if sys.argv[1]=='test':early();formula(toy())
    elif sys.argv[1]=='report':assemble(int(sys.argv[2]))
    else:
        i,j,_,a,b=cells(sys.argv[1])
        print('slices',i,j)
        brief(a,b)
