"""Here after past.sh and pastfixed.sh: python3 -I -B -S code/pastfixed.py 32768
Also: python3 -I -B -S code/pastfixed.py 32768 test
Old-row variant: python3 -I -B -S code/pastfixed.py 32768 test shift
"""
from fractions import Fraction as F
from math import ceil,gcd,lcm,prod,isqrt
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import zip_longest,groupby,product
import sys,csv,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parent))
from past import src,cuts,grouped,V,summary
from selector import params,active,fac,fk,gen,w,line
from combinedparam import sigma
from slopeparam import sigma as eight
root=Path('code/receipts')
unit=2**48
scale=2**64*3**10
def scan(ex):
    file=Path(f'.work/pastfixed_{ex}.csv')
    raw=file.read_bytes()
    print('sha256, bytes',sha256(raw).hexdigest(),len(raw))
    lines=iter(raw.decode().splitlines())
    inp=iter(csv.reader(open('.work/past.csv')))
    next(inp)
    out=[];new=[];improved=[0]*4;hits=0;change=0
    for r,y in zip_longest(inp,src('pastorient')):
        q,n,h,cap,sq=map(int,r)
        a,b,*val=map(int,next(lines).split(','))
        assert y[:3]==(q,n,1) and n*n==h and (q,n)==(a,b) and len(val)==4
        g=y[10]
        old=[min(sq<<88,g,y[i]) for i in (11,12,15,18)]
        fixed=[min(l,ceil(F(V*z,scale))) for l,z in zip(old,val)]
        assert min(fixed)>0
        for i in range(4):improved[i]+=fixed[i]<old[i]
        out.append((q,n,h,cap,sq,*old));new.append((q,n,h,cap,sq,*fixed))
    end=next(lines).split(',')
    assert end[0]=='done' and list(map(int,end[1:4]))==[330252,77638,53016710] and next(lines,None) is None
    for p,q,h,g in src('pastlabels'):
        d=lcm(h,g)
        if d<=ex:hits+=4;change+=4*d
    assert [hits,change]==list(map(int,end[4:]))
    before=[list(map(int,r.split())) for r in (root/'past.txt').read_text().splitlines()[6:23]]
    for t,(l,h) in zip(before,zip(cuts,cuts[1:])):
        rows=[r for r in out if l<r[0]<=h]
        assert all(t[i+1]==sum(row[i] for row in rows) for i in range(5,9))
    print('exact sets, quotient orbits, improved',hits,change,*improved)
    table=grouped(new);summary(table)
    for tag,fn in [('eight',eight),('combined',sigma)]:
        for c in range(4):
            def weighted(rows):return sum(F(row[c+6],V)*fn(row[1]) for row in rows)
            a,b=weighted(before),weighted(table)
            print('sigma old new saving x1e15',tag,c,ceil(a*10**15),ceil(b*10**15),int((a-b)*10**15))
def verify(ex):
    @lru_cache(None)
    def info(p,o):
        _,_,h,g,n,D,m,l,r=params(p)
        a=(p-1)//h;b=(p-1)//g;c=(p-1)//D
        z=F(isqrt(p<<20)+1,1024)
        e=min(h,g,int((p-2+(a+b+c-3)+(a*b-a-b-c+2)*z)/(a*b)))
        if D<=ex:
            # Transpose the short axis in the C++ orbit representatives.
            A=3**(o//2);B=5**(o%2)
            ids=Counter(pow((x+y)%p,n,p) for x in [A*pow(9,i,p) for i in range(h//n)]
                        for y in [B*pow(25,j,p) for j in range(g)])
            assert ids.pop(0,0)==active(p,o)
            top=max(ids.values())
            assert top<=e
            if h*g<=120000:
                literal=Counter((x+y)%p for x in [A*pow(9,i,p) for i in range(h)]
                                 for y in [B*pow(25,j,p) for j in range(g)])
                assert literal.pop(0,0)==n*active(p,o) and max(literal.values())==top
                ctr['literal']+=1
            ctr['orbits']+=D
            e=top
        t=F(unit,D*n);f=int(t*(z-F(1025,1024)))
        x=ceil(F(unit,D))
        return x,ceil(t*e),ceil(t*z),f*h//(p-1),f*g//(p-1),f*n//(p-1),ceil(F(x*x*e,n*n)),x*x*(D//n)
    def both(x,y):
        p,t=x[0],y[0];d=gcd(x[-1],y[-1])
        if p==t:return d
        c=1
        for k,e in fac(d).items():
            z=1
            for u in range(e):
                a,b=gen(p,z*k)
                if pow(9,a*(y[5]//(z*k)),t)!=pow(25,b*(y[5]//(z*k)),t):break
                z*=k
            c*=z
        if d<=27:assert c==len(line(p,d)&line(t,d))
        return c
    def edge(p,t,c,o):
        x,y=params(p),params(t)
        u,v,d=[gcd(i,j) for i,j in zip(x[-3:],y[-3:])]
        def mixed(x,y):
            z,b,r,i,j,k,_,_=info(y[0],o)
            l=w(x,y,d)
            f=(l-1)*r-(gcd(v,x[5]//x[2])-1)*i-(gcd(u,x[5]//x[3])-1)*j-(c-1)*k
            return info(x[0],o)[0]*min(b*l,b+f)
        def moment(p):
            *_,h,k=info(p,o)
            return 1+isqrt(k+h*u*v-1)
        a,b,z,*_=info(p,o);h,k,r,*_=info(t,o)
        db=min(moment(p)*moment(t),b*k+(u*v-1)*z*r,
               ceil(F(b*h*min(y[2]*v,y[3]*u),y[4])),ceil(F(k*a*min(x[2]*v,x[3]*u),x[4])))
        den=3**10*prod(F(4,3) if l<=31 else F(2) for l in set(fac(x[-1]))|set(fac(y[-1])))
        assert int(den)==den
        return [int(den)*ceil(F(z,2**32)) for z in (a*h*c,mixed(x,y),mixed(y,x),db)]
    shifted="shift" in sys.argv
    ctr=Counter();panels=[]
    wanted={37,41,47,53,101,251,401,601,1009,2003,4001,9973,100003,4999523}
    if shifted:
        wanted={q for q in wanted if q<=4999}|{59,71,97,137,151,181,199,223,307,397,499,997,1999,4999}
    for q,gg in groupby(src('pastlabels'),lambda t:t[1]):
        if q not in wanted:continue
        a=list(gg)
        b=a[:5]+a[-5:] if len(a)>10 else a
        assert all(params(z[0])[:4]==z for z in b)
        panels.append(b)
    inp=''.join('%d,%d,%d,%d\n'%r for t in panels for r in t)
    exe=f'.work/pastfixed_{ex}'
    ans=subprocess.check_output([exe,str(ex)],input=inp,text=True,stderr=subprocess.DEVNULL).splitlines()
    assert len(ans)==len(panels)+1
    if shifted:
        checks=subprocess.check_output(['.work/oldshift_4999','4999'],input=inp,text=True,stderr=subprocess.DEVNULL).splitlines()
        assert len(checks)==len(panels)
        results=iter(checks)
    for table,output in zip(panels,ans):
        v=[row[0] for row in table]
        q,n,*vals=map(int,output.split(','))
        assert n==len(v) and q==params(v[0])[1]
        edges={}
        for p in v:
            for t in v:
                if p<t:continue
                c=both(params(p),params(t))
                for o in range(4):
                    f=edge(p,t,c,o)
                    edges[p,t,o]=f
                    edges[t,p,o]=[f[0],f[2],f[1],f[3]]
                    ctr['edges']+=1
        for o in range(4):
            opt={p:([0,1] if active(p,o) else [1]) for p in v}
            def cost(p,t,i,j):return edges[p,t,o][2*i+j]
            def value(k):
                return sum(cost(p,t,i,j) for p,i in zip(v,k) for t,j in zip(v,k))
            ref=[min(opt[p]) for p in v]
            base=value(ref);best=base
            for k in product(*(opt[p] for p in v)):
                best=max(best,value(k));ctr['assign']+=1
            star=sum(max(cost(p,p,i,i)+sum(max(cost(p,t,i,j) for j in opt[t]) for t in v if p!=t)
                     for i in opt[p]) for p in v)
            other=base
            for i,p in enumerate(v):
                a=list(ref);a[i]=1
                z=value(a)-base
                for j,t in enumerate(v):
                    if i==j:continue
                    z+=max(0,cost(p,t,ref[i],ref[j])+cost(p,t,1,1)-cost(p,t,1,ref[j])-cost(p,t,ref[i],1))
                other+=max(0,z)
            assert best<=min(star,other)==vals[o]
            if shifted and o==2:
                q0,n0,f0,off,*st=map(int,next(results).split(','))
                assert (q0,n0,f0)==(q,n,vals[o]) and len(st)==7 and st[0]==star
                def row(p,i):
                    return sorted([cost(p,p,i,i)]+[max(cost(p,t,i,j) for j in opt[t]) for t in v if p!=t])
                for k in range(7):
                    assert st[k]==sum(max(sum(row(p,i)[:max(0,n-k)]) for i in opt[p]) for p in v)
                    ctr['row']+=n
                def diagonal(k):
                    return sum(cost(p,p,i,i) for p,i in zip(v,k))
                offbase=value(ref)-diagonal(ref)
                offstar=sum(max(sum(max(cost(p,t,i,j) for j in opt[t]) for t in v if p!=t)
                            for i in opt[p]) for p in v)
                total=offbase
                def delta(i):
                    r=list(ref);r[i]=1
                    return value(r)-diagonal(r)-offbase
                for i,p in enumerate(v):
                    z=delta(i)
                    for j,t in enumerate(v):
                        if i==j:continue
                        a=list(ref);a[i]=a[j]=1
                        diff=value(a)-diagonal(a)-offbase-delta(i)-delta(j)
                        assert diff%2==0
                        z+=max(0,diff//2)
                    total+=max(0,z)
                assert min(offstar,total)==off
                for k in product(*(opt[p] for p in v)):
                    assert value(k)-diagonal(k)<=off
                    for z in range(7):
                        def selected(p,i):
                            r=sorted(((cost(p,p,i,i) if t==p else max(cost(p,t,i,f) for f in opt[t])),
                                      cost(p,t,i,j)) for t,j in zip(v,k))
                            return sum(b for a,b in r[:max(0,n-z)])
                        keep=sum(selected(p,i) for p,i in zip(v,k))
                        assert keep<=st[z]
                        ctr['kept']+=1
    if shifted:print('shifted row maxima, complete assignments x k',ctr['row'],ctr['kept'])
    print('checked groups labels edges choices literal orbits',len(panels),sum(map(len,panels)),*(ctr[k] for k in ('edges','assign','literal','orbits')))
if __name__=='__main__':
    ex=int(sys.argv[1])
    if 'test' in sys.argv:verify(ex)
    else:scan(ex)
