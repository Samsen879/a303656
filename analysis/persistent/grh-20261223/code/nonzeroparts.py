"""Here: python3 -I -B -S code/nonzeroparts.py code/receipts/marks_54_10_401.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from bisect import bisect_right
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from marksum import a,b,groupfee,root,sq,up,read,cuts,native,prefix,parse,rate
from firstmean import A,tail,rows,fk
from nonzerovar import S,A as B
def parts():
    m=list(rows(root/'nonzeroparts_mean.csv'))
    assert m[:10]==list(rows(root/'firstmean_255255_12_30000000_16.csv'))
    tag,n,total,mx=m[9]
    assert tag=='total' and n==1857858 and len(m)==41
    M=[]
    for i,(tag,j,p,w) in enumerate(m[10:]):
        assert tag=='slice' and j==i and p==cuts[i] and w>=0
        M.append(F(w,A**2))
    assert sum(M)==F(total,A**2)
    M[-1]+=tail(F(mx,A)**2,30000000,4,F(2),0)
    small,x=list(rows(root/'nonzeroparts_var.csv'))
    assert small[:7]==['small',38,15015,251,12,B,S] and len(small)==38
    assert x[0]=='total' and len(x)==33 and x[-1]==sum(x[1:-1])
    assert all(0<=v<=w for v,w in zip(small[7:],x[1:]))
    o,t=list(rows(root/'nonzerovar_15015_251_12.csv'))
    assert sum(small[7:])==sum(o[7:])
    V=[F(y,S) for y in x[1:-1]]
    V[-1]+=F(3610,10**12)
    assert sum(M[:3])+sum(V[:3])==0
    print('first last-inclusive M B norm x1e18')
    for i in range(3,31):
        print(cuts[i],cuts[i+1]-1 if i<30 else 'inf',up(M[i]),up(V[i]),up(sq(M[i]+V[i])))
    print('squared mean variance and norm x1e18',up(sum(M)),up(sum(V)),up(sq(sum(M)+sum(V))))
    return [sq(x+y) for x,y in zip(M,V)]
def price(path,U,sm,span,expanded=None):
    (j,u,start,test),groups,_,_,cents=parse(path) if expanded is None else expanded
    assert 38<=j<=120 and not test
    x=read()
    row=max(h for h in x[2] if h<=j)
    p0,p1=native()
    past=[list(map(int,line.split())) for line in (root/'past.txt').read_text().splitlines()[6:23]]
    def sigma(q):
        w,r=rate(q)
        return r/(1-w*r)
    assert len(past)==17 and all(sigma(r[0]+1)==sigma(r[1]) for r in past)
    small,large=F(11,10),F(5)
    print('J u start secondary J',j,u,start,row)
    print('x1e15 c W base groups high old paid total_with_outer allowance_x1e4')
    for c in (range(4) if expanded is None else (2,)):
        W=F(cents[c][1],2**128) if c else F(0)
        def z(i=6):return sq(sum(x[c][row][i:]))
        def L(i,k=35):return span(c,i,k)
        H=L(30)+z()+U[30]
        base=[sq(sm[c])+p0,L(2,3)+p1]+[L(s,s+1)+U[s] for s in range(3,30)]+[H]
        weights=[small,small,2,2]+[large]*25+[small]
        assert len(base)==len(weights)==30
        main=sum(m*t*t for m,t in zip(weights,base))
        def end(s):return sq(sum(t*t for t in base[s-1:]))
        pc=[end(1),end(22),end(26),H,L(31)+z(7)+U[30],L(32)+z(8)+U[30]]
        assert pc[3]==end(30)
        mm=[large]*3+[small]*3
        extra=sum(m*h*(h+2*k) for m,h,k in zip(mm,groupfee,pc))
        high=large*b*b+2*b*sq(sum((m*(h+k))**2 for m,h,k in zip(mm[2:],groupfee[2:],pc[2:])))
        old=sum(F(r[6+c],2**148)*sigma(r[1]) for r in past)
        net=W+main+extra+high+old
        total=F(2,5)*a+net
        N=(F(1,25)-total)*25000
        limit=(N.numerator-1)//N.denominator
        assert total+F(limit,25000)<F(1,25) and a+F(limit,10**4)<F(1,5)
        print(c,*(up(t,15) for t in (W,main,extra,high,old,net,total)),limit)
def regroup(path):
    # Independently regroup all primes below 2^24 by width and the fixed cut list.
    from siftranges import quarter
    lines=Path(path).read_text().splitlines()
    lim,u,count,s=map(int,lines[0].split())
    assert (lim,u,s)==(251,12,S)
    rows0={}
    for p in fk.primes_upto(2**24):
        if p<=lim:continue
        b=(p**u).bit_length()
        j=bisect_right(cuts,p)-1
        t=rows0.setdefault((j,b),[0,0,0])
        t[0]-=(-2*S)//p;t[1]=max(t[1],-(-S//p));t[2]-=(-S)//(p*p)
    for k in range(24,64):
        for h in range(4):
            idx=(30,u*k+u*(h+1)//4)
            assert idx not in rows0
            rows0[idx]=[ceil(S*x) for x in quarter(k,h)]
    assert count==len(rows0)==len(lines)-1
    for line,(key,amount) in zip(lines[1:],rows0.items()):
        assert list(map(int,line.split()))==list(key)+amount
    print('regrouped below 2^24, above 2^24, total',len(rows0)-160,160,len(rows0),'PASS')
if __name__=='__main__':
    if sys.argv[1]=='regroup':regroup(sys.argv[2])
    else:
        U=parts()
        sm,span=prefix()
        for name in sys.argv[1:]:price(name,U,sm,span)
