from math import gcd
x = 3**24
D = (x**3 + 1)*(x**19 + 1)
C, rem = divmod((x**57+1)*(x+1), D)
a = 651169
M, remainder = divmod(C, a)
assert not rem and not remainder and gcd(C,D)==1
assert (x%19, ((x**57+1)*(x+1))%19, D%19, C%19)==(7,16,16,1)
adverse = 619905070305084409208929
assert adverse == a * 951987994368719041
assert gcd(adverse,C)==a and gcd(adverse,M)==1
for u in [1, M, a, 2, M*a, 3*M, adverse, *range(1,400)]:
    mod = a*u
    assert (M%u==0) == (pow(3,1368,mod)==mod-1 and gcd(mod,D)==1)
print("PASS: cofactor removal, coprimality and the native wrong-stock control")
