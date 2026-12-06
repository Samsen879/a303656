from hashlib import sha256

d = 124886984013317879722942091957552664314968475245668489273114216888918528554656899355011818276602946376280616697887180395725447156606173982191752267237061348865154705901088575912436309035881247710157288528519555618133335557671877
g = 600836544

def D(n, t, two, mul, sub):
    a, b = two, t
    for bit in bin(n)[2:]:
        c = sub(mul(a,b), t)
        a,b = (c,sub(mul(b,b),two)) if bit=='1' else (sub(mul(a,a),two),c)
    return a

def mul(u,v):
    a,b = u
    c,e = v
    return a*c-49284*b*e, a*e+b*c-356*b*e

def sub(u,v):
    return u[0]-v[0], u[1]-v[1]

tH = -D(576,38,2,int.__mul__,int.__sub__)
a,b = sub(D(2431,(0,1),(2,0),mul,sub),
          (D(221,tH,2,int.__mul__,int.__sub__),0))
C = abs(a*a-356*a*b+49284*b*b)
s = hex(C)[2:]
assert C.bit_length() == 1335826
assert sha256(s.encode()).hexdigest() == (
    "0a9ba56cfaa6f0ba73fb1e7dce3dff54dc3fd1849b57ce8377c1c60daa647512")
print(d,g)
print(s)
