from math import isqrt

def floor_sum(n,m,a,b):
    total = 0
    while True:
        q,a = divmod(a,m)
        total += q*n*(n-1)//2
        q,b = divmod(b,m)
        total += q*n
        y = a*n+b
        if y < m:
            return total
        n,b = divmod(y,m)
        a,m = m,a

def check(M,u,K,stride):
    s = isqrt(M)
    assert s*s < M and M > max(4*u+4,u*u)
    blocks = visits = splits = singles = 0
    hits = []
    for e in range(0,K.bit_length(),stride):
        L,U = 1<<e,min(K,(1<<(e+stride))-1)
        S = 1 << (2*U.bit_length()+s.bit_length()+8)
        a = isqrt(M*S*S)
        lo = 2*u*S*S//(a+1)
        hi = (2*u*S*S+a-1)//a
        blocks += 1
        for sign,low,high in ((1,lo,hi),(-1,-hi,-lo)):
            stack = [(L,U)]
            while stack:
                l,r = stack.pop()
                n = r-l+1
                margin = (16*S+s*l-1)//(s*l)
                count = (
                    floor_sum(n,S,a+1,(a+1)*l+high)
                    - floor_sum(n,S,a,a*l+low-margin)
                )
                visits += 1
                assert count >= 0
                if count == 0:
                    continue
                if l == r:
                    singles += 1
                    z = M*l*l+sign*4*u*l-4
                    b = isqrt(z)
                    if b*b == z and (b-l)%2 == 0:
                        hits.append((l,sign,b))
                else:
                    splits += 1
                    mid = (l+r)//2
                    stack.extend(((l,mid),(mid+1,r)))
    return blocks,visits,splits,singles,sorted(hits)

# 小窗逐项对照，包含上一轮确实接受的正控 k=1。
ref = []
for k in range(1,201):
    for sign in (-1,1):
        v = 941*k*k+sign*24*k-4
        b = isqrt(v)
        if b*b == v and (b-k)%2 == 0:
            ref.append((k,sign,b))
assert check(941,6,200,3)[-1] == ref
assert (1,1,31) in ref

C,r = divmod(3**540+5**270+7986363-3**113-5**200,441*39929)
u = 2370
M = C-u*u
assert r == 0 and C%24 == 17 and M%8 == 5

K = 1<<8192
result = check(M,u,K-1,384)
assert result == (22,44,0,0,[])
s = isqrt(M)
assert M-4*u-4 > (s-1)**2
assert ((M*K-2*u).bit_length(),((s-1)*K).bit_length()) == (9024,8608)
print(result,9024,8608)

