from math import gcd

N = 3**540 + 5**270 + 7986363
S = sorted((3**(5+18*u)+5**(200+9*v),5+18*u,200+9*v)
           for u in range(30) for v in range(19))
assert len({w for w,_,_ in S})==len(S)==570
assert S[-1][0]<N<min(3**545+5**200,3**5+5**371)
R = [N-w for w,_,_ in S]
assert S[6][1:]==(113,200) and S[13][1:]==(239,200)
assert S[18][1:]==(23,209)
def val(n,p):
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e
assert all(val(R[i-1],7)==1 for i in range(1,18) if i not in (7,14))
assert val(R[17],67)==1
q=15723313745064646743067
assert R[13]%q==0 and q%4==3 and gcd(q,R[13]//q)==1
a=599897200366067856329526934199224695322220806134214082693321720455211399614784968069852428907134472952975626257745763245963297714
b=286669866991340395471136606258910668277187414441475385063186268622794227145581448166532975043313964296564389381268813176748259071
assert a*a+b*b==R[18] and gcd(a,b)==1
assert val(R[6],3)==val(R[6],7)==2
print('PASS: rank 14 is not a norm; original general phase minimum is 7 or 19')
