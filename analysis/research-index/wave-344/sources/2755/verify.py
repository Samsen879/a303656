from fractions import Fraction as F
from math import ceil, factorial, floor, isqrt

scale = 10**18
Alo = F(203071536744564821325954, 10**24)
Ahi = Alo + F(1, 10**24)
raw = 203071536740874548
T = isqrt(16*raw*scale//4503**2) + 2
assert T == 400297218182577 and F(raw,scale)+F(3,2**1200)<F(204,1000)
assert (F(T,scale)-F(1,2**588))**2>F(16*raw,4503**2*scale)
B = F(1,9500)+F(2167,10**6)
head = 224201585006408

A0 = 1/(1-F(291803558458345998,10**24))
beta = A0*F(271772074279126736580-759407019371064967,10**24)
w, lam = F(13,100), F(320000,31734567)
t = lam*w
assert t == F(41600,31734567)
delta = F(1123,200)*F(4*11**11,13**13)*(w-beta)**13/(A0**12*w**2)
Dtest = ((F(7,20)*(A0-1)+F(31,100)*beta)/(lam**2*A0**3)
         + delta/t**2)
assert ceil(Dtest*10**9)==827265635 and Dtest<F(828,1000)

ln2_lo = 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(8))
def exp_lo(x):
    return sum(x**j/factorial(j) for j in range(20))

assert ln2_lo>F(693147,10**6)
assert exp_lo(F(1099,1000))>3 and exp_lo(F(161,100))>5 and exp_lo(F(7,5))>4
c = F(99,100)*F(693147,10**6)*290000000
L3, L5 = 180000000, 123000000
assert c-F(7,5)>max(L3*F(1099,1000),L5*F(161,100))
assert F(75,10**6)**2>F(1,L3) and F(91,10**6)**2>F(1,L5)
assert F(3,2)*(F(3,L3)+F(1,L5))<F(1,10**6)
W = F(47,16)*F(40,27)*F(6,5)*F(18,17)*F(25,7)
low_abs = F(17,25000)
primes = [p for p in range(7,35802,4) if all(p%d for d in range(2,isqrt(p)+1))]
from math import prod
assert len(primes)==1913 and prod(F(p,p-1) for p in primes)<F(5,2)
assert F(270760259111,10**12)+F(19,1000)<F(3,10)
assert W==F(2350,119)<20 and W*Dtest*F(167,10**6)**2<low_abs**2

rows = [
    ("safe",203634608596585385,120151666273683,42622967564304,
     563071852020564,203858810181591795,2190875840975745,21311483782151),
    ("physical",203581594171255720,77459193381342,32301015126980,
     510057426690899,203805795756262130,2217383053640577,16150507563489),
]
Hraw = [42622967564303246700, 32301015126979087605]
for (name,P,low,high,signed,cap,need,center), hraw in zip(rows,Hraw):
    assert signed==low+high+T and cap==head+P+2
    Hlo, Hhi = F(hraw,10**24), F(hraw+1,10**24)
    assert ceil(Hlo*scale)==ceil(Hhi*scale)==high
    assert ceil((Alo+Hlo)*scale+low+T)==ceil((Ahi+Hhi)*scale+low+T)==P
    assert ceil(Ahi*scale+signed)==P+1  # individually rounded rows cannot be added
    objective = F(P-1,scale)
    assert all(ceil(scale*(B+(f+F(T,scale)-objective)/2))==need
               for f in (Alo,Ahi))
    assert floor(scale*(objective-Ahi-F(T+low,scale))/2)==center
    # Negative control: grant the low pairing even its favorable upper limit.
    assert Alo+F(T,scale)+2*(B-low_abs)>F(P,scale)
    print(f"{name}: low threshold {need}, centered tolerance {center} (1e-18 ticks); rejected")

X = F(457,4)
lens = [next(e for e in range(20) if (4*b**e)**100>X**99) for b in (3,5)]
labels = [3**u+5**v for u in range(lens[0]) for v in range(lens[1])]
N = floor(2*X)-floor(X)
assert lens==[4,3] and labels.count(28)==2 and N==114 and X!=N
assert (floor(X-28),floor(2*X-28))==(86,200)
assert all(floor(2*X-s)-floor(X-s)==N and (2*X-s)-(X-s)==X for s in labels)
# A synthetic sign control with the true mod-5 mark values.
b, D = [F(2,3)]*2+[1]*3, [4,4,-2,-2,-2]
assert sum(D)/5>0 and sum(x*y for x,y in zip(b,D))/5==F(-2,15)
print("PASS: rational ledger, low norm, literal endpoints and marked-sign control")
