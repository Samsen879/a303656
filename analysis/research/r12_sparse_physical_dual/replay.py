from math import comb, factorial

def v3(n):
    assert n
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

def f(u):
    return (1 + 3*u)**2 + (3*u)**2

def difference(values):
    n = len(values)-1
    return sum((-1)**(n-i)*comb(n,i)*x for i,x in enumerate(values))

q = 729
gamma = [1,-2]
for j in range(2,32):
    gamma.append(-2*gamma[-1]-2*gamma[-2])
inverse = [gamma[j]*3**j % q for j in range(6)]
assert inverse[4:] == [405,486] # formal inverse top two coefficients
vals = [pow(f(u),-1,q) for u in range(7)]
diffs = [difference(vals[:j+1]) % q for j in range(7)]
assert diffs == [1,174,603,0,243,0,0]
w = [(-1)**(4-u)*comb(4,u)*vals[u]%q for u in range(5)]
assert w == [1,29,609,149,184]
assert sum(w)*9 % (9*q) == 2187
assert all(sum(w[u]*f(u)*u**j for u in range(5))%q == 0 for j in range(4))

def interp(u,coeffs):
    y = 0
    for j,c in enumerate(coeffs):
        if j<=u:
            y += c*comb(u,j)
    return y

for u in range(q):
    assert f(u)*interp(u,diffs[:5])%q == 1
    assert f(u)*3*interp(u,diffs[:4])%q == 3

for m in range(1,30):
    if m%4 == 3:
        continue
    q = 3**(m+v3(factorial(m))+1)
    ws = [(-1)**(m-u)*comb(m,u)*pow(f(u),-1,q)%q for u in range(m+1)]
    assert sum(ws)%q and v3(sum(ws)%q)==v3(factorial(m))+m
    assert all(sum(ws[u]*f(u)*u**j for u in range(m+1))%q == 0 for j in range(m))

def F(x):
    return (3+3*x)**2 + (3*x)**2
assert [sum(F(x)%q==0 for x in range(0,q,3)) for q in (9,27)] == [3,0]
print('Exact five-point obstruction, minimum degree/constant controls, and fixed-prime family through m=29 PASS')
