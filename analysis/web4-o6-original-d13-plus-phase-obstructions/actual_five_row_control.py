"""A standalone actual D=13 five-row control in new plus family PC19.
Uses standard library only; reconstructs all integers, both norms, 49 valuations, and 42 inert cells.
This is NOT a seven-row witness."""
from functools import cache
from math import isqrt,prod,gcd
from hashlib import sha256
from pathlib import Path
import json
def ds(n):return sorted({d for k in range(1,isqrt(n)+1) if n%k==0 for d in (k,n//k)})
@cache
def phi(n):
    z=3**n-1
    for k in ds(n)[:-1]:
        z,r=divmod(z,phi(k));assert not r
    return z
def aur(n,sgn):return gcd(phi(n),3**(n//6)+1+sgn*3**((n//6+1)//2))
J=(3,12,18,19,24,27,38,51,72,76,108,136,152,153,171,342,408,513,612,646,684,969,1368,1836,2052,2907,3672,7752,8721,23256)
G=((918,1),(1026,-1),(5814,-1),(17442,1))
a1=2*3**21088*956353*18445783*prod(phi(j) for j in J)*prod(aur(j,s) for j,s in G)
B,C=3**92378,3**22610
A,S=(B-C)//2,(B+C)//2
base,r=divmod(a1,3**21088);assert not r
unit,r=divmod(A//C,8*base);assert not r
# Seven genuine factor moves; exact divisibility is checked below.
q=(7,6481,18445783,4349149304936704271517727,42433591867081431926031613,
   199074648141057970204443604111682073185557994834196919685635859713699548960997,
   601154917752558535138378005909803659189399191080542219915786005165095301758856666781498829829947577445012659581133255837212316264198971281)
a,r=divmod(1898*unit*3**1840*prod(q[1:5]),q[0]*q[5]*q[6]);assert not r
d=22179787385620837360478872801*prod(phi(j) for j in (304,912,2448,2736,8208,139536))
s,r=divmod(A,a);assert not r
t,r=divmod(S,d);assert not r
x,r=divmod(3*s+2*t-13*(3*a+2*d),26);assert not r
y,r=divmod(-2*s+3*t-13*(-2*a+3*d),26);assert not r
U,r=divmod(169*(a*a+d*d)+s*s+t*t,26);assert not r
assert U==B+2*(x*x+y*y)
assert B<U<=isqrt(2*B*B+25)
n,H=25+U*U,25+B*B
assert H<n<=2*H and (U%64,U%3)==(27,2)
def mul(v,w):return v[0]*w[0]-v[1]*w[1],v[0]*w[1]+v[1]*w[0]
coords=[]
for target,pair in ((B,((x,y),(x+3*a+2*d,y-2*a+3*d))),
                    (C,((x+3*a,y-2*a),(x+2*d,y+3*d)))):
    v,w=mul(*pair);coords.append((2*v,2*w))
    assert (2*v)**2+(2*w)**2==U*U-target*target
F=(73,1181,29,5501,53,956353,5301533)
E=(20748,45220,13260,184756,15708,20020,12540)
I=(7,11,19,23,31,101399)
values=[U*U-3**ee for ee in E];assert min(values)>0
assert all(z%p for p in I for z in values)
matrix=[]
for z in values:
    row=[]
    for p in F:
        e,q=0,z
        while q%p==0:q//=p;e+=1
        row.append(e)
    matrix.append(row)
complete=[p for j,p in enumerate(F,1) if all(matrix[i-1][j-1]==((i&j).bit_count()%2) for i in range(1,8))]
assert complete==[73,1181,29,5501,53]
assert U%2**32==135721435
assert 10**18*n//H==1291993412212175633
rec={'status':'ACTUAL_D13_FIVE_ROW_CONTROL_NOT_SEVEN',
     'a_formula':'1898 * ((A/C)/(8*(a2208/3^21088))) * 3^1840 * (q1*q2*q3*q4)/(q0*q5*q6)',
     'plus_formula':'22179787385620837360478872801 * Phi304 Phi912 Phi2448 Phi2736 Phi8208 Phi139536',
     'heads':[27,2],'ordinary_height':True,'both_original_Gaussian_norms':True,'all42_inert':True,
     'complete_rows':complete,'actual_valuation_matrix':matrix,
     'U_mod_2_32':U%2**32,'floor_1e18_n_over_H':10**18*n//H,
     'a_hex_sha256':sha256(format(a,'x').encode()).hexdigest(),
     'U_hex_sha256':sha256(format(U,'x').encode()).hexdigest(),
     'n_hex_sha256':sha256(format(n,'x').encode()).hexdigest()}
Path(__file__).with_suffix('.json').write_text(json.dumps(rec,indent=2)+'\n')
print(json.dumps(rec,indent=2))
