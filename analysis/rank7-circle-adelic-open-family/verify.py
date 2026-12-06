A = 3**540 - 3**113 + 7986363
T, D = 5**5, 441*39929
F = lambda z: z**54-z**40+A
C, rem = divmod(F(T), D)
assert rem == 0 and C.bit_length() == 832
assert [C % p for p in (8, 3, 7, 11, 19)] == [1, 2, 1, 4, 18]
for p, e in ((3, 3), (7, 3), (11, 1)):
    assert F(T) % p**(e-1) == 0 and F(T) % p**e != 0

q, S = 19, 6
m = q*q
assert F(6) % q == 0
assert (54*6**53 - 40*6**39) % q == 14
assert (5**2 - (6-T)**2) % q == 4**2 % q
L = 4*3**3*7**3*11
a = L*(5*pow(L,-1,m) % m)
t = (T + 2*a*S*pow(1+S*S,-1,m)) % m
value = F(t)*pow(D,-1,m) % m
assert (a, L*m, t, value) == (112465584, 147101724, 63, 266)
print(a, L*m, t, value//19)
