from pathlib import Path
from hashlib import sha256
from math import gcd
here=Path(__file__).resolve().parent
raw=(here/'parent_check.py').read_bytes()
assert sha256(raw).hexdigest()=='eb9d10bc82cf96eecbdf0fff41380720e0e966cd3aed1262a5a949c4a4becf2f'
base={}
exec(compile(raw,'<pinned antecedent check>','exec'),base)
F, L, N0, mul, power, gamma, jac, value, primitive_word = [base[k] for k in ('F','L','N0','mul','power','gamma','jac','value','primitive_word')]
K=7064378102871885559206030166862370963245963058361726710758542303457502292611
C=F(0,1)
assert C==16*5**5*41*K and gcd(K,410)==1
eps=(3,1)
m=20*41**2
assert power(eps,L,m,10)==(1,0)
def word(t,m):
    x,y=mul(power((gamma[0],5*gamma[1]),10,m,10),
            power(eps,N0+L*t,m,10),m,10)
    P,Q=mul((x,y),(x,y),m,10)
    J4=(P**4+100*P*P*Q*Q+500*Q**4)%m
    assert power((x,y),10,m,10)[0] == P*J4%m
    return P,J4
P,J4=word(0,m)
d1=J4//41
assert J4%(41**2)==41*35 and d1%4==1 and d1%5==1
assert jac(d1,41)==-1 and jac(41,K)==1
assert primitive_word(18)==(1,)*5
assert value(N0+L*18,41**3)==31*41**2 and jac(31,41)==1
assert jac(word(18,K)[1],K)==1
assert K*(1+K.bit_length())<2**260
print('PASS decic t=18, old five positive, 41 local square, true inert-prime certificate')
