p, alpha, rt = 1009, 303, 439
A = (0,1,681,545,869,391,607,689,126,884,900,981,991,686,169,759,557,911)
inv = lambda x: pow(x % p, -1, p)
assert rt*rt % p == 2
pairs = [(1,14,4*rt,2*rt), (3,7,4*rt,2), (8,12,2,4*rt)]
out = []
for scale in (1,11):
    x = [scale*a % p for a in A]
    for sign in (1,-1):
        w = sign*16*alpha*scale % p
        forced = (scale if sign == 1 else -2*scale) % p
        points = []
        for i,j,g,k in pairs:
            if sign == -1:
                g,k = k,g
            d = (x[j]-x[i]) % p
            assert 4*alpha*d*(k*k-g*g) % p == w
            X = d*g*g*inv(k*k-g*g) % p
            Y = (X+d) % p
            z = (X-x[i]) % p
            r,s = X*inv(2*d*g) % p, -Y*inv(2*d*k) % p
            assert (r*r*w % p,s*s*w % p) == (alpha*X % p,alpha*Y % p)
            assert 2*(g*r+k*s) % p == p-1
            assert (g*r*inv(X)+k*s*inv(Y)) % p == 0
            assert -(g*r*inv(X)**2+k*s*inv(Y)**2)*inv(4) % p == -inv(8*X*Y) % p
            assert z != forced and (-z) % p not in x
            flips = sum(pow(a*(v+z)*inv(w) % p, (p-1)//2,p) == p-1
                        for v in x for a in (303,606))
            assert flips > 0
            points.append(z)
        assert len(set(points)) == 3
        out.append((w,points))
assert out == [(812,[784,876,430]), (197,[55,917,471]),
               (860,[552,555,694]), (149,[605,1006,136])]
print(out)
