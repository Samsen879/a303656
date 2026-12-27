"""From here: python3 -I -B -S code/nonzerovar.py test .work/nonzerovar_105_113_4_test
From here: python3 -I -B -S code/nonzerovar.py report code/receipts/nonzerovar_15015_251_12.csv
"""
from math import gcd,prod,isqrt,ceil
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from itertools import islice
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from spread import fk
from blend import up as out,sq
from siftranges import S
K=31
A=2**44
def div(a,b):return -(-a//b)
def rt(a,n=2):
    if n==2:return isqrt(a)+int(isqrt(a)**2<a)
    if n==4:return rt(rt(a))
    assert n==5 and a>0
    l=0;h=1<<div(a.bit_length(),5)
    while h>l+1:
        m=(l+h)//2
        if m**n<a:l=m
        else:h=m
    return h
def coeff(a,b,n,T):
    y=rt(div(a*T**n,b),n)
    assert (y-1)**n*b<a*T**n<=y**n*b
    return y
def dpl(i):return coeff(1,2**i,5,S)
def price(i,r,T):
    h=dpl(i)
    s=coeff(5001*r,10000*S,2,T)
    p=coeff(2001*K*r,1000*S,2,T)
    w=coeff(K*h,S,2,T)
    b=coeff(2001*K**3*r*h,1000*S*S,4,T)
    c=coeff(K,1,2,T)
    def pay(v):
        m=min(v[1],div(c*v[2],T))
        return div(s*m,T)+div(min(w*v[0],p*m,b*v[3]),T)
    return pay
def exactcheck(rows,correction=None,price=price,stop=31):
    R=105;N=40;W=R*(N+1)
    before=[[0]*W]+[[A if gcd(2*a+1,R)==1 and i==0 else 0 for i in range(N+1) for a in range(R)] for _ in range(4)]
    before[0][1]=A
    primes=fk.primes_upto(113)[1:]
    costs=0;checked=0;slack=0
    for l in primes:
        kind,p,b,*rate=next(rows)
        assert kind=='rates' and p==l and b==(l**4).bit_length()
        t=div(A,l);r=coeff(1,l**3,2,A)
        assert rate==[t,t if l<=stop else r,r,coeff(1,l**5,4,A)]
        after=[[0]*W for _ in range(5)]
        for j in range(W):
            kind,lp,i,a,*v=next(rows)
            assert kind=='step' and lp==l and j==R*i+a and len(v)==5
            for k in range(5):after[k][j]=v[k]
        length=1
        while pow(l,length+1,R)!=l%R:length+=1
        assert length<=R
        L=div(N,b)
        # Fold all powers with exponent >=L: the threshold has saturated
        # and the residue update repeats with this exact period.
        for k in range(5):
            num,den=(1,l) if k==0 else (rate[k-1],A)
            span=L+length-1
            D=den**(L-1)*(den**length-num**length)
            direct=[0]*W
            for e in range(1,span+1):
                c=num**e*den**(span-e)
                if e<L:c-=num**(e+length)*den**(L-1-e)
                h=pow(l,e,R)
                move=[a*h%R for a in range(R)]
                prior=before[k]
                if k==0:
                    for j,z in enumerate(prior):
                        if z:direct[min(N,j//R+b*e)*R+move[j%R]]+=z*c
                else:
                    for i in range(N+1):
                        a=R*max(0,i-b*e)
                        for j,t in enumerate(move):
                            direct[R*i+j]+=prior[a+t]*c
            for j,z in enumerate(direct):
                m,w=(4,3) if l<=31 else (2,1)
                if k and not gcd(l,R)==1 and (j%R)%l==0:m=w=1
                res=(after[k][j]-before[k][j])*w*D-z*m
                assert 0<=res<=1000000*w*D,(l,k,j,res)
                checked+=1;slack=max(slack,div(res,w*D))
        if correction is not None and l==stop:correction(rows,after)
        before=after
        if l<=97:continue
        v=0
        for i in range(N+1):
            cost=price(i,div(S,l),A)
            for a in range(R):
                j=max(0,N-b-i)*R+(a*l%R)
                y=cost([col[j] for col in after[1:]])
                v+=after[0][i*R+a]*div(y*y,A)
        f=div(S*v,l*l*A*A)
        assert next(rows)==['cost',l,f]
        costs+=f
    assert next(rows)==['small',10,R,113,4,A,S,0,costs]+[0]*9
    print('columns checked with geometric cycles, max integer slack, fee',checked,slack,costs,'PASS')
    return before,costs
def upper_groups(columns,initial,groups,price=price):
    R,N=105,40
    grand=[0,initial]+[0]*9
    ix=defaultdict(list)
    for a in range(R):ix[gcd(a,R)].append(a)
    def roll(g,x,b,s,y,mass):
        d=[0]*(N+1)
        if mass:
            for i in range(b,N):d[i]=div(s*x[i-b]+y*d[i-b],S)
            head=max(0,N-b)
            d[N]=div(s*sum(x[head:])+y*sum(d[head:N]),S-y)
        else:
            d[0]=div(s*x[0],S-y)
            for i in range(1,N+1):
                j=max(0,i-b)
                d[i]=div(s*x[j]+y*d[j],S)
        for i in range(N+1):x[i]+=d[i]
    cache=[(tag,b,s,r,w,[price(i,r,S) for i in range(N+1)]) for tag,b,s,r,w in groups]
    for g,cells in ix.items():
        def norm(k,n,t):
            a=[columns[k][R*n+x]*(S//A) for x in cells]
            t=((1,2,0) if k==0 else (0,4,2))[t]
            if t==0:return max(a)
            if t==1:return sum(a)
            return rt(sum(x**t for x in a),t)
        nrm=[[[norm(k,i,j) for i in range(N+1)] for k in range(5)] for j in range(3)]
        for tag,b,s,r,w,fees in cache:
            y=div(s+r,2)
            for k,m in enumerate((S,S,rt(r*S),rt(r*S),rt(r*S**3,4))):
                for a in nrm:roll(g,a[k],b,div(m*s,S),div(m*y,S),k==0)
            v=0
            for i,pay in enumerate(fees):
                j=max(0,N-i-b)
                v+=min(a[0][i]*pay([a[k][j] for k in range(1,5)])**2 for a in nrm)
            grand[tag]+=div(v*w,S**3)
    return grand
def rows(path):
    with open(path) as f:
        for name,*v in csv.reader(f):yield [name,*map(int,v)]
def test(base):
    it=rows(base+'.csv')
    t,fees=exactcheck(it)
    with open(base+'.txt') as src:
        p,b,n,u=map(int,next(src).split())
        groups=[tuple(map(int,line.split())) for line in src]
    assert p==113 and b==4 and n==len(groups) and u==S
    paid=upper_groups(t,fees,groups)
    assert next(it)==['total',*paid,sum(paid)] and next(it,None) is None
    print('all grouped prices, groups, sum',len(groups),sum(paid),'PASS')
def report(path):
    small,total=list(rows(path))
    assert small[:7]==['small',38,15015,251,12,A,S] and len(small)==18
    assert total[0]=='total' and total[-1]==sum(total[1:-1]) and len(total)==13
    assert all(0<=x<=y for x,y in zip(small[7:],total[1:]))
    assert total[1]==0
    print('B before far tail x1e18 up')
    print('total',out(F(total[-1],S)))
    print('groups',*(out(F(v,S)) for v in total[1:-1]))
    print('B plus full q>2^64 x1e18 up',out(F(total[-1],S)+F(3610,10**12)))
if __name__=='__main__':
    (test if sys.argv[1]=='test' else report)(sys.argv[2])
