from fractions import Fraction as F
from math import lcm, prod

X = 5**2880
x, Y = 3*X//5 + 5, X//100 + 19
M, a = 1512, 287
lo, hi = (x-a)//M+1, (x+Y-a)//M
T = hi-lo+1
assert T == (x+Y-a)//M-(x-a)//M
assert x+Y <= X and a % 216 == 71 and a % 7 == 0

S = [3**c+5**224 for c in (1000,1008,1016)]
V = [3**c+5**296 for c in (2000,2008,2016)]
assert all((a-s)%7 for s in S+V) and max(S+V) < x
# Literal theta=9/10 native exponent boxes.
for c in (1000,1008,1016):
    assert X**9 <= 3**(40*c) and 3**(10*c) <= X**3
for c in (2000,2008,2016):
    assert X**9 <= 3**(20*c) and 3**(5*c) <= X**3
for d in (224,296):
    assert F(3,40) <= F(d,2880) <= F(3,20)

panel = {1: (), 19: (19,), 31: (31,), 589: (19,31)}

def component(labels, d, j):
    n = a+M*j
    return sum(prod(F(1-p*int((n-s)%p == 0),p-1)
                    for p in panel[d]) for s in labels)/F(len(labels))

def sum_period(values):
    q = len(values)
    blocks, rest = divmod(T,q)
    return blocks*sum(values)+sum(values[(lo+j)%q] for j in range(rest))

haar = F(0)
physical = F(0)
for d in panel:
    for e in panel:
        q = lcm(d,e)
        values = [component(S,d,j)*component(V,e,j) for j in range(q)]
        if d != e:
            assert sum(values) == 0
        else:
            direct = sum(prod(F(p*int((s-t)%p == 0)-1,(p-1)**2)
                              for p in panel[d])
                         for s in S for t in V)/F(9)
            assert sum(values)/q == direct
            haar += direct
        physical += sum_period(values)/T

values = [sum(component(S,d,j) for d in panel)
          *sum(component(V,d,j) for d in panel) for j in range(589)]
assert physical == sum_period(values)/T
assert haar == F(529511,524880)
assert T*(physical-haar) == F(-419957,874800)
print(haar, T*(physical-haar))
