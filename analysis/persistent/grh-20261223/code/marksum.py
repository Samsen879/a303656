"""Here: python3 -I -B -S code/marksum.py code/receipts/marks_56_4_401.txt"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import sys,csv,contextlib,io
sys.path.insert(0,str(Path(__file__).resolve().parent))
from siftsum import a,b,groupfee,charges,items,sq,data,cuts,root,selector,up,read,native,nonzero
from markscheck import parse,rate
def prefix():
    selector.sizes=Counter(int(r[1]) for r in csv.reader(open(root/'sel.csv')))
    with contextlib.redirect_stdout(io.StringIO()):
        sm=selector.price([root/'sel_3_13.csv',root/'sel_17_31.csv'])
    G=charges(items(256,35))
    v={s:sum(r[k] for k in ('G0','Gi','Gc')) for s,r in G.items()}
    o=data(256,20)
    for i,r in o.items():assert F(r['G'],2**148)==v[i]
    assert [cuts[j] for j in (2,3,5,22,26,30,31,32)]==[37,101,401,200001,1000001,16777216,134217728,1073741824]
    def span(c,i,j):
        return sq(sum(v[t] if t>=20 else min(v[t],F(o[t]['P'+format(c,'02b') if c else 'R'],2**148))
                      for t in range(i,j)))
    return sm,span
def funds(path,nu=None):
    (j,u,start,tiny),groups,_,_,value=parse(path)
    assert not tiny and 38<=j<=120
    # The volume bound is monotone in J. Round down to an available row.
    sm,span=prefix()
    x=read()
    low=max(h for h in x[2] if h<=j)
    past=[list(map(int,line.split())) for line in (root/'past.txt').read_text().splitlines()[6:23]]
    def sigma(p):
        w,r=rate(p)
        return r/(1-w*r)
    assert len(past)==17 and all(sigma(r[0]+1)==sigma(r[1]) for r in past)
    p0,p1=native()
    A=a+(nonzero() if nu is None else nu)
    assert A<=F(1,5)
    small,large=F(11,10),F(5)
    print('J u s secondary J',j,u,start,low)
    print('native A x1e15',up(p0,15),up(p1,15),up(A,15))
    print('all x1e15: c W root base groups high old total then admissible residual x1e4')
    for c in range(4):
        v=F(value[c][1],2**128) if c else F(0)
        def z(i=6):return sq(sum(x[c][low][i:]))
        def L(i,j=35):return span(c,i,j)
        pre=(sq(sm[c])+p0,L(2,3)+p1,L(3,5),L(5,30),L(30)+z())
        main=sum(m*t*t for m,t in zip((small,small,2,large,small),pre))
        pc=[sq(sum(t*t for t in pre)),L(22)+z(),L(26)+z(),pre[4],L(31)+z(7),L(32)+z(8)]
        mm=[large]*3+[small]*3
        extra=sum(m*h*(h+2*k) for m,h,k in zip(mm,groupfee,pc))
        high=large*b*b+2*b*sq(sum((m*(h+k))**2 for m,h,k in zip(mm[2:],groupfee[2:],pc[2:])))
        old=sum(F(r[6+c],2**148)*sigma(r[1]) for r in past)
        total=F(2,5)*A+v+main+extra+high+old
        t=(F(1,25)-total)*25000
        lim=(t.numerator-1)//t.denominator
        assert total+F(lim,25000)<F(1,25) and A+F(lim,10000)<F(1,5)
        print(c,*(up(t,15) for t in [v,sq(v),main,extra,high,old,total]),lim)
if __name__=='__main__':
    for path in sys.argv[1:]:funds(path)
