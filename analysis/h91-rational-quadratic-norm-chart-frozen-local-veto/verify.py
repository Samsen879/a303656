F = lambda t: t**8 + 356*t**6 + 49286*t**4 + 356*t*t + 1
P = lambda t: t**4 - 178*t*t - 1
D = lambda t: 712*t*t + 17604
for t in range(9):  # degree at most eight
    assert F(t) == P(t)**2 + t**4*D(t)
assert D(24) == 654**2
assert 34176**2 - 712*1308**2 == -4*712*17604 != 0

for u in range(7):  # cleared polynomial identity, degree at most six
    den = u*u - 712
    num = 24*den + 34176 - 1308*u
    yn = 654*den + u*(num - 24*den)
    assert yn*yn == 712*num*num + 17604*den*den

x,z = 39480499,2496966
assert x*x-250*z*z == 1 and x%2 == 1 and (2*x*z)%4 == 0
for x in range(1,8,2):
    for b in (0,4):
        assert ((x*x+10*b*b)%8,2*x*b%8) == (1,0)
assert (178+4401)%8 == 3
assert all(((a*a+10*b*b)%8,2*a*b%8) != (3,0)
           for a in range(8) for b in range(8))
