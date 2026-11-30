from math import gcd

E,U,W = 20186395111860173428050,696150,156026934144900
K = E-U*(127*103*131*151+1)//2
a,b = K//U,1+W//U
assert K%U == W%U == 0 and a%2 == 0 and (b-1)%4 == 2
assert 2*U+3*W == 468080803827000
assert (2*U+3*W)**3 < K*K
assert {r for r in range(1,120) if gcd(r,120)==1 and r%12==1
        and (r%5 in (1,4))==(r%8 in (1,7))} == {1,13,37,49}

U,a,b = 6,2,3
L,W = U//2,U*(b-1)
C,delta = 3**L*5**(W//2),b*(a+1)-a
h1,h2 = 3**(U*(a+1))+5**U,3**(U*a)+5**(U*b)
gs = []
for e in (1,-1):
    g = gcd(h2,C-e)//2
    assert g == gcd(C-e,5**(U*delta)+1)//2
    assert pow(3,L*delta,g)==(-e)%g
    assert pow(5,U*delta,g)==(-1)%g
    gs.append(g)
assert gcd(h1,h2)==2*gs[0]*gs[1] and gs[1]==13
assert (h1%13**3,h2%13**3)==(1755,2028)
print("PASS")
