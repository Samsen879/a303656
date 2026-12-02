from math import isqrt,prod
LIMIT=10_000_000
flag=bytearray(b'\1')*(LIMIT+1)
flag[:2]=b'\0\0'
for p in range(2,isqrt(LIMIT)+1):
    if flag[p]: flag[p*p:LIMIT+1:p]=b'\0'*((LIMIT-p*p)//p+1)
c=(20748,45220,13260,184756,15708,20020,12540)
ps=(73,1181,29,5501,53,956353,5301533)
M0=prod(p*p for p in ps)
assert M0==13658906357357685654327592075312307103806111640361
def allowed(u,p):
    return all((u-a)%p and (u+a)%p for a in (pow(3,z//2,p) for z in c))
k=8732953510580026147810689787569370037240378698023
M=2*M0
bands=[0]*10
moduli=[]
for p in range(3,LIMIT,4):
    if not flag[p]: continue
    bands[p//1_000_000]+=1
    moduli.append(p)
    if p>101399: continue
    b2=pow(3,c[3]//2,p)
    s=next(s for s in range(15) if allowed((b2+2*s*s)%p,p))
    k+=M*((s-k)*pow(M,-1,p)%p)
    M*=p
assert (M.bit_length(),k.bit_length(),k>>(k.bit_length()-64),k%2**64)==(73201,73200,11018518487015651349,17396238690116892453)
assert bands==[39322,35194,34016,33111,32676,32197,31871,31630,31371,31010]
b=3**46189
U=b*b+2*k*k
H,n=25+b**4,25+U*U
assert k<b//20 and H<n<2*H and n.bit_length()==292832
assert n-H==(2*k*b)**2+(2*k*k)**2
assert U%64==27
assert [(U*U-pow(3,z,64))%64 for z in c]==[40,8,40,8,40,8,40]
for i,p in enumerate(ps,1):
    for j,z in enumerate(c,1):
        a=(U*U-pow(3,z,p*p))%(p*p)
        assert a and (a%p==0)==bool((i&j).bit_count()%2)
assert len(moduli)==332398
for p in moduli:
    assert allowed(U%p,p),p
print('332398 actual inert-prime controls, ordinary witness, valuation matrix pass')
