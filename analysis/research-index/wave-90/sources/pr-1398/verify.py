from math import gcd
expected = [875,659,443,227,11,1307,1091]
for a in range(7):
    c = 6 if a == 0 else 4
    n = next(n for n in range(11,1512,216) if n%7==a)
    assert n == expected[a]
    for i in range(12):
        for d in (5,23):
            s=3**(c+6*i)+5**d
            assert (n-s)%9==0 and s%7!=a
            m=(n-s)//9
            assert m%24==5 and gcd(m,168)==1
    print(a,c,n)
diff=5**23-5**5
assert diff%27==0 and diff%81!=0
