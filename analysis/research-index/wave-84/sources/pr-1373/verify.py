x,u,v,y,z,w = 9,1,3,25,5,5
g,s = x-u,y-z
den = 2*z*s
F0 = (g*z*(x+u)+2*z*z*s, 4*g*w*w)
F1 = (F0[0]+2*z*s*s, F0[1])
h = (x*x+y*y, u*u+z*z, v*v+w*w)
N = lambda a: a[0]**2+a[1]**2
assert N(F1)-N(F0) == den**2*(h[0]-h[1])
assert all(a%den == 0 for row in (F0,F1) for a in row)
assert h[0]+N(F0)//den**2 == h[1]+N(F1)//den**2 == 771
assert h[0] < 771 <= 2*h[0]
assert (771-h[2])//11 == 67 and (771-h[2])%121 != 0

