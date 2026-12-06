from itertools import product

grid = {(x, y) for x in range(7) for y in range(7-x)}
for k in (2, 3):
    slopes = [(0, 0, 0)] if k == 2 else [
        (s, t, (-s-t) % 3) for s, t in product(range(3), repeat=2)
    ]
    for width in (2, 3):
        nodes = list(product(range(3), range(width)))
        assert set(nodes) <= grid
        words = [
            tuple((a[x] + b[x]*y) % 3 for x, y in nodes)
            for a in product(range(3), repeat=3) for b in slopes
        ]
        assert len(set(words)) == (27 if k == 2 else 243)
        distance = min(sum(v != 0 for v in word)
                       for word in words if any(word))
        assert distance == width
        print(3**k, len(nodes), distance)
