"""Here: python3 -I -B -S code/bridgevar.py | cmp - code/receipts/bridgevar.txt"""
from math import ceil
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mainterm import Q,root_up,fk,small,div
L=112
S=1<<L
# theta below is three times the exponent on k.
pairs=((1,0),(1,4),(2,0),(2,8))
def displacement(q,h,t,k,r):
    # y = q^(-h-k-t/6+r*(t/3-1)), k=h if q is the top, r=1 for the second series
    power=3*(h+k)+t//2+r*(3-t)
    assert power>0
    return root_up(div(S**3,q**power),3)
def shift(a,z,b):
    # Index 0 represents saturated weight. All shifts here have positive distance.
    assert 0<z<S
    g=div(z*a[0],S-z)
    answer=[g]*min(b+1,len(a))
    for i in range(len(answer),len(a)):
        answer.append(((a[i-b]+answer[i-b])*z+S-1)>>L)
    return answer
def factor(a,q,b,h,t,k):
    x=displacement(q,h,t,k,0)
    w=shift(a,x,b)
    if t:
        y=displacement(q,h,t,k,1)
        v=shift(w,y,b)
        c=div(2*(root_up(S**3*q**t,3)-S),q+1)
        w=[f+((c*(f+g)+S-1)>>L)for f,g in zip(w,v)]
    coeff=S+div(q*S,q*q-q-1)
    if (q<=31):
        coeff=div(coeff*4**h,3**h)
    elif not k:coeff<<=h
    return [((x*coeff+S-1)>>L) for x in w]

def check_exact(q,b,h,t,k):
    # Bound the exact fractional recurrence from both sides at small prime powers.
    # At t=0, all arguments are rational. For t>0 use enclosing rational cube roots.
    N=19
    d=[S//(i+1)for i in range(N)]
    ans=factor(d,q,b,h,t,k)
    lo=[]
    for up in [0,1]:
        p=root_up((1<<180)*q,3)
        root=F(p-up,1<<60)
        assert 1<root
        x=F(1,q**(h+k))/root**(t//2)
        y=x*(F(p-1+up,1<<60)**t/q)
        c=2*(F(p-1+up,1<<60)**t-1)/(q+1)
        s=F(q*q-1,q*q-q-1)
        s*=(F(4,3)if q<=31 else (1 if k else 2))**h
        # Enumerate shifts stopping at saturation, then sum the two geometric tails.
        out=[]
        for i in range(N):
            first=max(1,(i+b-1)//b)
            u=sum(d[i-j*b]*x**j*(1+c*sum((y/x)**v for v in range(j)))for j in range(1,first))
            u+=d[0]*(x**first/(1-x)+c*x**first*sum((y/x)**v for v in range(first))/(1-x)
                      +c*x*y**first/(1-x)/(1-y))
            out.append(s*u)
        lo.append(out)
    for l,u,v in zip(*lo,ans):
        assert l<=u and l<=v and u-F(S,10**12)<v<l+F(S,10**12)

def run(power=0):
    assert power in (0,12)
    for q in [3,7,37,101]:
        for h,t in pairs:
            for k in [0,h]:check_exact(q,4,h,t,k)
    print('independent local brackets 32 x 19 PASS')
    u=8;n=(40-power)*u+1
    initial=[root_up(1<<(L*u-i),u)for i in range(n)]
    cols=[initial]*len(pairs)
    # Outputs retain exact accumulated integers, including the top factors.
    # The four raw columns exclude the common coefficient and the Gamma majorant.
    print('Q cut, n, totals 4, maxima 4, low before next band 4; denominator 2^112')
    ps=fk.primes_upto(Q)[1:]
    j=0
    for limit in small:
        total=[0]*4;largest=[0]*4;first=j
        while j<len(ps) and ps[j]<limit:
            q=ps[j];b=(q**u).bit_length();j+=1
            for a,(h,t)in enumerate(pairs):
                price=factor(cols[a],q,b,h,t,h)[-1]
                total[a]+=price;largest[a]=max(largest[a],price)
                inc=factor(cols[a],q,b,h,t,0)
                cols[a]=[v+w for v,w in zip(cols[a],inc)]
        print(limit,j-first,*total,*largest,*(r[0]for r in cols),flush=True)
    assert j==len(ps)==22999
if __name__=='__main__':run(*map(int,sys.argv[1:]))
