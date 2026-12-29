"""Here: python3 -I -B -S code/mixplancheck.py 12 sieve code/receipts/mixplan12_sieve.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bandverify import costs,paid
from paidcheck import prefix,big,cover,cuts,actual,base,Z,u
from paidfront import high,prices
M=10**8
def inspect(c,mask,heights):
    y,b,T,m,last=actual(c,256)
    assert len(heights)==b.index(48)+1
    assert sorted(heights)==heights and 20<=heights[0]<=heights[-1]<=56
    assert m==40 and y==list(range(20,57))
    plan=heights+[56]*(len(b)-len(heights))
    assert len(mask)==30 and set(mask)<=set('10')
    act=frozenset(i for i,s in enumerate(mask,19)if s=='1')
    missing=paid(256,act)
    strip=0
    for t,v in zip(y[:-1],T,strict=True):
        n=sum(x<=t for x in plan)
        if n:strip+=min(v[n-1:])
    # Rebuild the *unaggregated* 241 terms from the period table.
    rows=[(base(256)[plan[0]-20],[0])]
    for k in range(144,385):
        support=[i for i in range(19,49) if max(8*i-8,k-1)<min(8*i,k+1)]
        h=max(next(z for l,z in zip(b,plan)if l>=i)for i in support)
        v=costs(256,c,h,k,act.issuperset(support))
        rows.append((v,[i-18 for i in support]))
    assert len(rows)==242
    return last+strip+missing,rows

def check(sig,kind,fn,active):
    early=prices(sig,active,True)
    if early is None:
        sm,d=prefix(sig)
        early=[[sm[i],F()]+[z*z for z in d[i][2:]]for i in range(4)]
    late=high(kind)
    U=iter(Path(fn).read_text().splitlines())
    assert next(U).split()==['prefix',str(sig),'high',str(late),'slices',*map(str,active)]
    print('prefix',sig,'high',late,'slices',*active)
    for col in range(4):
        for mode in range(4):
            w=next(U).split()
            assert w[:4]==['result',str(col),str(mode),'x1e12']
            fixed,norm,free,count=map(int,w[4:])
            assert count>0 and min(fixed,norm,free)>0
            total=sum(F(t)for t in ('.00005277','.0000011','.00000141','.000369633',
                               '.000652790895','.000192225784'))
            total+=F(1,2**22)+F(1,2**90)+F(1,10**15)+F(1,10**24)
            bounds={'P':[(early[col][0],[0])]+[(early[col][j],cover(cuts[j],cuts[j+1])) for j in range(2,35)],
                    'R':[(F(late,u)**2,[31])],
                    'A':[(F(a,10**9)**2,list(range(l,h))) for l,h,a in zip([0,1,4,7,11,15],
                      [1,4,7,11,15,32],[38860,1585083,1019090,722950,439286,5290136])],
                    'B':[(F('.0002931')**2,list(range(4,32)))]}
            if mode:
                extra,bounds['H']=big(mode)
                total+=extra
            mass=0
            for j in range(count):
                key,coef,mask,*plan=next(U).split()
                assert key=='plan' and int(coef)>0
                mass+=int(coef)
                value,entries=inspect([0,1,0,2][col],mask,list(map(int,plan)))
                total+=F(value*int(coef),M*Z)
                bounds['T'+str(j)]=[(F(v*int(coef)**2,M*M*Z),slots)for v,slots in entries]
            assert mass==M
            weights={}
            for d in sorted(bounds):
                a,b,*v=next(U).split()
                assert (a,b)==('weights',d) and len(v)==32
                weights[d]=list(map(int,v))
                assert min(weights[d])>=0
            sums=list(map(sum,zip(*weights.values(),strict=True)))
            cost=F()
            for d,rows in bounds.items():
                for val,ids in rows:
                    assert val>=0 and ids
                    if val:
                        assert all(weights[d][i]>0 for i in ids)
                        cost+=val*max(F(sums[i],weights[d][i])for i in ids)
            assert total*u<=fixed and cost*u*u<=norm*norm
            gap=F(1,5)-total-F(free,u)
            assert gap>0 and gap*gap>cost
            exact=F(isqrt(cost.numerator*10**48//cost.denominator)+1,10**24)
            print('col',col,'m',mode,'plans',count,'x1e12',free,'slack x1e18',int((gap-exact)*10**18),flush=True)
    assert not list(U)
    print('PASS')
if __name__=='__main__':check(int(sys.argv[1]),sys.argv[2],sys.argv[3],list(map(int,sys.argv[4:])))
