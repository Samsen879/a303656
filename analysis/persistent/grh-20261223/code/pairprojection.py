"""From here: python3 -I -B -S code/pairprojection.py | cmp - code/receipts/pairprojection.txt"""
import csv,sys
from math import prod,gcd
from pathlib import Path
from itertools import product, combinations
from fractions import Fraction as F
from collections import Counter,defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nearhalf import prime_check,fk,unite

def scales():
    a=1<<20
    s=1<<a
    for j,f in ((8*s,10000*a),(8*s**9,100*s**5)):
        # f=log_2 F. No construction of X.
        assert j<s**10 and 10**8*a*f<j and j//8>10**7*f
        assert 200*(j//8-10000*f)>24*j
        assert (1<<2000)*(10*a+1)*2000<j
        assert 20000*f+400000*a<j
        assert 1000+2*(10*a)+3*f<10996*f
        assert 2*10000*j**4 < 1<<(100*a)
        # (1511),(1512), and both one-factor estimates, in log_F.
        # Multiply all log_F inequalities by 8*f before evaluating.
        H=8*f;Q=j
        R,S=Q-1000*H,Q-10000*H
        assert 218*H+2*S<Q+R and 218*H+2*S<R+S
        assert 210*H+2*R<2*S+Q and 208*H+2*R<3*S
        assert 2*(Q+H)+2*(R+H)<=4*j
    assert 400*a+s**4*(s+1)<3*s**5
    assert 400*a+s**4<100*s**5
    assert s>38400 and 100*a<s
    assert 8**3*7*10**5<2**35 and 15**10>2**39
    assert F(9,10*16*4)>F(1,80)
    print('scale checks at a=2^20 PASS')

pairs={0:((11,13),(5,7)),1:((31,37),(23,29))}
qs=(17,19,41)
def sample():
    used=set();ps=set();rows={};cnt=Counter()
    with (Path(__file__).parent/'receipts'/'pairprojection.csv').open() as stream:
        table=csv.reader(stream)
        assert next(table)==list('jpDCqrlikubc')
        for values in table:
            j,p,D,C,q,r,l,i,k,u,b,c=map(int,values)
            v=int(q==41)
            assert q in qs and j==(34,52)[v] and 1<<j<p<2<<j
            assert r in pairs[v][0] and l in pairs[v][1]
            assert p not in ps and C not in used and gcd(C,D)==1
            ps.add(p);used.add(C)
            assert fk.is_inert(p) and p==2*D*C+1
            prime_check(p)
            mods=[3,q,r,l];ts=[2,u,b,c]
            if v:
                mods.extend([17,19]);ts.extend([i,k])
                assert 9<=i<17 and 10<=k<19
            else:
                assert not i and not k and 2*u<q
            assert D==prod(mods) and all(0<t<z for z,t in zip(mods,ts))
            h,g=fk.periods(p)
            assert min(h,g)>D and h%D==g%D==0
            t=unite(mods,ts)
            assert gcd(t,D)==1 and all(t%z==w for z,w in zip(mods,ts))
            assert pow(9,t*C,p)==pow(25,C,p)
            d=C*pow(C,-1,2*D)
            a0=pow(3,d,p);b0=pow(5,d,p)
            assert pow(3,C,p)==pow(a0,C,p) and pow(5,C,p)==pow(b0,C,p)
            assert fk.order(a0*a0%p,p)==fk.order(b0*b0%p,p)==D
            assert pow(a0,2*t,p)==b0*b0%p
            for y in (0,1,D-1):
                x=(2*t*y-1)*pow(2,-1,D)%D
                assert (pow(a0,2*x+1,p)+pow(b0,2*y,p))%p==0
                assert (pow(a0,2*x+3,p)+pow(b0,2*y,p))%p
            key=(q,r,l,i,k,u)
            assert key not in rows
            rows[key]=(b,c)
            cnt[q]+=1
    assert len(ps)==len(rows)==11588 and cnt=={17:32,19:36,41:11520}
    print('checked p,C,D,CRT and six zero tests per label',len(rows))
    # Remove one row in thirteen in a fixed order separately for each top.
    kept=defaultdict(dict)
    for q in qs:
        full=sorted(row for row in rows if row[0]==q)
        for d,row in enumerate(full,1):
            if d%13==0:continue
            _,r,l,i,k,u=row
            kept[q,i,k,u][r,l]=rows[row]
        assert len(full)//13<=len(full)//10
        print(q,'full and retained',len(full),len(full)-len(full)//13)
    return kept

def moments(tab):
    # All intersection probabilities on a bipartite subgraph of K_{2,2}.
    def term(group):
        used={}
        for r,l in group:
            for key,slope in zip((r,l),tab[r,l]):
                used.setdefault(key,set()).add(slope)
        return F(1,prod(r**min(2,len(T)) for r,T in used.items()))
    mu=sum((term([x]) for x in tab),F(0))
    sec=sum((term(y) for y in product(tab,repeat=2)),F(0))
    hit=sum(((-1)**(t+1)*term(z) for t in range(1,len(tab)+1)
             for z in combinations(tab,t)),F(0))
    assert sec<=4*mu and hit*sec>=mu**2 and hit>=mu/4
    return mu,sec,hit

def masks(n,tag):
    # All Haar states in a block, aggregated only by their exact row sets.
    width=len(tag)
    by=[sum(1<<i for i,z in enumerate(tag) if z==t) for t in range(n)]
    state=Counter()
    for x,y in product(range(n),repeat=2):
        key=by[x*pow(y,-1,n)%n] if y else ((1<<width)-1 if not x else 0)
        state[key]+=1
    return state

def united(tags,v):
    # tags[h] is the list of retained (r,l) and slopes for one top line.
    a,b=pairs[v]
    flat=[(h,r,l,u,w) for h,d in enumerate(tags) for (r,l),(u,w) in d.items()]
    choices=[]
    for n in a+b:
        # Row not using this block imposes no condition.
        z=[];extra=0
        for i,(_,r,l,u,w) in enumerate(flat):
            if n not in (r,l):extra|=1<<i
            z.append(u if n==r else w if n==l else -1)
        opts=Counter()
        for mask,num in masks(n,z).items():opts[mask|extra]+=num
        choices.append(opts)
    vals=Counter({(1<<len(flat))-1:1})
    for choices1 in choices:
        z=Counter()
        for mask,num in vals.items():
            for m,n in choices1.items():z[m&mask]+=num*n
        vals=z
    total=prod(a+b)**2
    assert sum(vals.values())==total
    events=Counter()
    for mask,num in vals.items():
        h0=0
        while mask:
            at=mask&-mask;mask^=at
            h0|=1<<flat[at.bit_length()-1][0]
        events[h0]+=num
    for i,tab in enumerate(tags):
        mu,sec,p=moments(tab)
        assert total*p==sum(num for mask,num in events.items() if (mask>>i)&1)
    return {mask:F(num,total) for mask,num in events.items()}

def rate(q,count):
    return F(1+count*(q-1),q*q) if count else F(0)
def check_history(data):
    first=[data[q,0,0,u] for q in qs[:2] for u in range(1,(q+1)//2)]
    d=united(first,0)
    g=m1=m2=F(0); changed=F(0)
    combs=Counter()
    for mask,prob in d.items():
        a=rate(17,(mask&255).bit_count());b=rate(19,(mask>>8).bit_count())
        # In the small panel both first tops have delta=1/4.
        t=min(a,F(1,4));v=min(b,F(1,4))
        m1+=prob*t;m2+=prob*v
        gain=prob/(1-t)/(1-v)/3
        for i,k in product(range(9,17),range(10,19)):
            combs[i,k]+=gain*F(16*18,17**2*19**2)
        changed+=F(4,9)*prob*(a*a+b*b)
    assert len(set(combs.values()))==1
    g=sum(combs.values())
    base=F(8*16*9*18,3*17**2*19**2)
    assert g>=base/(1-m1)/(1-m2)>base
    print('early joint masks',len(d),'G, Haar G, lower',g,base,base/(1-m1)/(1-m2))
    print('early cost and scaled gain',changed,g*10**9//base)
    y=z=L=F(0);patterns=0;groups=0
    for (i,k),mass in combs.items():
        tags=[data[41,i,k,u] for u in range(1,41)]
        d=united(tags,1)
        patterns+=len(d)
        groups+=len(tags)
        for mask,p in d.items():
            a=rate(41,mask.bit_count())
            y+=mass*a*p;z+=mass*a*a*p
        L+=mass*F(40,41**2)*sum(moments(t)[0] for t in tags)/4
    assert z>=y*y/g>=L*L/g>0
    print('all grouped lines',groups+len(first),'late masks',patterns)
    print('late first, square within G, Jensen, moment bound',y,z,y*y/g,L*L/g)
    print('verified lower for changed cost scaled x1e15',(z+changed)*10**15//1,'PASS')
if __name__=='__main__':
    scales()
    check_history(sample())
