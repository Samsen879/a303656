def eps(n, p):
    x, y = 1, 0
    a, b = 9*pow(2, -1, p)%p, pow(2, -1, p)
    for _ in range(n):
        x, y = (a*x+77*b*y)%p, (a*y+b*x)%p
    return x, y

assert eps(4,79) == (78,0) and eps(8,79) == (1,0)
assert eps(16,31) == (30,0) and eps(32,31) == (1,0)
allowed = [n for n in range(32) if eps(n,79)[0] == 0]
assert allowed == list(range(2,32,4))
t2 = {(2*eps(n,31)[0])**2 % 31 for n in allowed}
assert t2 == {10,25}
assert {(5-t)%31 for t in t2} == {11,26}
assert pow(11,15,31) == pow(26,15,31) == 30
print("Q(sqrt(77)): trace-zero classes at 79 all fail at 31")

