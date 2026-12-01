X, H = 2**17, 500
spf = [0]*(X+1)
for p in range(2, X+1):
    if spf[p] == 0:
        for m in range(p, X+1, p):
            if spf[m] == 0:
                spf[m] = p

exact, shallow, tail = [bytearray(X+1) for _ in range(3)]
for m in range(1, X+1):
    x, bad, low, high = m, 0, 0, 0
    while x > 1:
        p, d = spf[x], 0
        while x % p == 0:
            x //= p
            d += 1
        if p % 4 != 3 or d % 2 == 0:
            continue
        bad += 1
        if p == 3 or d < 3 or p**d < H:
            low += 1
        else:
            high += 1
    exact[m], shallow[m], tail[m] = bad == 0, low == 0, high

labels = [3**c+5**d for c in range(12) for d in range(9)
          if 3**c+5**d < X]
assert min(3**12, 5**9) > X
for r, expected in [(71, (303,25,5)), (179, (303,41,13))]:
    count = W2 = D2 = 0
    for n in range(X//2+1, X+1):
        if n % 216 != r:
            continue
        rem = [n-s for s in labels if s < n]
        w = sum(tail[m] for m in rem)
        delta = sum(shallow[m]-exact[m] for m in rem)
        assert 0 <= delta <= w
        count, W2, D2 = count+1, W2+w*w, D2+delta*delta
    assert (count, W2, D2) == expected
    print(r, count, W2, D2)
