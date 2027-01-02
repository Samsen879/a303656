"""From here: python3 -I -B -S code/siftsum.py"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sys,csv,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from blend import a,b,groupfee,charges,items,sq,data,cuts,root,selector,up
from pairedsift import S,extraction
def baseprices():
    selector.sizes=Counter(int(r[1]) for r in csv.reader(open(root/'sel.csv')))
    with contextlib.redirect_stdout(io.StringIO()):
        small=selector.price([root/'sel_3_13.csv',root/'sel_17_31.csv'])
    G=charges(items(256,35))
    v={s:sum(r[k] for k in ('G0','Gi','Gc')) for s,r in G.items()}
    spans=data(256,14)
    assert list(map(cuts.__getitem__,(2,3,8,14)))==[37,101,1001,9974]
    for i,r in spans.items():assert F(r['G'],1<<148)==v[i]
    layers=[]
    for c in range(4):
        def out(i,k):
            return sq(sum(v[t] if t>=14 else min(v[t],F(spans[t]['P'+format(c,'02b') if c else 'R'],1<<148))
                            for t in range(i,k)))
        layers.append([sq(small[c]),out(2,3),out(3,8),out(8,14),out(14,35)])
    return layers,[sq(sum(v[i] for i in range(j,35))) for j in (22,26,30,31,32)]
def read():
    values={}
    for c in range(1,4):
        h,r=extraction(root/f'pairedsift_15015_251_8_{c}.csv')
        assert h==(15015,251,8,c)
        values[c]={j:[F(x,S) for x in z]+[F(3610,10**12)] for j,z in r.items()}
    values[0]={j:[F(0)]*12 for j in values[1]}
    return values
def fee(a,Y,p):
    w=sum((x+y)**2 for x,y in zip(p[2:],groupfee[2:]))
    return a+sq(Y+sum(x*x+2*x*y for x,y in zip(groupfee,p))+2*b*sq(w)+b*b)
def native():
    return F('.000356423')+sq(F(1423**2+2639**2,10**12)),F('.003825075')+F('.003352')
def nonzero():
    assert 31**2*(2+F(1,2**38))/2**38<F(1,10**8)
    return sq(F('.5001')**2*F('.000946214438844')+F('.000166848577842'))
def table():
    L,P=baseprices()
    values=read()
    z0,z1=native()
    nz=nonzero()
    print('native, nonzero norms x1e12',*(up(x,12) for x in (z0,z1,nz)))
    assert nz<F('.0201')
    print('J; base x1e12 and safe residual x1e4 for c=00,01,10,11')
    for j in values[0]:
        costs=[]
        for c in range(4):
            x=values[c][j]
            z=[z0,z1,sq(x[1]),sq(x[2]),sq(sum(x[3:]))]
            Y=sum((r+s)**2 for r,s in zip(z,L[c]))
            p=[sq(Y)]+[t+sq(sum(x[i:])) for i,t in enumerate(P,4)]
            R=fee(a+nz,Y,p)
            T=max(0,int((F(1,5)-R-F(1,10**12))*10**4))
            assert not T or R+F(T,10**4)<F(1,5)
            costs.extend([up(R,12),T])
        print(j,*costs)
if __name__=='__main__':table()
