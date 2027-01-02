"""Here: python3 -I -B -S code/bothprice.py 256_40_5_8_16_4_2"""
from fractions import Fraction as F
from math import ceil
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from charged import G,S,top,V0,V1,exp2
from chargeplan import cap,choose,files,outer,Z
from linecost import cost
from linesieve import data
from complement import loghi,loglo
from linegrid import pw
def constants():
    assert V0<loglo(2)<loghi(2)<V1 and 224*V0>155
    q=1+F(1,2**220)
    assert q*(F('.35056')+F(1,2**219))<F('.3691')*F('.95')
    assert loghi(F(960*45,10*155))<F('3.33')
    assert q*F('2.221')*(F('.5')+F('3.33')/155)<F('.3691')*F('3.15')
    assert loghi(960)<F('6.9')
    assert q*F('2.221')*(F(4,3)+F('6.9')/155)<F('3.07')
    assert F('3.07')*F('.24')*3<6*F('.3691')
    assert F('3.15')*F('.269')<F('.848')
    assert F('4.10')*F('.006')+F('1.06')<F('1.09')
    assert F('.718')**2>F('.515')
    for j in range(224,768):
        t=j*20-1815
        assert exp2(j)-3*t>=36*G
        assert (1<<int(j*G//2-3*t))>=(2**36*j*V1)**G
        assert G*j-3*t>0
        assert (G*j-t)>2*(exp2(j)-3*t)
    assert 40*F(4,3)**10*225**10/2**149<F(1,10**15)
    assert (F(226,225)**10)**3<F(3,4)**3*4
    print('joint constants PASS')
def price(J,growth):
    assert 224<=J<288
    # Ratios to the d or d^2 weight in the two sums.
    assert F(41,16)+F(8)*pw(1-J,18)<=F('2.564')
    assert F(8)**2>52*pw(1,6)
    h=max(F('2.564'),pw(121*9-4*J,72))
    amount=5*h*pw(10-J,9)*growth/(1-pw(-1,10))
    return ceil(amount*10**8)
def run(name,dim=(256,512,1024,2048,2560),sig=9,last=None,label='both'):
    j,m,y,g,b,w,u=map(int,name.split('_'))
    assert 224<=j<288 and w==4 and 28<=m<=80 and G%m==0 and 4<=y<=10
    Y,B,R,m1,late=files(j,True,label)
    assert Y[0]==4*y and m==m1 and j*20-1815>14*G
    V=cost(name)
    if last is not None:
        assert y<=last<=10
        for v in range(y+1,last+1):
            alt=cost('_'.join(map(str,(j,m,v,g,b,w,u))))
            start=(v-y)*4
            for row,z in zip(V,alt,strict=True):
                assert len(row)==len(z)+start
                row[start:]=[min(a,r) for a,r in zip(row[start:],z,strict=True)]
    print(name,'joint',last)
    f,h=choose(j,inputs=(Y,B,R,V,late),outer_prices=outer(j,Y,m),last_price=F(1,10**15))
    for n in dim:
        r=cap(j,n,10 if n==256 else 4 if n==512 else sig,f,h,True)
        for G1 in (100,1000,10000):
            e=price(j,G1)
            print('G',G1,'epsilon and cap 1e8',e,*(t-e for t in r))
    return f,h
if __name__=='__main__':
    constants()
    for name in sys.argv[1:]:
        key,sep,num=name.partition('+')
        run(key,last=int(num) if sep else None)
