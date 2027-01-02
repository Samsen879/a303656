"""Here: python3 -I -B -S code/frontbands.py 512 8"""
from pathlib import Path
import io,contextlib,sys
from math import ceil
sys.path.insert(0,str(Path(__file__).resolve().parent))
from front import price, F, groupfee as fees, cuts, sq, prefix, a, b, up
A=F('.00005277')+F('.0000011')+F('.00000141')+F(1,2**22)+F(1,2**90)
def support(s):
    groups=[2,2**18,2**21,2**24,2**28,2**32,cuts[-1]]
    # The group boundaries are powers of 2, whereas the actual tops are odd.
    return [i for i,(l,h) in enumerate(zip(groups,groups[1:])) if cuts[s]<h and cuts[s+1]>l]
def dual(y,first):
    # Input y is a certified upper bound for each disjoint slice.
    # Maximization in the primal variables only supplies a rational pivot.
    rows=[]
    for i,z in enumerate(y):
        g=[k for k in support(i) if k>=first]
        if g and z:rows.append((g,z))
    w=fees
    a0=[F(0)]*len(w);mix=[]
    for g,z in rows:
        assert 1<=len(g)<=2
        a0[g[0]]+=z
        if len(g)==2:mix.append([*g,z,z])
    for _ in range(12):
        for row in mix:
            i,j,z,t=row
            left=a0[i]-t;right=a0[j]-z+t
            f=min(z,max(F(0),((right+z)*w[i]**2-left*w[j]**2)/(w[i]**2+w[j]**2)))
            f=max(0,min(z,F(int(f*10**32),10**32)))
            row[3]=f
            a0[i]+=f-t;a0[j]-=f-t
    assert sum(a0)==sum(z for g,z in rows)
    x=[sq(v) for v in a0]
    u=sum(f*h for f,h in zip(w,x))+sum(z*max(w[i]/x[i] for i in g) for g,z in rows)
    l=sum(2*w[i]*(x[i]-F(1,10**24)) for i in range(first,len(w)))
    assert l<=u and u-l<=F(1,10**20)
    return u,sum(v*v for v in w[first:]),sum(a0)
def batch(n,stop,smaller=None,values=None):
    if n==256:
        sm,span=prefix()
        d=[[F(0),F(0)]+[span(c,i,i+1) for i in range(2,35)] for c in range(4)]
    else:
        with contextlib.redirect_stdout(io.StringIO()) as f:
            sm,d=price(n,stop)
        assert f.getvalue().strip().splitlines()[-1].startswith('3 ')
    if smaller is not None:
        assert len(smaller)==4 and all(0<=x<=y for x,y in zip(smaller,sm))
        sm=smaller
    if values is not None:
        assert len(values)==4 and all(len(r)==35 for r in values)
        assert all(0<=x<=y for a0,b0 in zip(values,d) for x,y in zip(a0,b0))
        d=values
    assert all(support(i) for i in range(35))
    print('n',n,'stop',stop,'crossings',*(i for i in range(35) if len(support(i))>1))
    print('x1e15 c square cross highcross highcharge base extended allow1e8 total')
    for c in range(4):
        y=[sm[c],F(0)]+[z*z for z in d[c][2:]]
        assert support(0)==support(1)==[0]
        u,z,total=dual(y,0)
        assert total==sum(y)
        v,j,t=dual(y,2)
        high=b*b+2*b*sq(j+t+v)
        base=a+sq(total+z+u+high)
        new=base+A
        rate=ceil((F(1,5)-new)*10**8)-1
        bound=new+F(rate,10**8)
        assert bound<F(1,5)<=bound+F(1,10**8)
        print(c,*(up(t,15) for t in (total,u,v,high,base,new)),rate,up(bound,15))
if __name__=='__main__':
    n,stop=map(int,sys.argv[1:])
    batch(256,35)
    batch(n,stop)
