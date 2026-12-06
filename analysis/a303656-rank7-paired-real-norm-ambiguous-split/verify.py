from math import gcd

def reduce_form(a, b, c):
    while True:
        k = (a-b)//(2*a)
        b, c = b+2*k*a, c+k*b+k*k*a
        if a <= c:
            return a, abs(b) if a == c else b, c
        a, b, c = c, -b, a

def paired(n, a, b, h, j):
    assert b*b-2*a*a == j*j-2*h*h == -n
    assert gcd(a*b*h*j,n) == gcd(a,h) == 1
    d = gcd(n,b*h-j*a)
    assert 1 < d < n and gcd(d,n//d) == 1
    # Coprime a,h allow direct CRT composition of I_1 and conjugate I_2.
    r = b+a*((-j-b)*pow(a,-1,h) % h)
    c, rem = divmod(r*r+n,a*h)
    assert rem == 0
    return tuple(sorted((d,n//d))), reduce_form(a*h,2*r,c)

neg = paired(161,9,1,11,9)
pos = paired(697,19,5,23,19)
assert neg == ((7,23),(7,0,23)) and 161 % 49 == 14
assert pos == ((17,41),(29,24,29)) and 697 == 16**2+21**2

C, rem = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
assert rem == 0 and C.bit_length() == 832
u, v = C-1, 0
while u % 2 == 0:
    u, v = u//2, v+1
x, table = pow(2,u,C), []
for _ in range(v+1):
    table.append((gcd(x-1,C),gcd(x+1,C),gcd(x*x-2,C)))
    x = x*x % C
assert v == 6 and table == [(1,1,1)]*7
assert (C-2370**2) % 8 == 5
print(neg, pos, len(table), table[0])
