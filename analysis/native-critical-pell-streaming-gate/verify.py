from math import isqrt

def pell_binomial(j):
    a = b = 0
    choose, three = 1, 3**j
    for i in range(j+1):
        term = (choose*three) << (i+i//2)
        if i % 2:
            b += term
        else:
            a += term
        choose = choose*(j-i)//(i+1)
        three //= 3
    return a,b

C,K,U,W,G,D = 2928,2422,6,12,72,24
h = 5**(C//2)
N = 3**K*(3**U-1)
J = 5**(U+W)-5**U
E = 3**C-3**(K+U)-5**U
assert 0<N<3**C and 2*(N*E+J*h*h)<h**3

a,b = pell_binomial(C+1)
assert a*a-2*b*b==1 and b>2*N
z = a*N//b
assert z==isqrt(2*N*N)

block = (z//h)%(250*D)
q0 = z//(D*h)
decrement = (N-J)**2 < 4*G*(h*h+E)*q0*q0
q = q0-decrement
assert q==isqrt((N-J)**2//(4*G*(h*h+E)))
offsets = [j for j in range(-11,13) if (q+j)%250 in (82,168)]
assert (block,q%250,decrement,offsets)==(3768,157,False,[11])
print(block,q%250,decrement,offsets)
