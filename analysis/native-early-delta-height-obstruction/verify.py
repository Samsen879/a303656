E, U, W = 20186395111860173428050, 696150, 156026934144900
K = E-U*(127*103*131*151+1)//2
B, C = 2**18981, 2**21130
J, zeta = (E-K)//2, U//2

assert 0 < K < K+U < E and U+W < E and J > 3*zeta
assert 5**3 > 3**4 and 27**32 > 3*25**32
assert E//6-(E-K) > 100000
assert E//64-3*(E-K)//2-(U+W) > 100000
assert 3**100000 > 2000*(B*C)**2 and 3**zeta > 1000*B

x,u,v,y,z,w = 1,1,9,25,1,5
g,s,d = u*u-v*v+z*z-w*w, y+z, 2*z+w
Q = 2*(u*u-x*x-z*z-d*d)-g
F = [(g*z-4*z*s*d, g*d+s*Q+4*z*z*s+4*z*s*s),
     (g*z-4*z*s*s, g*d+s*Q+4*z*s*s),
     (g*z+4*z*s*s, g*d+s*Q+4*z*s*s)]
den = 4*z*s
assert all(a%den == b%den == 0 for a,b in F)
coords = [(a//den,b//den) for a,b in F]
assert coords == [(-8,21),(-27,20),(25,20)]
assert [h+a*a+b*b for h,(a,b) in zip((626,2,106),coords)] == [1131]*3
assert 626 < 1131 <= 1252

