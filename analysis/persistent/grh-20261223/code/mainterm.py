"""From here: bash code/mainterm.sh.  With committed data: python3 -I -B -S code/mainterm.py"""
from fractions import Fraction as F
from math import ceil,prod
from pathlib import Path
import csv,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from compare import small,large,sqhi
from complement import fk,ehi,loglo
from dyadic_check import div
Q=1<<18
S=1<<42
Y=1<<100
A=F(41,16)
cx=F('1.332')

def root_up(n,m):
    x=1<<div(n.bit_length(),m)
    while True:
        y=((m-1)*x+n//(x**(m-1)))//m
        if x<=y:break
        x=y
    x+=int(x**m<n)
    assert (x-1)**m<n<=x**m
    return x
def constants():
    v=sum(F(1,d*d) for d in range(1,202,2))+F(1,402)
    pr=prod(1+F(1,(p-1)*(p*p-1)) for p in fk.primes_upto(101)[1:])
    assert v<F('1.234') and v*pr*ehi(F(1,20000))<cx
    assert F(5,6)+v*(ehi(1)/2-1)<cx
    assert 2**(963*((3**10).bit_length()))<3**10000
    assert 2**(963*((5**10).bit_length()))<5**10000
    assert F(28,29)>F(963,1000) and 7**10>2**28
    # worst large-prime and dyadic block
    W=F('1.032')
    assert 1+F(1,Q)+2*(F(1,64)+F(1,64**2))<W
    x=F(1,Q)
    assert 2*(2*W/(1-x)+W*W*(1+x)/(1-x)**2)<F('6.27')
    assert F('6.27')*(1+F('1.62')/16)<7
    assert (F('.722')+F('1.53')/16)*W**2/(1-x)**2<1
    g=ehi(F(7,120))
    assert g/(1-g/2)<3
    assert A==F('2.5625') and F(5159)**3<2**37

def check_small(path,corrected=False,window=38):
    # Rebuild all entries by acting on the two axes independently.
    u=10;L=window;n=L*u+1
    w=[min(S,div(window*1000*u*S,1000*u+963*a),root_up(2**((43-window)*u+a),u)) for a in range(n)]
    w=w[::-1]
    d=[[div(x*y,S) for y in w] for x in w]
    receipt=list(csv.DictReader(open(path)))
    assert [int(row['q']) for row in receipt]==fk.primes_upto(127)[1:]
    for row in receipt:
        q=int(row['q']);b=(q**u).bit_length()
        def shift(t,u,v):
            res=[[0]*n for _ in range(n)]
            for i in range(n):
                a=max(0,i-b*u)
                for j in range(n):
                    h=max(0,j-b*v)
                    res[i][j]=div(t[i][j],q-1) if (i,j)==(a,h) else div(t[a][h]+res[a][h],q)
            return res
        def hit(v):
            if not corrected:return div(v*(q+1),q)
            return div(q*v,q-1)+div(v,(q-1)*(q*q-q-1))
        x=shift(d,0,1);y=shift(d,1,0)
        v=shift(x,1,0)[-1][-1]
        assert hit(hit(v))*(4 if q<=31 else 3)==int(row['upper'])
        z=shift([[a+b+c for a,b,c in zip(*r)] for r in zip(d,x,y)],1,1)
        for i in range(n):
            for j in range(n):
                h=hit(x[i][j]+y[i][j]+hit(z[i][j]))
                d[i][j]+=div(4*h,3) if q<=31 else 2*h
    print("independent two-dimensional grid",len(receipt),"rows")

def local(q,with_loss,corrected=False):
    # u is for exponent 1, v for all exponents >=2
    u=v=1+F(1,q)
    if with_loss:
        y=F(root_up(q<<90,3),1<<30)
        u+=2*(y*y-1)/q
        v+=2*(y*y+y)/q
    if corrected:
        h=F(q*(q-1),q*q-q-1)
        u*=h;v*=h
    I=F(4,3) if q<=31 else 2
    L=1+I*((2*u+u*u)/q+(2*v*(1+u)+v*v+2*v*v/(q-1))/(q*(q-1)))
    H=(u/q+v/(q*(q-1)))**2*(F(4,3) if q<=31 else 1)
    return L,H
def prices(path,corrected=False):
    constants()
    out=[]
    for loss in (False,True):
        pp=Y
        g=[F() for _ in small];i=0
        if not loss:
            rows=list(csv.DictReader(open(path)))
            assert [int(r['q']) for r in rows]==fk.primes_upto(Q)[1:]
        for j,q in enumerate(fk.primes_upto(Q)[1:]):
            while q>=small[i]:i+=1
            L,H=local(q,loss,corrected)
            if loss:g[i]+=F(ceil(pp*H),Y)
            else:
                t=int(rows[j]['upper'])
                assert 0<t<1<<62
                g[i]+=F(t,3*S)
            pp=ceil(pp*L)
        k=18
        for h in large:
            y=F()
            while k<min(120,h):
                pp=ceil(pp*ehi(F(7,k)))
                y+=F(pp,Y*k*2**k)
                k+=1
            if h>120:y+=F(3*pp,Y*120*2**120)
            g.append(y)
        out.append(g)
    return out

def norms(vals,factor=cx):
    base,loss=vals
    assert len(base)==len(loss)==23
    eta=factor/(38*loglo(2))
    return [eta*(sqhi(a)+A*sqhi(b)/5159) for a,b in zip(base,loss)]
def report(path,corrected=False,factor=cx):
    vals=prices(path,corrected)
    a,b=vals
    m=norms(vals,factor)
    table=(37698,583536,3300427,10183704,11352603,12433186,15647612,19094549,21054647,16218238,16639172,12587089,7841360,18375631,10022096,5484184,2123040,824032,97376,10345,94,1,1) if not corrected else (62708,1011443,5610768,17008316,18801313,20500915,25707468,31255886,34345473,26390585,27027133,20414367,12706546,29805856,16256158,8895520,3443638,1336606,157947,16780,152,2,1)
    assert tuple(ceil(10**9*x) for x in m)==table
    lim=(F('1.398147'),F('3198.667'),F('.084637858')) if corrected else (F('1.008336'),F('2098.834'),F('.051810707'))
    assert sum(a)<lim[0] and sum(b)<lim[1] and sum(x*x for x in m)<lim[2]**2
    print("exclusive endpoint / base^2 up x1e12 / error^2 up x1e6 before scaling / norm up x1e9")
    for z,x,y,t in zip([*small,*[-k for k in large[:-1]],'inf'],a,b,m):
        print(z,ceil(10**12*x),ceil(10**6*y),ceil(10**9*t))
    print("two squares",float(sum(a)),float(sum(b)))
    print("total upper x1e12",ceil(sqhi(sum(x*x for x in m))*10**12))
if __name__=='__main__':
    if len(sys.argv)==2:check_small(sys.argv[1])
    else:report('code/receipts/mainterm.csv')
