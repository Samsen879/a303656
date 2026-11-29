from collections import Counter
from itertools import product
from math import gcd, lcm

def powers(base, modulus):
    assert gcd(base, modulus) == 1
    value, cycle = 1, [1]
    while (value := value*base % modulus) != 1:
        cycle.append(value)
    return cycle

def block(moduli, c0=0, d0=0):
    rows = [(m, pow(3,c0,m), 0 if m==25 else pow(5,d0,m),
             powers(9,m), [0] if m==25 else powers(pow(5,18,m),m))
            for m in moduli]
    return rows, lcm(*(len(row[3]) for row in rows)), lcm(*(len(row[4]) for row in rows))

def match(row, x, y, n):
    m,c,d,a,b = row
    return (c*a[x % len(a)] + d*b[y % len(b)] - n) % m == 0

def table(B, n, gx, gy):
    rows,L,R = B
    return Counter((x % gx,y % gy) for x,y in product(range(L),range(R))
                   if not any(match(row,x,y,n) for row in rows))

def join(A, B, n):
    gx,gy = gcd(A[1], B[1]), gcd(A[2], B[2])
    left,right = table(A,n,gx,gy),table(B,n,gx,gy)
    count = sum(w*right[k] for k,w in left.items())
    return count, ([left[i,0] for i in range(gx)], [right[i,0] for i in range(gx)]) if gy==1 else (left,right)

def full(A, B, n):
    return sum(not any(match(row,x,y,n) for row in A[0]+B[0])
               for x,y in product(range(lcm(A[1],B[1])),range(lcm(A[2],B[2]))))

def main():
    for first,second,want,tables in (
            ((7,23,43,67),(11,31,47,139),117175968,([0,5831,5593],[11264,9270,11286])),
            ((7,169),(11,19),36608,([0,325,338],[66,44,66]))):
        A,B=block(first),block(second)
        assert join(A,B,20470)==(want,tables)
        cells=lcm(A[1],B[1])*lcm(A[2],B[2])
        if cells < 10**6:
            assert full(A,B,20470)==want
        print("exact join",want,"cells",A[1]*A[2]+B[1]*B[2],"vs",cells)
    rs,L,R=block((7,43,71))
    assert (L,R)==(105,35)
    for N,ans in ((14149,1),(6624,0)):
        C=Counter(sum(1<<i for i,row in enumerate(rs) if match(row,x,y,N))
                  for x,y in product(range(L),range(R)))
        vals=[sum(n for k,n in C.items() if k & m==m) for m in (1,2,4,3,5,6,7)]
        assert vals==[1225,125,63,75,21,1,ans] and C[0]==2359-ans
    print("PASS: all six marginal overlaps agree, triple and survivors differ")
if __name__=="__main__": main()
