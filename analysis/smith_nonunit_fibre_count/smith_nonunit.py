from itertools import product

def smith_image(p, matrix, target, levels):
    """Return membership, log_p(image size), and Smith exponents."""
    r = len(levels)
    height = max(levels)
    mod = p**height
    A = [[v % mod for v in row] +
         [p**levels[i] % mod if j == i else 0 for j in range(r)]
         for i, row in enumerate(matrix)]
    b = [v % mod for v in target]

    def valuation(x):
        if not x:
            return height
        a = 0
        while x % p == 0:
            a += 1
            x //= p
        return a

    exponents = []
    for i in range(r):
        _, j, k = min((valuation(A[j][k]), j, k)
                      for j in range(i, r)
                      for k in range(i, len(A[0])))
        A[j], A[i] = A[i], A[j]
        b[j], b[i] = b[i], b[j]
        for row in A:
            row[k], row[i] = row[i], row[k]
        a = valuation(A[i][i])
        exponents.append(a)
        if not A[i][i]:
            continue
        d = p**a
        scale = pow(A[i][i] // d, -1, mod)
        A[i] = [v*scale % mod for v in A[i]]
        b[i] = b[i]*scale % mod
        for j in range(i+1, r):
            assert A[j][i] % d == 0
            t = A[j][i] // d
            A[j] = [(x-t*y) % mod for x,y in zip(A[j],A[i])]
            b[j] = (b[j]-t*b[i]) % mod
        for k in range(i+1, len(A[0])):
            assert A[i][k] % d == 0
            t = A[i][k] // d
            for row in A:
                row[k] = (row[k]-t*row[i]) % mod
    return (all(v % p**a == 0 for v,a in zip(b,exponents)),
            sum(levels)-sum(exponents), tuple(exponents))

def run(p):
    E = 3
    q = p**E

    def N(y):
        return y**p-y

    def original(y,x,t,mode="good"):
        if mode == "good":
            g = p*(y-t)+p*x+N(y)**3
        elif mode == "linear":
            g = p*(y-t)+p*x
        elif mode == "bad_box":
            g = p*(y-t)+p*x+N(y)
        else:
            assert mode == "bad_contraction"
            g = p*(y*y-t)+p*x+N(y)**3
        return g,p*x-p*p*t,y+x-p*p

    def fixed_point(t):
        y,z = 0,0
        for _ in range(2):
            assert N(y)**3 % p == 0
            y,z = (t-p*z-N(y)**3//p) % p**2,t % p
        assert (y-t+p*z+N(y)**3//p) % p**2 == 0
        assert (z-t) % p == 0
        return y,z

    def raw(t,mode):
        piv,full = set(),set()
        for y in range(q):
            for x in range(0,q,p):
                f = original(y,x,t,mode)
                if f[0] % q == f[1] % q == 0:
                    piv.add((y,x))
                    if f[2] % q == 0:
                        full.add((y,x))
        return piv,full

    for t in (0,1):
        y,z = fixed_point(t)
        x = p*z
        piv = {(y+p*p*i,x+p*p*j)
               for i,j in product(range(p),repeat=2)}
        target = original(y,x,t)[2]
        ok,logim,sigma = smith_image(p,[[p*p,p*p]],[target],[E])
        assert (ok,logim,sigma) == (t==0,1,(2,))
        pred = {a for a in piv if original(*a,t)[2] % q == 0}
        assert len(pred) == (p**(2-logim) if ok else 0)
        assert raw(t,"good") == raw(t,"linear") == (piv,pred)
        print("t",t,"pivot roots",len(piv),"full roots",len(pred))

    # Matched original points with the same residue mod p^2.
    assert tuple(v%q for v in original(p*p,0,0)) == (0,0,0)
    assert tuple(v%q for v in original(0,0,0)) == (0,0,q-p*p)
    cube = {3*p:1, 2*p+1:-3, p+2:3, 3:-1}
    assert cube[3*p] % p == 1
    assert all(sum(a*y**d for d,a in cube.items()) % q == 0
               for y in range(q))

    # The same original pivots at one higher precision.
    y_good,y_linear,x = 1-p-p*p,1-p,p
    assert all(v%p**4==0 for v in original(y_good,x,1)[:2])
    assert tuple(v%p**4 for v in original(y_linear,x,1)[:2]) == (p**3,0)
    assert all(v%p**4==0 for v in original(y_linear,x,1,"linear")[:2])
    print("depth-four nonlinear shift",y_good-y_linear)

    assert original(0,0,0,"bad_box")[0] % q == 0
    assert original(p*p,0,0,"bad_box")[0] % q == q-p*p
    _,bad = raw(0,"bad_box")
    assert bad == {(0,p*p)}
    loose,_ = raw(0,"bad_contraction")
    assert len(loose) == p**3

    toy = [y for y in range(q) if p*p*y % q == 0]
    toy_full = [y for y in toy if y*y % q == 0]
    assert len(toy) == p*p and len(toy_full) == p
    print("bad box full",len(bad),"bad contraction pivot",len(loose),
          "nonaffine tail",len(toy),len(toy_full))

for p in (3,5):
    print("p",p)
    run(p)
