from fractions import Fraction as F
A3,A5,C,ell = F(167,500),F(49,100),F(391,100),F(9999,10000)
a=F(891,3700); b=F(21,10)*a+F(133,7400); z=2**55
assert F(694,1000)**3>A3 and F(18332,10000)**9>C**4
assert F(100008,100000)**9*ell**7>1
assert F(4046,10000)**2>A3*A5
assert 2*F(314159,100000)/9-(F(44,63))**3/6>F(16,25)
am=a*(F(1,2)+F(55,100)/38)+b/38
K=F(10001,10000)*F(z,z-1)
diag=K*(am*F(694,1000)/F(999,1000)/F(299,1000)
       +F(4046,10000)/ell*(am*F(694,1000)+a/76))
nondiag=K*F(12,5)*F(694,1000)*F(18332,10000)*F(100008,100000)*(
    am*F(275,56)+a*F(81,49)/76)
retained=F(53,10)*F(15,37)*(F(297,500)+F(86,125)/38)/F(999,1000)/F(9999,10000)
assert diag<F(369,1000)
assert nondiag<F(2082,1000)
assert retained<F(1317,1000)
assert diag+retained+9<11
assert F(10000,7999)*F(10000,15999)+F(8,159990)+F(16,10)/F(992,1000)<F(12,5)
assert F(13791,10000)*z+230*F(694,1000)<F(693147,500000)*z
assert F(1,420*38)+F(1,2**55)<F(1,10000)
assert F(10001,10000)+F(51,50)*(F(1,2**27)+F(76,2**36))<F(1001,1000)
print("PASS all rational lower-log, window, directed closed-tail constants")
