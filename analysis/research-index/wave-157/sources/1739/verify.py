from math import gcd

def ratio_hits(n, p, H, K):
    L = H*K//gcd(H, K)
    out = set()
    for t in range(1, p-1):
        if pow(t, L, p) != 1:
            continue
        x = n*pow(1+t, -1, p) % p
        y = t*x % p
        if pow(x, H, p) == pow(y, K, p) == 1:
            out.add((x, y))
    return out

for n, count in [(71, 1), (179, 3)]:
    direct = {(pow(9,i,271), pow(25,j,271))
              for i in range(15) for j in range(27)
              if (pow(9,i,271) + pow(25,j,271) - n) % 271 == 0}
    assert ratio_hits(n, 271, 15, 27) == direct
    assert len(direct) == count

for n, expected in [(2015, [283,187]), (6551, [931,835])]:
    assert n % 216 == 71
    remainders = [n-9**i-25**j for i in range(3) for j in range(3)]
    assert min(remainders) > 0
    assert [v//7 for v in remainders if v % 7 == 0] == expected

n = 2015
assert (n**3 - 8)*(n**3 + 1)**2 % 343 == 147
assert gcd(9**3-1, 25**3-1)//gcd(9-1, 25-1) == 7

print('Real ratio and valuation controls verified.')
