"""Here: python3 -I -B -S code/abovewindow.py | cmp - code/receipts/abovewindow.txt"""
from fractions import Fraction as F
from math import ceil,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from earlycaps import fk,I,root
from moments import logbounds

def constants():
    # (1789), (1790), (1799): check the left endpoints and coefficients.
    l,h=logbounds(2)
    assert F('.693')<l<h<F('.694')
    j=256
    assert 177<j*l<j*h<178 and logbounds(178)[1]<6
    assert 1+F(256)*h/2 < F('.351')*256
    assert F('1.296')*(1+F(256)*h/2) < F('.455')*256
    assert (8*h+7)/(256*l)<F('.072')
    assert F('3.141')*F('1.072')<F('3.37')
    assert F('.507')+F('3.37')<F('3.88')
    assert F(1,1<<42)+j*h/12+8*h/6<F('.062')*j
    assert F('3.88')*F('.062')<F(1,4)
    assert F('.507')*(1+j*h/12)+F('3.37')<j
    assert 3**3<256 and 54+7*12<F(4096,24)
    assert 54+6*8>0 and 142**2>20000 and 142*j<1<<42
    assert 4000000*j*14*6<1<<42 and F(2,j)<l/6
    assert 1-(F(1,6)+F(1,j))*3>F(1,12)
    assert F(18,17)**5<3
    pp=fk.primes_upto(6**5)[1:]
    H=F(1)
    for t in pp:
        i=I(t)
        H*=max(F(1),max((i*i+e*i)**5/t**e for e in range(1,17)))
    assert H<1<<1600
    print('H^* fifth power',len(pp),'odd primes; ceiling bits',ceil(H).bit_length())
    # (1797) and following cases.
    assert 6**4<2**11 and 9*6**4<2**14
    assert F(1,5)-F(3,14)*F(14,15)==0
    assert -F(1,3)+F(3,40)+(F(4,3)-F(9,40))*F(3,14)<0
    assert F(17+40)*3 + 2 - 46*4 < 0 and 9**3*4*(1<<((17+40)*3))<1<<(46*4)
    assert 12*2**34 < (1<<36)**3
    a=F(1,(1<<12)*255)+F(10,(1<<39)*12*255**3)
    b=F(1,(1<<18)*2*255**2)
    assert a<F('.000000958') and b<F('.000000000030')
    total=sum(map(F,['.094195','.000000958','.000000000030','.000124385348127',
                     '.000015535243533','.000000000000002','.000001216145088']))
    assert total==F('.094337094766750')<F('.094337679105')
    print('extras U V, total, slack x1e15',ceil(a*10**15),ceil(b*10**15),int(total*10**15),
           int((F('.094337679105')-total)*10**15))

def main_terms():
    # (1729) with lower limit W>=2^42.
    for s,z in [(2,F('.65')),(F(8,3),F('.40'))]:
        assert F('1.296')*(1/(2*(F(s)-1))+(1+21*F('.694')+1/F(s))/(1<<42))<z
    assert 2*F('.455')**2*F('.65')<F('.27')
    assert 2*F('.455')**2*F('.4')<1
    assert F('7.25')**5>20000
    v=F(12)*F('1.664')/2*F('.455')**2*F('7.25')*F('3.5')*F('1.296')*(6*F('1.296'))**2
    assert v<4150
    for bias in [F(0),F(1,16)]:
        vals=[]
        for c,alpha,k in [(F('.27'),F(1,6),1),(F(1,1<<195),F(1,9),-5),(F(4150),F(1,5),1)]:
            a=alpha-bias
            t=root(F(1,1<<a.numerator),a.denominator,192)[1]
            v=c*F(256)**k*t**256/(1-F(257,256)**max(0,k)*t)
            vals.append(10*F(1<<256,(1<<256)-1)*v)
        print('bias',bias,'main x1e15',*(ceil(z*10**15)for z in vals+[sum(vals)]))
        assert sum(vals)<(F('.0032')if bias else F('.0000000345'))
    assert F('.09')+F('.0032')<F('.094195')
    print('degree lower factor beyond X and modulus upper exponent x1e6')
    for j in [256,512,1024,2048,4096,8192,16384,65536]:
        f=F(j)/(F('1.65')*logbounds(j)[1])
        g=min(1,F(5,6)+F(54+7*(j.bit_length()-1),j))
        print(j,int(f*10**6),ceil(g*10**6))
if __name__=='__main__':
    constants();main_terms()
