"""Here: python3 -I -B -S code/stairaudit.py 13 .work/stairshare13.txt | cmp - code/receipts/stairaudit13.txt"""
import sys,csv
from math import isqrt,ceil,floor
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mixplancheck import inspect
from paidcheck import prefix,cuts,cover
from paidfront import high
from ordgroups import ranges

u=10**12
M=10**8
P=Path('code/receipts')
def extra():
    book=[(376,0)]
    book.extend((512+64*i,max(i,2*i-3)) for i in range(9))
    book.extend((1088+128*i,15+3*i) for i in range(8))
    assert len(book)==18
    table=list(csv.reader(open(P/'couple2_32.csv')))
    assert int(table[0][-1])==2**272 and len(table)==55
    assert [int(k) for k in table[2][1:]]==ranges
    col={int(x):i for i,x in enumerate(table[1][1:],2)}
    root=2**176
    out=[]
    for j,row in enumerate(table[3:]):
        assert row[:2]==['fee',str(j)] and len(row)==len(col)+2
        z=0
        for t,e in book:
            n=int(row[col[t]])+(2**90 if j==51 else 0)
            assert n>=0
            # Round per row and step before summing. Use integer squares.
            b=isqrt(n<<80)
            b+=int(b*b<(n<<80))
            assert (b-1)**2<(n<<80)<=b*b or b==n==0
            z+=b<<e
        out.append((F(z,root)**2,cover(*ranges[j:j+2])))
    assert sum(x for x,c in out)>0
    print('H 52 rows, 18 steps, x1e18 square up',ceil(sum(x for x,c in out)*10**18))
    return out

def verify(sig,path):
    sm,v=prefix(sig)
    rows=extra()
    f=iter(Path(path).read_text().splitlines())
    t=high('cut')
    assert next(f).split()==['signature',str(sig),'high',str(t)]
    values=[]
    for c in range(4):
        key,idx,unit,*r=next(f).split()
        assert (key,idx,unit)==('result',str(c),'x1e12')
        a,b,floor,count=map(int,r)
        assert min(a,b,floor,count)>0
        costs={'H':rows,'R':[(F(t,u)**2,[31])],'P':[(sm[c],[0])]+[
             (v[c][i]**2,cover(cuts[i],cuts[i+1])) for i in range(2,35)],
             'A':[(F(x,10**9)**2,list(range(i,j))) for i,j,x in [
                (0,1,38860),(1,4,1585083),(4,7,1019090),(7,11,722950),
                (11,15,439286),(15,32,5290136)]],
             'B':[(F(2931,10**7)**2,list(range(4,32)))]}
        fixed=sum(F(x) for x in ['.00005277','.0000011','.00000141','.000369633',
                    '.000652790895','.000192225784'])
        fixed+=F(1,2**22)+F(1,2**90)+F(1,10**15)+F(1,10**24)+F(117,2**27)+F(1,2**20)
        mass=0
        for i in range(count):
            label,weight,mask,*heights=next(f).split()
            assert label=='plan' and int(weight)>0
            w=F(int(weight),M)
            val,bands=inspect([0,1,0,2][c],mask,list(map(int,heights)))
            fixed+=w*val/10**28
            costs['T'+str(i)]=[(w*w*z/10**28,s) for z,s in bands]
            mass+=w
        assert mass==1 and fixed*u<=a
        weight={}
        for name in costs:
            key,x,*r=next(f).split()
            assert key=='weights' and x in costs and x not in weight and len(r)==32
            weight[x]=list(map(int,r))
            assert min(weight[x])>=0
        squares=F(0)
        for group,items in costs.items():
            for value,slots in items:
                assert value>=0
                if not value:continue
                assert min(weight[group][i] for i in slots)>0
                squares+=value*max(F(sum(a[i] for a in weight.values()),weight[group][i]) for i in slots)
        assert squares*u**2<=b*b
        gap=F(1,5)-fixed-F(floor,u)
        assert gap>0 and gap**2>squares
        margin=int((gap-F(1+isqrt(squares.numerator*10**48//squares.denominator),10**24))*10**18)
        assert margin>0
        print('col plans allowance x1e12 margin x1e18',c,count,floor,margin)
        values.append(F(floor,u))
    assert not list(f)
    return values

def last(free):
    lim=F('.000061484')
    assert F(3780219886853324,10**24)<lim**2
    change=F('.000192225784')-F('.000057489457350')-lim-F('.000037002502')-F('.000018382353')-F(5,4096*255)-F('.0000544')-F('.000006')
    print('delta floor x1e15',floor(change*10**15))
    result=min(free)+change
    print('value and gain vs 2809, floors x1e15',int(result*10**15),int((result-F('.101275863641'))*10**15))
    assert result>F('.101276102229')
    print('PASS')
if __name__=='__main__':
    last(verify(int(sys.argv[1]),sys.argv[2]))
