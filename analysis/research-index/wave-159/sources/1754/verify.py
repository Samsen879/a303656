for r in (71, 179):
    for c,d,e,f,want in [(0,0,0,1,12), (0,0,1,3,7), (0,2,4,6,6)]:
        s, t = 3**c + 5**d, 3**e + 5**f
        hits = 0
        for k in range(100, 149):
            n = r + 216*k
            assert n > max(s,t)
            hits += any(m % 7 == 0 and m % 49 != 0 for m in (n-s,n-t))
        assert hits == want

for c in range(4, 16, 2):
    for d in range(0, 73, 18):
        assert (3**c + 5**d) % 216 == 82

print('Actual union-count controls and first-moment progression verified.')
