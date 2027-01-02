"""Here: python3 -I -B -S code/q31plus.py toy .work/q31plus.toy .work/q31toy.txt"""
import sys
from pathlib import Path
from math import ceil
from fractions import Fraction as F
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from q31range import P,S,read,fk
from q31quota import root


def parse(path):
    head,*rest=Path(path).read_text().splitlines()
    plus,*bounds=head.split()
    lo,hi,i,j,m,n,s=map(int,bounds)
    assert plus=='plus' and s==76
    hits={}
    rows={}
    for r in rest:
        tag,*v=r.split()
        a=tuple(map(int,v))
        if tag=='hit':
            p,d,c,h,g,w=a
            assert c**3<=d and d*c==p//2 and p not in hits
            hits[p]=a[1:]
            continue
        assert tag=='row' and len(a)==15 and min(a)>=0
        assert a[:2] not in rows
        rows[a[:2]]=a[2:]
    assert set(rows)=={(t,q) for t in range(i,j) for q in P if m<=q<=n}
    for (t,q),row in rows.items():
        orders,raw,tested,n3,n5,used,count,big,cap,top,cost,plain,psum=row
        assert raw>=tested>=n3>=n5>=count>=used and raw>=orders>=used
        assert count>=big and cap**3<2**(t+1) and cap**4<1<<hi and top<=1<<27
        assert (not count and not (cap or top)) or (count and cap%2 and top>=16)
        assert (big>0)==(top>16)==(cost>plain) and cost>=plain
        assert count*(1<<(lo+1))<=psum<count*(1<<(hi+1))+1
        a=F(5*S*4,3*(1<<(t+1)))
        b=F(5*S,1<<t)*F(4,3)**(1+P.index(q))
        assert a*count<=plain<=ceil(b)*count
        assert cost<=ceil(b*top/16)*count
    return (lo,hi,i,j,m,n),rows,hits


def groups(lo,hi):
    L,T=1<<lo,1<<hi
    for qid,p in enumerate(P):
        st=[(p,qid)]
        out=[[0,0] for _ in range(hi)]
        while st:
            d,last=st.pop()
            t=d.bit_length()-1
            if t>=3*lo//4:
                a=((L+d-1)//d)|1
                b=(T-1)//d
                if b**3>d:
                    b=root(d,3)
                if a<=b:
                    out[t][0]+=1
                    out[t][1]+=(b-a)//2+1
            for x in range(last+1):
                v=d*P[x]
                if v>=T:
                    break
                st.append((v,x))
        for t in range(3*lo//4,hi):
            yield t,p,*out[t]


def toy(path,earlier):
    lim,rows,hits=parse(path)
    assert lim==(18,24,13,24,3,31)
    _,_,allhits=read(earlier)
    assert {p:v for p,v in allhits.items() if v[1]**3<=v[0]}==hits
    assert {k:z[:2] for k,z in rows.items()}=={(t,q):(u,v) for t,q,u,v in groups(18,24)}
    data=defaultdict(list)
    for p,(d,c,h,g,w) in hits.items():
        assert fk.periods(p)==(h,g)
        q=fk.top_prime(p)
        x=F(5*S,d)*F(4,3)**len(fk.factorize(d))
        data[d.bit_length()-1,q].append((d,c,w,p,ceil(x*w/16),ceil(x)))
    for k,z in rows.items():
        a=data[k]
        cmp=(len(set(v[0] for v in a)),len(a),sum(v[2]>16 for v in a),
             max((v[1] for v in a),default=0),max((v[2] for v in a),default=0),
             sum(v[4] for v in a),sum(v[5] for v in a),sum(v[3] for v in a))
        assert z[5:]==cmp
    print("small",len(rows),len(hits),sum(z[7] for z in rows.values()))
    print("PASS")


def universe():
    e=r=0
    for t,q,a,b in groups(60,63):
        print("u",t,q,a,b)
        e+=a
        r+=b
    assert e<=r<1<<42
    print('total',e,r)


def audit(args):
    table={}
    for line in Path(args[0]).read_text().splitlines():
        tag,*v=line.split()
        if tag=='total':
            assert tuple(map(int,v))==tuple(map(sum,zip(*table.values())))
        else:
            t,q,n,m=map(int,v)
            assert tag=='u' and (t,q) not in table
            table[t,q]=(n,m)
    final={}
    assert set(table)=={(t,q) for t in range(45,63) for q in P}
    for a in args[1:]:
        lim,rows,hits=parse(a)
        assert not hits and lim[:2]==(60,63) and not final.keys()&rows.keys()
        final.update(rows)
    assert table=={k:z[:2] for k,z in final.items()}
    def combine(keys):
        tot=[sum(xs) if i not in (8,9) else max(xs) for i,xs in enumerate(zip(*(final[k] for k in keys)))]
        print(*tot,ceil(F(tot[10]*10**18,S)),ceil(F(tot[11]*10**18,S)))
    print("group d raw tested pass3 pass5 distinct hits heavy cap top cost plain psum charge18 simple18")
    for q in P:
        print("q",q,end=" ")
        combine(k for k in final if k[1]==q)
    for i in range(45,63,3):
        print("t",i,end=" ")
        combine(k for k in final if i<=k[0]<i+3)
    print("all",len(final),end=" ")
    combine(final)
    print("PASS")


if __name__=='__main__':
    command=sys.argv[1]
    if command=='toy':
        toy(*sys.argv[2:])
    elif command=='universe':
        universe()
    else:
        assert command=='audit'
        audit(sys.argv[2:])
