from pathlib import Path
p = Path("gates_68_69_67_corrected.py")
exec(compile(p.read_text().split("B0,J =", 1)[0], str(p), "exec"))

Z = 19*2**61
C = F(693147,10**6)*2**67
c = F(99,100)*C
L,U = ln(Z)
l,u = ln(c)
aa,bb = F(297,250),F(86,125)
K = F()
BH = (F(3,Z)+F(168,isqrt(isqrt(isqrt(Z**7))))+(6016+10*U)/Z
      +(F(12,isqrt(isqrt(Z**3)))+(3+37/L)/Z)/Z)
T = 10**14
for A,b,j in ((F(167,500),F(28,9),57500),(F(49,100),F(16,7),52200)):
    H = j*j
    K += A*H**2+F(17,10)*T
    D = A/(F(9999,10000)*Z)
    x = D*H**2
    assert H<T and F(H*j)/b>35801 and 0<x<F(1,2)
    Dp = D/(1-x)
    low,high = ln(H)
    ql,qh = bb-aa*ln(b)[1],bb-aa*ln(b)[0]
    B = 9*aa/4
    al,au = B*low+F(3,2)*(ql-aa),B*high+F(3,2)*(qh-aa)
    assert al>4*B
    below = F()
    for k in range(1,33):
        d = 2*k-F(3,2)
        val = (x/(1-x))**k/k*((al if k%2 else au)/d-B/d**2)
        below += val if k%2 else -val
    full = b*pi1*root(F(2))*fourth(Dp**3)*(3*aa*ln(1/Dp)[1]/4+qh-3*aa*pi0/4)
    I = full-b*below/(H*j)+ln(1-x)[1]*b*(F(3,2)*aa*low+ql)/(H*j)
    BT = F(3,2)*aa*ln(T)[1]+qh
    assert I>b*(BT*ln(1+D*T*T)[1]+F(4,3)*(BT+aa))/(T*isqrt(T))
    BH += F(4,5)*F(15,37)*F(Z,Z-1)*F(10001,10000)/L*I

assert F(1001,1000)*Z+K+230*u2<C/2
infl = K/((Z-1)*L)
cs = root(F(301,500)*U/(1-2*infl),10**6)
A0 = 1/(1-F(291803558458345998,10**24))
scale = (10**18+1)*F(137,20)*(cs/(F(8,225)*A0))**2
G0 = F(891,500)*(2*u+1/(4*l))
Sm = F(89,50)*(L-1/(2*L))*(1-F(3,isqrt(Z)))
EH = F(50,9)*(5*G0/37-2*Sm/15)/c+F(125,444)*G0/c**2
U0 = (root(BH)+root(EH))**2

assert 5**28 <= Z < 5**29
k,L3,L5 = 29,F(9,10)*c,F(3,5)*c
orphan = G0*(F(5,4*5**(2*k))/(1-F(1,25))
         + F(1,5**k)/((1-F(1,5))*L3)
         + F(2,5**k)/L5*(F(k)/(1-F(1,5))+F(1,5)/(1-F(1,5))**2))

cc = [F(n,10**12) for n in
      (396850262993,731004434554,870727470986,936480372935,10**12)]
ga = [y-x for x,y in zip(cc,cc[1:])]
def omega(u,v,r):
    T = 2**min(u,2)*(F(1,16)-(0 if r is None else F(1,96*5**r)))
    ans = cc[0]*(1+T)
    for j,g in zip(range(2,6),ga):
        e0 = max(0,j-2-min(u,v)) if u else j-1 if not v else max(1,j-2)
        e1 = max(0,j-2-min(max(u,2),v))
        ans += g*(F(1,2**e0)+T/2**e1)
    return ans

theta,odd = omega(0,0,0),omega(0,3,None)
assert theta == F(502294012804831,768000000000000)
assert odd == F(22997825840451,32000000000000)
out = [up(scale*x) for x in (
    BH,U0,theta*U0,(F(5,4)-cc[0])*EH,
    26*(1+2*u)/c,F(5,8)*G0/L5,orphan)]
assert out == [714049643,730476211,477752379,79686,3553510,250991,1]
room = 773686264-239018328-sum(out[i] for i in (2,4,5,6))
R = 49076240
assert (root(F(R))+root(F(out[3])))**2 < room == 53111055
assert (odd-theta)*out[0]+(F(5,4)-odd)*5477880 < R
print('PASS: exact conditional 5-adic tower invoices; s=67 remains open')
