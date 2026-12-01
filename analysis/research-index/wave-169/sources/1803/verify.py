from math import isqrt

def arithmetic(v):
    """Return odd inert-free support and ordered signed r_2."""
    admissible = v % 2 == 1
    x, D, p = v, 1, 2
    while p*p <= x:
        a = 0
        while x % p == 0:
            x //= p
            a += 1
        if a and p % 4 == 3:
            admissible = False
            if a % 2:
                return False, 0
        if p % 4 == 1:
            D *= a+1
        p += 1
    if x > 1:
        if x % 4 == 3:
            return False, 0
        if x % 4 == 1:
            D *= 2
    return admissible, 4*D

def direct_r2(v):
    R = isqrt(v)
    hits = 0
    for x in range(-R, R+1):
        y = isqrt(v-x*x)
        if x*x+y*y == v:
            hits += 1 if y == 0 else 2
    return hits

for r in (71,179):
    # Native shifts h=6480 and h=600 give v_5(h)=1 and 2.
    for s,t,want in [(82,6562,3), (106,706,4)]:
        two = first_only = second_only = 0
        for u in range(25):
            a,b = r+216*u-s,r+216*u-t
            if a%5 == 0 and a%25 != 0 and b%5 == 0 and b%25 != 0:
                two += 1
            first_only += a%5 == 0 and a%25 != 0 and b%5 != 0
            second_only += b%5 == 0 and b%25 != 0 and a%5 != 0
        assert (first_only,second_only,two) == (0,0,want)

for r,expected in [(71,(45,27013120)), (179,(36,18049536))]:
    hits = moment = 0
    for u in range(100,220):
        n = r+216*u
        a,b = n-82,n-6562
        ka,ra = arithmetic(a)
        kb,rb = arithmetic(b)
        assert (ra,rb) == (direct_r2(a),direct_r2(b))
        if ka and kb:
            hits += 1
            moment += ((ra//4)*(rb//4))**4
    assert (hits,moment) == expected

print('native finite moments and corrected collision rows passed')
