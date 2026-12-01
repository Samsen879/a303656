"""Frozen literal C. Arithmetic inputs for proved structural theorems only.
Python 3 standard library; this is NOT a two-square certificate for C.
"""
from math import gcd, isqrt, prod
from hashlib import sha256
C,rem=divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem==0 and C.bit_length()==832
assert sha256(str(C).encode()).hexdigest()=='1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2'
D=4881
a=68248115439546959849817435571092475379441525015751864585003434745847789594235503208832147887304406718898971078813839167419831
b=142991727069295733093077558431480169822414060291263111500248325524833351284140893769883117806547903152781318606457660987374980
x=126486535191847620663967929100395960554098739324243886260240298197442372808914657019468991688747949101449162963713572879118427
y=95423245000739644803107651060481140277995385197770424227723410472159704702682958594252363190364843574756710858422206648212562
assert a*a+b*b-32*D==C
assert x*x+y*y+D*746**2==C
assert gcd(C,2*D*32*746)==gcd(C,2*a)==gcd(C,2*x)==1
assert (b-1)**2<b*b-32*D<b*b
assert y*y<y*y+D*746**2<(y+1)**2
assert isqrt(C)**2!=C and isqrt(39929*C)**2!=39929*C
assert isqrt(C+32*D)-isqrt(32*(D+4))-1>2*(1<<414)
P=114399845016951322909879911366867541743002035181
r,rem=divmod(25000**2*(3**113-7986363)+8*5**70+1,9)
assert rem==0 and r==D*37*41*67362697*P
ga=-56962480503192132809140520580
gb=91900520975963674722294420113
assert ga*ga+gb*gb==r//D and gcd(ga,gb)==1
assert gcd(C,prod((2,3,5,7,37,41,1627,67362697,P,39929)))==1
assert 39929==173**2+100**2
assert (39929*C)%3==1 and (39929*C-554**2)%1627==0
for p in (3,1627):
    assert all(p%k for k in range(2,isqrt(p)+1))
    assert pow(C%p,(p-1)//2,p)==p-1
assert pow(2,C-1,C)!=1  # Exact compositeness; NOT a non-Gaussian certificate.
print('PASS: frozen 832-bit C and both actual integer quaternion norm-C points.')
print('PASS: arithmetic inputs of slice, denominator, unit-gap, field, and trace proofs.')
print('PASS: exact two-sign ambient compression; original conic directions still required.')
print('C as an integer sum of two squares: UNKNOWN.')
