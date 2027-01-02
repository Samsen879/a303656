"""Here: python3 -I -B -S code/firsteight.py .work/eight_24_1_16_test.txt
Here: python3 -I -B -S code/firsteight.py code/receipts/eight_50_12_48.txt
"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,prod
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from markscheck import Q,S,T,M,fk,rate,ratio,test,root
from moments import divisors
from nonzeroparts import parts,prefix,price
base=(3,5,7,11,13,17,19,23)
Y=2**128
def products(b):
    def rec(n,i,k,cnt):
        if i==len(base):
            yield n,k,cnt
            return
        p=base[i]
        yield from rec(n,i+1,k*(3*p-4),cnt)
        m=n*p;e=1
        while m<=2**b:
            yield from rec(m,i+1,k*4*(p-1),cnt*(e+1))
            e+=1;m*=p
    yield from rec(1,0,1,1)
def replay(tables,bits,beta,c=2,cap=550,couple=False,bare=None,grid=24,gates=None):
    if c==2:assert set(beta)==set(range(128)) and min(beta.values())>=0 and max(beta.values())==cap
    else:assert c in (1,3) and set(beta)==set(range(256)) and min(beta.values())==-1 and max(beta.values())<=cap
    # A direct product of powers for the tiny case. Do not use the CSP traversal.
    sums=unif=actions=used=visits=mass=alln=0
    exps=[]
    for p in base:
        powers=[1]
        while powers[-1]*p<=2**bits:powers.append(powers[-1]*p)
        exps.append(powers)
    for e in product(*exps):
        x=prod(e)
        if x>2**bits:continue
        alln+=1
        pr=prod(F(4*(p-1),3*p*n) if n>1 else 1-F(4,3*p) for p,n in zip(base,e))
        ds=sorted(divisors(x))
        mass+=int(Y*len(ds)*pr)
        if gates is not None:
            fromgate=tuple(min(limit,exps[i].index(e[i])) for i,limit in enumerate((6,3,1)))
            gates[fromgate][0]+=int(Y*len(ds)*pr)
        if c!=2 or not x%3:
            used+=1
            if c==2:
                arr=[(min(grid,(d-1).bit_length()),beta[sum(1<<i for i,p in enumerate(base[1:]) if d%p==0)])
                    for d in ds if d%3==0]
            else:
                arr=[]
                for d in ds:
                    k=sum(1<<i for i,p in enumerate(base) if d%p==0)
                    assert (beta[k]>=0)==(d%5!=0 or c==3 and d%3==0)
                    if beta[k]>=0:arr.append((min(grid,(d-1).bit_length()),beta[k]))
            if couple:
                arr=[(min(grid,(d-1).bit_length()),sum(1<<i for i,p in enumerate(base[1:]) if d%p==0))
                     for d in ds if d%3==0]
            visits+=len(arr)
            n=len(arr)
            m=n.bit_length()-1;lo=max(0,m-3);hi=m+4
            def cell(a,b,s):
                i,u=a;j,v=b
                width=grid+1
                ix=(s*width+i)*width+j;jx=(s*width+j)*width+i
                if couple:
                    h=beta[u&v]
                    u,v=beta[u],beta[v]
                    values=[tables[k][ix] for k in range(4)]
                    return (cap-h)*values[0]+(h-max(u,v))*values[3]+abs(u-v)*tables[1][jx if u>v else ix]+min(u,v)*values[2]
                t=min(u,v)
                return (cap-max(u,v))*tables[0][ix]+(u-t)*tables[1][jx]+(v-t)*tables[1][ix]+t*tables[2][ix]
            costs=[[cell(a,b,s) for s in range(hi+1)] for a,b in zip(arr,reversed(arr))]
            eq=sum((2**(m+1)-n)*c[m]+2*(n-2**m)*c[m+1] for c in costs)
            val=sum(c[hi] for c in costs)
            left=(1<<hi)-n;current=[hi]*n
            while left:
                # Compare all eligible choices each time, without a priority queue.
                best,i=max(((c[t]-c[t-1])*(1<<t),-i)
                    if t>lo else (0,-i) for i,(c,t) in enumerate(zip(costs,current)))
                if best<=0:break
                i=-i
                cost=min(left,1<<(hi-current[i]))
                val-=best*cost//(1<<hi)
                current[i]-=1;left-=cost;actions+=1
            unit=Y*pr/(n*cap*S)
            sums+=ceil(min(eq,val*n)*unit);unif+=ceil(eq*unit)
            if gates is not None:gates[fromgate][1]+=ceil(min(eq,val*n)*unit)
            if bare is not None and x%3:
                bare[0]+=ceil(min(eq,val*n)*unit)
    print('eight tiny cases, retained, visits, allocations',alln,used,visits,actions)
    return sums,unif,actions,used,visits,mass
def check(path,gates=None):
    t=path.read_text().splitlines()
    j,u,b,tiny,m,s,z,n=map(int,t[0].split()[1:])
    clone=int(t[0].split()[0][5:]) if t[0].startswith('clone') else 0
    rect=t[0].startswith('rect')
    if rect:clone=int(t[0].split()[0][4:])
    selected=0
    subset=None
    old=t[0].startswith('combined_old ')
    shift=old or t[0].startswith('combined_shift ')
    grid=j*u+1-(101**u).bit_length() if shift else j*u
    combined=t[0].startswith('combined ') or clone>0 or shift
    bonus=t[0].startswith('bonus ') or combined
    many=t[0].startswith(('many ','manyline '))
    tangent=int(t[0].split()[0][7:]) if t[0].startswith('tangent') else None
    couple=t[0].startswith('couple ') or combined
    if t[0].startswith('manyline '):tangent=-1
    if couple:tangent=0
    steep=t[0].startswith('steep ') or bonus or many or tangent is not None
    if many:
        from multibeta import cap
        multi={1:{},3:{}}
    if bonus:
        import restcurve as rc
        from bisect import bisect_right
        ratebonus=rc.parse(root/'bonus.txt')
        edges=[];last=0
        for q,y in ratebonus.items():
            if y!=last:edges.append(q)
            last=y
    assert (steep or t[0].startswith('eight ')) and (m,s,z)==(M,S,T) and t[1]=='gain 766374'
    if steep:
        if combined:import combinedparam as slope
        elif couple:import jointparam as slope
        else:import slopeparam as slope
        fr=slope.rate
        fx,beta=slope.schedule(many)
        if shift:
            import offset
            prices,co=offset.parse(root/'offset.txt')
            beta=dict(enumerate(co))
            from bisect import bisect_right
            lookup=list(prices)
            def fx(st,p,t):
                if p<101:return F(0)
                return F(prices[lookup[bisect_right(lookup,p)-1]][1],1000)
    else:
        fr,fx=rate,ratio
        beta=dict(tuple(map(int,l.split())) for l in (root/'eightbeta.txt').read_text().splitlines())
    assert 14<=b<=52
    if shift:assert 24<=j<=60 and 0<u<=20 and j*u<=820 and 0<grid<=700
    else:assert 24<=j<=120 and 0<u<=16 and j*u<=600
    groups=[];steps={};boundary={}
    for row in t[2:]:
        tag,*vals=row.split();r=tuple(map(int,vals))
        if tag=='group':groups.append(r)
        elif tag in ('step','root'):
            d=steps if tag=='step' else boundary
            assert r[:-1] not in d
            d[r[:-1]]=r[-1]
        elif tag=='selected':
            selected,=r
            assert 1<=clone<=24 and selected>0
        elif tag=='subset':
            assert many and subset is None and len(r)==3
            subset=r
        elif tag=='initial':init=r
        elif many and tag in ('use','upper','fixed'):
            assert tag not in multi[r[0]]
            multi[r[0]][tag]=r[1:]
        elif tag=='use':used,visits,changes,actions=r
        elif tag=='upper':assert r[0]==2;value=r[1:]
        elif tag=='fixed':assert r[0]==2;eq=r[1]
        else:raise ValueError(tag)
    assert n==len(groups)
    ps=[p for p in fk.primes_upto(521 if tiny else Q) if p>23]
    at=0
    prev=F(0)
    for l,h,k,num,den in groups:
        block=ps[at:at+num]
        assert (l,h)==(block[0],block[-1])
        assert (l**u).bit_length()==k==(h**u).bit_length()
        assert fr(l)==fr(h) and (l>31)==(h>31) and (l>97)==(h>97)
        assert all(fx(101,p,7)==fx(101,l,7) for p in block if p<=100003)
        assert fx(101,l,7)==fx(101,h,7)
        if shift:
            assert k<=grid and (h<101 or all(prices[e]==offset.val(prices,l) for e in lookup if l<e<=h))
        if bonus and not tiny:assert bisect_right(edges,l)==bisect_right(edges,h)
        if tangent is not None and l>97:
            from markscheck import tangent_slope
            fn=slope.slope if couple else (lambda p:tangent_slope(tangent,p))
            v0=fn(l)
            assert 1<v0==fn(h)<=2
            w=fr(l)[0]
            div=slope.wt(l) if couple else w
            assert v0*l/div>=prev
            prev=v0*h/div
            topcap=855 if many else 550+(ratebonus[max(p for p in ratebonus if p<=l)] if combined and l>=10007 else 100 if combined and tiny else 0)
            if shift:
                o,z=offset.val(prices,l)
                topcap=F(o+550*z,1000)+topcap-550
            assert (v0*v0-w*(2-v0)**2)*1000>=topcap*v0*v0
        assert den==sum(-(-T//p) for p in block) and (num==1 or 128*den<=T)
        at+=num
    assert at==len(ps)
    if couple:slope.conditions()
    assert len(boundary)==(96 if couple else 72) and init[5]==boundary[0,M,grid,grid]
    rows=n+(sum(l>97 for l,*_ in groups) if clone else 0)
    assert len(steps)==((192 if combined else 144 if bonus else 96 if couple else 72)*rows if tiny else 0)
    nprod=allvis=peak=cov=enabled=retained=0
    n1=n3=cnt0=mass0=0
    den=prod(3*p for p in base)
    for d,k,w in products(b):
        nprod+=1;allvis+=w;peak=max(peak,w);cov+=Y*w*k//(den*d)
        if many:
            if d%3:
                cnt0+=1;mass0+=Y*w*k//(den*d)
            x=d;t0=t1=1
            while x%3==0:t0+=1;x//=3
            while x%5==0:t1+=1;x//=5
            assert w%(t0*t1)==0
            n1+=w//t1;n3+=w-(t1-1)*(w//(t0*t1))
        elif d%3==0:
            x=d;t0=1
            while x%3==0:t0+=1;x//=3
            assert w%t0==0
            enabled+=1;retained+=w-w//t0
    assert (nprod,allvis,peak,cov)==init[:4]
    if many:
        assert peak<=8192 and init[3]+init[4]==ceil(Y*prod(1+F(4,3*(p-1)) for p in base))
        info=((j,u,101,tiny),groups,steps,init,{c:t['upper'] for c,t in multi.items()})
        if tiny:
            assert (j,u,b)==(24,1,16)
            for (h,m,i,z),v in boundary.items():assert steps[h,29,29,m,i,z]==v
            tables,nact=test(path,info,fr,fx,newcap=cap,tangent=tangent)
        else:
            from intersections import price as capprice,common
            inp=common()
        if subset is not None:
            ct,ms,ap=subset
            assert (ct,ms)==(cnt0,mass0)
            dif=ceil(Y*F(5,9)*prod(1+F(4,3*(p-1)) for p in base[1:]))-ms
            assert 0<dif<=init[4] and 0<ap<=min(t['upper'][0] for t in multi.values())
            val0=F(9,5)*(ap+ceil(F(dif*init[5],S)))/Y
            print('no3 terms, mass gap, price up x1e15',ct,ceil(F(dif*10**15,Y)),ceil(val0*10**15))
        for c,t in multi.items():
            value=t['upper'];eq,=t['fixed']
            used,visits,changes,actions=t['use']
            assert used==nprod and visits==(n1 if c==1 else n3) and changes>0 and actions>0
            assert 0<value[0]<=eq and value[1]==value[0]+ceil(F(init[4]*init[5],S))
            print('parity groups primes products visits retained peak',c,len(groups),at,nprod,allvis,visits,peak)
            print('mass gap, gap times max, W up x1e15',ceil(F(init[4]*10**15,Y)),ceil(F(init[4]*init[5]*10**15,S*Y)),ceil(F(value[1]*10**15,Y)))
            if tiny:
                assert nact==changes
                coeff={i:v[c//2] for i,v in beta.items()}
                sub=[0]
                assert replay(tables,b,coeff,c,cap,bare=sub)==(value[0],eq,actions,used,visits,cov)
                if subset is not None:assert sub[0]==ap
                print('many direct PASS')
            else:capprice(inp,j,c,F(value[1],Y),slope.weight,slope.sigma)
        return
    assert (used,visits)==(enabled,retained)
    assert 0<visits<=allvis and peak<=8192 and changes>0 and actions>0
    assert init[3]+init[4]==ceil(Y*prod(1+F(4,3*(p-1)) for p in base))
    assert 0<value[0]<=eq and value[1]==value[0]+ceil(F(init[4]*init[5],S))
    info=((j,u,101,tiny),groups,steps,init,{2:value})
    print('eight origin, groups, primes, products, visits, active, retained, peak',j,u,b,len(groups),at,nprod,allvis,used,visits,peak)
    print('mass gap, gap times max, W up x1e15',ceil(F(init[4]*10**15,Y)),ceil(F(init[4]*init[5]*10**15,S*Y)),ceil(F(value[1]*10**15,Y)))
    if tiny:
        assert (j,u,b)==(24,1,16)
        for (h,m,i,z),v in boundary.items():assert steps[h,29,29,m,i,z]==v
        tables,nact=test(path,info,fr,fx,bonus=bonus,tangent=tangent,couple=couple,cloned=clone,selected=selected,rect=rect,shift=shift,old=old)
        assert nact==changes
        assert replay(tables,b,beta,couple=couple,grid=grid,gates=gates)==(value[0],eq,actions,used,visits,cov)
        print('eight direct PASS')
    else:
        from intersections import price as capprice,common
        if steep:
            capprice(common(),j,2,F(value[1],Y),slope.weight,slope.sigma)
        else:
            price(path,parts(),*prefix(),expanded=info)
            capprice(common(),j,2,F(value[1],Y))
if __name__=='__main__':
    check(Path(sys.argv[1]))
