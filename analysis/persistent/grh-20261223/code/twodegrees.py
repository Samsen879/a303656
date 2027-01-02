"""Here: python3 -I -B -S code/twodegrees.py | cmp - code/receipts/twodegrees.txt"""
from fractions import Fraction as F
from math import ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import root,I,fk
from moments import logbounds

def constants():
    p=fk.primes_upto(16384)[1:]
    B=prod(max(1,I(t)**40/t**3) for t in p)
    U=prod(max(1,I(t)**8/t) for t in p)
    C=F(4,3)**60*prod(F(64,t)for t in p if 31<t<64)
    assert B<2**(40*152) and U<2**(8*7) and C<25**6
    assert (1<<40)<16384**3 and (1<<8)<16384
    assert all(I(t)**3<=t for t in p)
    print('odd primes',len(p),'B^40 U^8 C^6 bits or integer',ceil(B).bit_length(),ceil(U).bit_length(),ceil(C))
    assert F(1,6)-F(3,20)>F(1,100)
    assert F(1,2)-F(1,6)-F(2,9)-F(3,40)>0
    assert F(1,5)+F(3,5)*F(3,40)==F(49,200)
    assert F(1,2)-2*F(49,200)==F(1,100)
    assert F(1,2)-F(49,200)>F(1,4)
    assert 1<<250>20000 and F(1,2)-F(49,200)>F(1,4)
    # q-projection, two cases.
    assert -F(5,18)+F(16,90)==-F(1,10)
    assert F(1,3)-F(16,9)*F(6,5)<0
    assert F(7,18)-F(1,2)==-F(1,9)
    assert -F(1,9)+F(1,90)==-F(1,10)
    assert F(1,3)-F(1,9)*F(6,5)==F(1,5)
    assert -F(1,10)+F(1,5)*F(3,40)==-F(17,200)
    assert 9*6**4<1<<14 and 34+14-2*199==-350
    assert 36*(1<<17)<3072**2
    # Bound all high-aux terms compared with the original Y using I(D), tau(n).
    assert F(1536)**3*2<2**34
    assert -F(1,3)+F(1,4)+F(5,6)*F(1,24)==-F(7,144)
    assert F(76,3)-F(7,144)*1024<-24
    assert F(34,3)-F(5,144)*1024<-24
    # Degree thresholds even at the earlier endpoints.
    assert F(3,4)*1024+11<=600+18*10
    assert F(18,256)/F('.693')<F(3,4) and 20000**3<2048**4
    assert 29+3*6<50 and 3*(1+F(3,2)*4/50)<4
    assert 600+19*10<800 and 19*(1+F(3,2)*20/800)<20
    assert F(12,2**199)<F(1,2**195)
    lo,hi=logbounds(100)
    a,b=logbounds(2)
    assert F('6.6438')<lo/b<=hi/a<F('6.64386')
    assert ceil(100*(50+4*hi/a))==7658
    assert ceil(100*(800+20*hi/a))==93288
    assert F(33,20)*F(1,256)*6<1
    assert F(1,2)+F(1,1<<42)<F('.501')
def price():
    rate=F('.501')*root(F(1,1<<58),3)[1]*3*root(F(1,255),3)[1]
    rate+=F(3,1<<195)/5/255**5
    f=10*F(1<<256,(1<<256)-1)*25*F('2.11')*rate
    w=F(120)*F('2.142')*F(1,(1<<47)*1023)
    assert F(1025,1024)**30*F(1,2)<F('.968')**20
    g=3072*32768*root(F(1,1<<1024),20)[1]/F('.032')
    g+=F(6,1<<175)/2/1023**2
    print('x1e15 common W q',*(ceil(v*10**15)for v in (f,w,g)))
    h=f+w+g+F('.000124385348127')+F('.000015535243533')
    assert F('.094')+h<F('.094337679105')
    assert sum(map(F,['.094','.000189272768629','.000124385348127','.000015535243533','.000000000000002','.000001216145088']))==F('.094330409505379')
    print('total, slack x1e15',ceil((F('.094')+h)*10**15),int((F('.000337679105')-h)*10**15))
    print('j bits1 bits2 powers x1e6 down')
    for j in [256,512,1024,1280,1536,2048,4096,8192,16384,32768,65536,1048576]:
        h=F(33,20)*(j-1).bit_length()
        a=ceil(h*(1<<29)*j**2).bit_length()
        b=ceil(h*(1<<600)*j**18).bit_length()
        print(j,a,b,(F(3,4)-F(a,j))*10**6//1,(F(3,2)-F(b,j))*10**6//1)
if __name__=='__main__':
    constants();price()
