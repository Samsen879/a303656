"""Here: bash code/cost39.sh 8 4 0 4 2 20 && python3 -I -B -S code/cost39.py test
With both pilots present: python3 -I -B -S code/cost39.py old
Full: python3 -I -B -S code/cost39.py 256 128 code/receipts
"""
from pathlib import Path
from math import gcd,lcm,prod,ceil
from fractions import Fraction as F
from functools import lru_cache
from collections import defaultdict
from bisect import bisect_right
import csv,sys,random,subprocess,struct
sys.path.insert(0,str(Path(__file__).resolve().parent))
from wide import cuts,pack,R
from windows import fk,read,total,exact,band

W=39;bound=1<<W
S=1<<64;J=1<<20
names=('Li','Lc','Ui','Uc','Gi','Gc')
root=Path('code/receipts')
def readcost(file):
    out={}
    for row in csv.DictReader(open(file)):
        v={k:int(x) for k,x in row.items()}
        s=v['slice'];assert s not in out
        assert min(v.values())>=0 and v['peak']<=1600000
        assert v['Gi']<=v['Ui'] and v['Gc']<=v['Uc']
        assert v['Li']<=v['Ui'] and v['Lc']<=v['Uc']
        out[s]=v
    return out
def factor(s):return (F(4,3) if s<=1 else F(1))/(S*S*J)
@lru_cache(None)
def inflate(n):return prod((F(4,3) if p<=31 else F(2) for p in fk.factorize(n)),start=F(1))

def cap(d,h,g):
    t=d//max(h,g)
    if d<=300001:return t
    z=d//gcd(h,g)
    if 16*z*z<=d:return 1
    c=round((41**3*z*z/d)**(1/3))
    while d*c**3<41**3*z*z:c+=1
    assert (c-1)**3*d<41**3*z*z<=c**3*d and c>=16
    return min(t,F(c,16))
def ray(x):
    p,q,h,g=x
    d=lcm(h,g);H=max(h,g)
    r=d;z=gcd(h,g)
    while r%q==0:r//=q
    while z%q==0:z//=q
    t=cap(d,h,g)
    lo=inflate(z)*S/H;hi=inflate(r)*S/H;b=inflate(r)*S*t/d
    return ((z,int(lo)),(r,ceil(hi)),(r,ceil(b))),int(t>1)
def tau(n):return prod(a+1 for a in fk.factorize(n).values())
def largest():
    ps=fk.primes_upto(50)[1:]
    lim=(bound//2-1)//5
    assert prod(ps[:10])>lim
    def rec(i,k,n,t):
        b=t
        for a in range(1,k+1):
            n*=ps[i]
            if n>lim:break
            b=max(b,rec(i+1,a,n,t*(a+1)))
        return b
    t=rec(0,40,1,1)
    print('largest tau',t)
    assert t<=2048
def toy():
    rng=random.Random(352019)
    rows={}
    for edge in (10**7,2**31,2**36,2**38,bound-6000):
        for p in range(edge+3,edge+5975,4):
            if fk.is_inert(p):
                h,g=fk.periods(p)
                rows[p]=p,fk.top_prime(p),h,g
    print('real',len(rows))
    def put(q,h,g,c=None):
        d=lcm(h,g)
        if c is None:c=2*rng.randrange(((bound-1)//(2*d)+1)//2)+1
        p=2*c*d+1
        assert p<bound
        if p>10**7 and max(h,g)>500:rows[p]=p,q,h,g
    for q in (3,5,7,11,31,37,97,101,233,389,751,997,3049,104729,65537,262147):
        assert fk.is_prime(q)
        ls=[t for t in (3,5,7,11,13,17,19,23,29,31,37,47,83,179,251,631,6311,65537) if t<q]
        for i in range(60):
            h,g=rng.choice([(q,q),(q,1),(1,q),(q*q,q),(q,q*q)])
            if 2*max(h,g)>=bound:continue
            for _ in range(13):
                if not ls:break
                l=rng.choice(ls)
                a,b=rng.choice([(1,l),(l,1),(l,l)])
                if 2*lcm(h*a,g*b)<bound:h*=a;g*=b
            put(q,h,g)
    for d in (3**23,5*3**22,7*3**19*5,11*5**14,prod(fk.primes_upto(31)[1:])):
        q=max(fk.factorize(d));put(q,d,d,1)
    rr=defaultdict(list);groups=defaultdict(list)
    for x in sorted(rows.values(),key=lambda v:(v[1],v[0])):
        rr[x[0]//R].append(x);groups[x[1]].append(x)
    for i in range(256):pack(i,rr[i],'.work/mix')
    with open('.work/mix.csv','w') as f:
        subprocess.run(['.work/cost8_4_0_4','256','128','0','35','2','18','.work/mix'],
            stdout=f,stderr=subprocess.DEVNULL,check=True)
    prices=readcost('.work/mix.csv')
    assert list(prices)==list(range(35))
    expected=[defaultdict(int) for i in range(35)]
    def fresh(x):return x[0]>bound//2
    def weight(u,v):
        m=gcd(u[0],v[0]);a=J*m/inflate(m)
        assert a.denominator==1
        return int(a)*u[1]*v[1]
    nr=0
    for q,gp in groups.items():
        s=bisect_right(cuts,q)-1
        v=expected[s];v['groups']+=1
        v['peak']=max(v['peak'],len(gp))
        proj={x:ray(x) for x in gp}
        for x in gp:
            v['new' if fresh(x) else 'old']+=1
            if fresh(x):v['special']+=proj[x][1]
            v['visits']+=tau(proj[x][0][1][0])
            for y in gp:
                if not (fresh(x) or fresh(y)):
                    v['G0']+=weight(proj[x][0][2],proj[y][0][2])
                    continue
                nr+=1
                pair=[weight(a,b) for a,b in zip(proj[x][0],proj[y][0])]
                assert pair[0]*factor(s)<=exact(x,y)<=pair[1]*factor(s)
                k=int(not (fresh(x) and fresh(y)))
                v[('inner','cross')[k]]+=1
                for c,w in zip(names[k::2],pair):v[c]+=w
    for i in range(35):
        for k,z in prices[i].items():
            if k in ('slice','unique'):continue
            assert expected[i][k]==z,(i,k,z,expected[i][k])
    print('labels',len(rows),'groups',len(groups),'pairs',nr,'exact comparison PASS')
    return groups

def correction():
    # The P211 prefix puts this prime in bin 8. Move it into bin 11.
    p=8705089891;q=109;s=3
    a=p,q,*fk.periods(p)
    assert fk.top_prime(p)==q
    delta=[0,F(),0,F()];hit=0
    fmt='<'+str(3+2*len(cuts))+'Q'
    for i in range(8):
        with open(f'.work/p{i}.pack','rb') as f:
            v,l,h,*offsets=struct.unpack(fmt,f.read(struct.calcsize(fmt)))
            assert v==2026122601 and h==(i+1)*R
            f.seek(offsets[s])
            g=iter(f.read(offsets[s+1]-offsets[s]))
        def get():
            u=0
            for k in range(0,49,7):
                v=next(g);u+=(v&127)<<k
                if v<128:return u
            raise ValueError
        t=1
        for u in g:
            if u>=128:
                t+=2*get()+2
                if t>q:break
                idx=l//(4*t);u-=128
            idx+=get()
            A=u%11;B=u//11
            if A==10:A+=get()
            if B==10:B+=get()
            if t!=q:continue
            z=(4*idx+2)*t+1;m=z//2
            b=z,t,m//(2*A+1),m//(2*B+1)
            assert l<z<h
            y=exact(a,b)
            if z==p:
                assert a==b
                hit+=1;delta[0]+=1;delta[1]+=y
            elif i>=4:
                delta[0]+=2;delta[1]+=2*y;delta[2]-=2;delta[3]-=2*y
            else:
                delta[2]+=2;delta[3]+=2*y
    assert hit==1
    print('q=109 corrected counts',delta[0],delta[2])
    return delta

def compare(n,edge,stop,j):
    a=readcost(f'.work/cost{n}_{edge}_0_{stop}.csv')
    tab={}
    for path in ['fee128_0_3.csv','fee128_3_4.csv'][:1+(stop==4)]:
        _,_,t,_=read(root/path)
        assert tab.keys().isdisjoint(t)
        tab.update(t)
    assert list(a)==list(range(stop))
    N=0
    delta=correction() if stop==4 else [0]*4
    for s,v in a.items():
        for k,col in enumerate(('inner','cross')):
            m,lo,hi=total(tab,lambda c:c[0]==s and c[2]==j and (c[1]<j)==k)
            if s==3:
                m+=delta[2*k];lo+=delta[2*k+1];hi+=delta[2*k+1]
            assert m==v[col] and factor(s)*v[names[k]]<=hi and lo<=factor(s)*v[names[k+2]]
            N+=m
    print('prefix',n,'edge',edge,'bin',j,'terms',N,'PASS')
def profile(n,folder):
    rows=[{k:int(x) for k,x in z.items()} for z in csv.DictReader(open(folder/f'profile{n}.csv'))]
    assert len(rows)==len(cuts)-1
    for i,v in enumerate(rows):
        assert (v['slice'],v['q_min'],v['q_end'])==(i,cuts[i],cuts[i+1])
    return rows

def gather(n,e,folder=root):
    folder=Path(folder)
    new=profile(n,folder);base=profile(e,folder)
    a={}
    for f in sorted(folder.glob(f'cost{n}_{e}_*_*.csv'),key=lambda p:int(p.stem.split('_')[2])):
        start,end=map(int,f.stem.split('_')[2:])
        u=readcost(f)
        assert start==len(a) and list(u)==list(range(start,end))
        a.update(u)
    assert len(a)==len(new)
    for s,v in a.items():
        x,y=base[s],new[s]
        assert v['old']==x['labels'] and v['new']+v['old']==y['labels']
        assert v['cross']+v['inner']==y['ordered']-x['ordered']
        assert (v['groups'],v['peak'],v['visits'])==(y['groups'],y['peak'],y['divs'])
        assert v['special']<=v['new']
    return a
def charges(a):
    return {s:{k:r[k]*factor(s) for k in names+('G0',)} for s,r in a.items()}

def report(n,e,folder):
    a=gather(n,e,folder)
    z=charges(a)
    print('base',e,'full',n)
    print(' '.join(str(k)+' '+str(sum(v[k] for v in a.values())) for k in
         ('old','new','cross','inner','visits','special')))
    def out(s,v):
        print(s,*[int(10**18*v[k]) if k[0]=='L' else ceil(10**18*v[k]) for k in names+('G0',)])
    print('slice, in 1e-18',*names,'G0')
    for s,v in z.items():out(s,v)
    w={k:sum(v[k] for v in z.values()) for k in names+('G0',)}
    out('total',w)
    print('added Y bounds',int((w['Li']+w['Lc'])*10**18),ceil((w['Ui']+w['Uc'])*10**18))
    print('added G upper',ceil((w['Gi']+w['Gc'])*10**18),
          'all G upper',ceil((w['G0']+w['Gi']+w['Gc'])*10**18))
if __name__=='__main__':
    if sys.argv[1]=='test':largest();toy()
    elif sys.argv[1]=='old':compare(8,4,4,11);compare(128,64,3,15)
    else:report(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
