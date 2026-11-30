x, u, v, y, z, w = 9, 1, 9, 25, 5, 5
H, h1, h2 = x*x+y*y, u*u+z*z, v*v+w*w
T = y+z
rows = [(T*z*a, T*z*b) for a, b in [(x,y), (u,z), (v,w)]]
N0, N1, N2 = [a*a+b*b for a,b in rows]
R = -(T*z)**2
assert (N1-N0, N2-N0) == (R*(H-h1), R*(H-h2))
assert R < 0 and N0 == -R*H

# Restriction determinant: strict triangle, boundary, outside.
def discriminant(a,b,c):
    return (a*a-b*b-c*c)**2-4*b*b*c*c
assert [discriminant(a,1,1) for a in (1,2,3)] == [-3,0,45]
print(H,h1,h2,R,H+N0//R)
# 706 26 106 -22500 0

