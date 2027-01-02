"""Here: python3 -I -B -S code/descendcost.py | cmp - code/receipts/descendcost.txt"""
from fractions import Fraction as F
from math import ceil, factorial
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gapcover import table,bound,powup,root
from loggrid import mass,moment,lnlo,R
from indexholder import cubemass

# First j, 1000 xi,w,v,z. Only the last column determines the deletion.
par=[(256,175,159,323,8),(264,175,160,324,8),(280,175,160,325,8),
     (288,176,160,323,15),(304,176,161,323,15),(320,175,161,323,15),
     (352,180,162,319,28),(384,179,162,319,28),(400,180,163,320,28),
     (512,189,164,312,55),(576,191,164,313,55),(640,199,165,314,55),
     (768,200,165,307,75),(960,200,166,307,75)]
def constants():
    def inv(y):
        return 1/sum(y**k/factorial(k) for k in range(31))
    assert F(15,100)*256*lnlo>25 and F(7,10)*25>16*F(694,1000)
    y=F(25)
    c=1+F('.45')*inv(y*F('.175'))
    assert F('1.35')*(F('.8')-1/F('17.5'))>1
    assert F('1.25')*y*inv(y*F('.24'))+c*(F('1.35')+inv(y*F('.24'))/F('.7'))<F('1.45')
    assert (1+F('.45')*F('2.6')*inv(y/4))/(1-inv(y))<F('1.02')
    assert F('1.403')*F('1.02')<F('1.44')
    assert F('8.885')*F('.633')*F('.50001')<F('3.2')
    assert F('.25')*256-1>62
    assert F('.05')*256>4 and F('.16')*256>35
    assert F('1.5')*F('.16')*256>60
    assert F(4,3)**2<2
    print('prime sums and split constants PASS')
def price(j,row,I,D,standard=True):
    assert 256<=j<1024 and row[0]<=j
    xi,w,v,z=[F(t,1000)for t in row[1:]]
    if standard:
        assert z==F(max(t for t in table if t[0]<=j)[3],1000)
    assert F('.16')<=xi<=F('.2') and F('.15')<=w<=min(F('.17'),xi)
    assert F('.25')+F('.75')*z<=v<=F('.36') and z>0 and j*(xi-z)>2
    L=lnlo*j
    u=F('1.5')*xi
    nu=powup(-xi*j)/L+F('1.44')*powup(-w*j)/(w*L**2)+F('3.2')*powup((u-F('.5'))*j)
    a=root(moment(5,j,I[j])*nu**4,5)
    rho=F('8.885')*(F('.033')+max(2*v,4*w))*powup(-F(j,2))
    b=root(rho**4*F(I[ceil((1-u)*j)],R),5)
    b*=F('1.45')*powup(F('.8')*v*j)/(v*L)+2*(F('1.45')*powup(F('.8')*w*j)/(w*L))**2
    q=F('10.5')*powup(z*j)
    e=F('3.38')*powup((xi/3+z-v)*j)/L*root(F(D[ceil((1-v)*j)],R)/v,3)
    return [ceil(x*10**60) for x in (q*a,q*b,e)]

def pool(rows):
    # d's in 10^-60, w's in 10^-3
    stack=[]
    for j,(a,b,d) in enumerate(rows,256):
        assert a>0 and b>0 and d>0
        x,w=j,694+(1000 if j==256 else 0)
        while stack and stack[-1][3]*w<d*stack[-1][2]:
            x,_,y,g=stack.pop()
            w+=y;d+=g
        stack.append((x,j,w,d))
    assert sum(s[2]for s in stack)==1000+694*len(rows)
    assert sum(s[3]for s in stack)==sum(s[2]for s in rows)
    assert all(a[3]*b[2]>=a[2]*b[3] and a[1]+1==b[0]for a,b in zip(stack,stack[1:]))
    return stack,sum(root(F(1223*w*d,10**66),2) for x,j,w,d in stack)
def outer():
    t=[bound(row)[1:] for row in table[5:]]
    return sum(a for a,b in t),root(sum(b for a,b in t)*F('.973')/F('6.25'),2)
def charge(I,D,plan=par,standard=True,emit=False):
    rows=[price(j,max(p for p in plan if p[0]<=j),I,D,standard)for j in range(256,1024)]
    stack,schur=pool(rows)
    a,b=(F(sum(x),10**60)for x in list(zip(*rows))[:2])
    c,d=outer()
    if emit:
        print('start xi w v z end common pair_or_prime sum_e 1e21')
        for row,hi in zip(plan,[p[0] for p in plan[1:]]+[1024]):
            print(*row,hi-1,*[ceil(F(sum(x),10**39)) for x in zip(*rows[row[0]-256:hi-256])])
        print('blocks',len(stack),'nonsingle',sum(y>x for x,y,w,d in stack))
        for x,y,w,m in stack:
            if y>x:print('block',x,y,w,m)
        print('common prime_pair schur outer1 outer2 sum up x1e18')
        print(*[ceil(x*10**18) for x in (a,b,schur,c,d,a+b+schur+c+d)])
    return a+b+schur+c+d
if __name__=='__main__':
    constants()
    price0=charge(mass(5,1024),cubemass(),emit=True)
    base=F('.101459245515')+F('.000192225784')-F('.000037002502')
    upper=F('.000003191568350')
    assert price0<upper and base-upper==F('.101611277228650')
    print('available floor x1e15',int((base-price0)*10**15))
    print('PASS')
