"""Here: python3 -I -B -S code/gramjoin.py | cmp - code/receipts/gramjoin.txt"""
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bridgegram import cut_value


def tables():
    def read(name):
        return [s.split() for s in Path('code/receipts/'+name+'.txt').read_text().splitlines()]
    data=read("q31unique")
    exact=F(int(data[-2][-2]),2**76)
    first=F(int(data[-2][-1]),10**18)
    assert exact<first==F('.000001017270502340')
    u,=[[int(x),int(y)] for name,d,j,x,y,*rest in (row+['']*5 for row in read('q31quota'))
        if (name,d,j)==('total','5','63')]
    net=first+F(u[1],10**18)
    assert net==F('.000095757180879718')
    print('first, quotas and sum x1e18',int(first*10**18),*u,int(net*10**18))
    row,=[r for r in read('lowdirect_price') if r[:3]==['net','37','241']]
    l,r=F(int(row[4]),10**21),F(int(row[6]),10**21)
    assert l<=F('.000916870614844') and r<=F('.000915824368320')
    assert l<F('.030279871447')**2 and r<F('.030262590245')**2
    vals=[list(map(int,row)) for row in read("bridgesift") if row[0].isdigit()]
    assert len(vals)==28 and vals[0][0]==241 and vals[-1][1]==2**24
    assert all(a[1]==b[0] for a,b in zip(vals,vals[1:]))
    total=sum(row[-1] for row in vals)
    assert total==82863251275032692+13
    print('low sq x1e15, middle rows and sum x1e18',ceil(l*10**15),ceil(r*10**15),len(vals),total)


def cost(G,n):
    z={k:F(v) for k,v in G.items()}
    return cut_value(z,n,verify=True)[2]


def test():
    # Two disjoint rows, binary states with identical costs.
    n=2
    keys=list(product(range(n),range(2),range(n),range(2)))
    a={k:2 for k in keys}
    flat=cost(a,n)
    bills=[]
    for mix in (0,1):
        credit=lambda i,j:2 if mix else 4*int(i==j)
        bills.append(8+cost({k:max(0,t-credit(k[0],k[2])) for k,t in a.items()},n))
    assert flat==8 and bills==[12,8]
    print('two slots',flat,*bills)
    n=4
    keys=list(product(range(n),range(2),range(n),range(2)))
    count=strict=signed=0
    for k in range(24):
        # Overlapping, nonnegative entries. z is a positive scaling.
        V=[[F(1+(3+p+a*k+p*a+7*k)%13,7) for p in range(n)] for a in range(5)]
        x=[sum(v) for v in V]
        z=[F(5+((k+1)*(i+7))%6,9) for i in range(5)]
        G={key:F((k+1+sum(key))**2%31+1,11) for key in keys}
        before=cost(G,n)
        for sign in (1,-1):
            W=[[F(1+((a+b+1)*k+a*b)%5,15)*(sign if (a+b)%2 else 1) if a!=b else F(0)
                for b in range(5)]for a in range(5)]
            rate=[sum(abs(W[a][b])*z[b] for b in range(5))/z[a]for a in range(5)]
            charge=sum(h*y*y for h,y in zip(rate,x))
            def adj(i,j):
                return sum(V[a][i]*V[b][j]*W[a][b] for a,b in product(range(5),repeat=2))
            A=[[adj(i,j) for j in range(n)]for i in range(n)]
            assert sum(map(sum,A))==sum(x[a]*W[a][b]*x[b] for a,b in product(range(5),repeat=2))<=charge
            after=charge+cost({(i,s,j,t):max(F(0),v-A[i][j]) for (i,s,j,t),v in G.items()},n)
            exact=cost({(i,s,j,t):v-A[i][j] for (i,s,j,t),v in G.items()},n)
            assert before==sum(map(sum,A))+exact<=after
            count+=1
            strict+=int(before<after)
            signed+=int(min(map(min,A))<0)
    print('coupled, strict, with negative entries',count,strict,signed)


if __name__=='__main__':
    tables()
    test()
    print('PASS')
