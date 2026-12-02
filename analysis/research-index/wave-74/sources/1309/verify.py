from fractions import Fraction as F

tags = [3**(4+6*i)+5**d for i in range(21) for d in (5,23)]
w = [20-19*(s%19 == 6) for s in tags]
mass = [sum(a for s,a in zip(tags,w) if s%127 == t)
        for t in range(127)]
assert sum(w) == 574 and max(mass) == mass[10] == 40
assert sum(s%127 == 10 for s in tags) == 2
ratio = F(128*sum(w)-127*mass[10], 42*19*127)
assert ratio == F(34196,50673)

r, Q = 3591443, 3648456
assert (r%216, r%7, r%19, r%127) == (11,2,6,10)
print(F(mass[10],sum(w)), ratio, r, Q)

