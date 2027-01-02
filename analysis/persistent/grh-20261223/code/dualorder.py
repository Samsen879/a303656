"""Here: python3 -I -B -S code/dualorder.py 12 | cmp - code/receipts/dualorder12.txt"""
from fractions import Fraction as F
from pathlib import Path
from math import ceil
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordscale import cap
from ordpay import root,data,sr
from ordtrim import parts

def budget(sig):
    v=[];t=[]
    for i,c in enumerate((0,1,0,2)):
        lines=(root/f'match{sig}_{c}_check.txt').read_text().splitlines()
        assert lines[-1].endswith(' PASS')
        row,=[l.split() for l in lines if l.startswith('best 256 1024 ')]
        v.append(int(row[3+2*i]));t.append(int(row[4+2*i]))
    if sig==12:
        assert v==[10432238,11864762,9449949,10178475] and t==[22,20,22,22]
    print('signed through',sig-1,'post (1407) x1e8',*v,'b0',*t)
    z=cap(256)
    assert z==F(652790895,10**12)
    b=[F(x+62309,10**8)-z for x in v]
    print('joint by parity x1e12',*(int(x*10**12) for x in b))
    return min(b)

def price():
    grid=[(304,0),(400,0)]+[(j,e-1) for j,e in parts if j>=480]
    d=data(32,2,True)
    assert len(d[304])==52
    tab={int(l[4:].split()[0]):int(l.split()[1]) for l in (root/'couple2_32.txt').read_text().splitlines() if l.startswith('step')}
    a=[F(0)]*52
    print('threshold, power, cumulative units, step price up x1e18')
    for j,k in grid:
        b=ceil(sr(sum(x*x for x in d[j]))*10**18)
        assert b==tab[j] and k>=0
        a=[x+(1<<k)*y for x,y in zip(a,d[j])]
        print(j,k,sum(1<<e for l,e in grid if l<=j),b)
    large=[(l,h//2-25) for l,h,*_ in (map(int,r.split()) for r in (root/'caprange.txt').read_text().splitlines()[5:]) if l>=2048]
    assert len(large)==29 and large[0]==(2048,33) and large[-1]==(65536,567)
    rows=grid+large
    for (i,k),(j,h) in zip(rows,rows[1:]):
        if i>=864:
            assert sum(1<<e for l,e in rows if l<=i)>=4*j
    assert (864,13) in grid
    print('52 component prices up x1e18',*(ceil(x*10**18) for x in a))
    x=sr(sum(z*z for z in a));y=F(117,1<<27);z=F(1,1<<18)
    print('step sum, growth, top, total up x1e18',*(ceil(t*10**18) for t in [x,y,z,x+y+z]))
    assert x+y+z<F('.000275')
    return x+y+z

def run(sig):
    b=budget(sig)
    if sig==12:assert b==F('.094469789105')
    f=F('.000057489457350')+5000*(F(1,10**8)+F(3780219886853324,10**24))
    assert f<F('.000126390557')
    paid=F('.000126390557')+F('.000065835227')
    assert paid==F('.000192225784')
    h=price()
    rem=b-paid-F('.000275')-F('.094')
    print('slack x1e12 using .000275',int(rem*10**12),'actual lower',int((rem+F('.000275')-h)*10**12))
    assert rem>0
    print('PASS')
if __name__=='__main__':run(int(sys.argv[1]))
