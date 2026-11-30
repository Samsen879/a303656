from collections import Counter, defaultdict
for bound, total in ((9,64),(17,1024),(33,16384)):
    labels=[(3**c+5**d,c,d) for c in range(3,bound+1,2) for d in range(1,bound+1,2)]
    pairs=defaultdict(list)
    for t,c,d in labels:
        for s,e,f in labels:
            if t>s and c!=e and d!=f and (t-s)%16==0:
                pairs[(t-s)//4].append((c,d,e,f))
    counts=Counter(map(len,pairs.values()))
    assert counts=={1: total}
    print(bound, counts)
