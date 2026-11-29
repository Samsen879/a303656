"""Exact finite gate for any H91 ordinary ratio strictly below35/13.
Conclusion: x=2t+1,28224|t,inner even halves exactly t+A16,no odd inner
sources,and U=43. This does not assert an actual t realizes the gate.
"""
T=(1,2,3,4,5,7,13,14,17)
A=(0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29)
sq={r*r%64 for r in range(64)};N64={(a+b)%64 for a in sq for b in sq}
patterns={tuple(i for i in range(30) if (p+i)%64 in N64 and (p+i)%9 not in(3,6)) for p in range(576)}
bad=set();checked=0;max_even=0
for R in patterns:
    max_even=max(max_even,len(R));E=[sum(1<<(r+s) for s in T) for r in R]
    im=[0]*(1<<len(R))
    for mask in range(1,1<<len(R)):
        bit=mask&-mask;i=bit.bit_length()-1;im[mask]=im[mask^bit]|E[i];checked+=1
        if 13*im[mask].bit_count()<35*mask.bit_count():
            bad.add(tuple(r for j,r in enumerate(R) if mask>>j&1))
assert max_even==16 and bad=={A}
assert [p for p in range(576) if all((p+a)%64 in N64 and (p+a)%9 not in(3,6) for a in A)]==[0]
assert [p for p in range(49) if all((p+a)%7 or (p+a)%49==0 for a in A)]==[0]
Y={a+s for a in A for s in T};holes=sorted(set(range(1,47))-Y)
assert len(Y)==43 and holes==[41,44,45]
# Odd-source model has span<=14 in its1mod4 progression and expands>=7/2.
for p in range(9):
    R=[4*i+1 for i in range(15) if (4*(p+i)+1)%9 not in(3,6)]
    E=[sum(1<<(r+2*s) for s in T) for r in R];im=[0]*(1<<len(R))
    for mask in range(1,1<<len(R)):
        bit=mask&-mask;i=bit.bit_length()-1;im[mask]=im[mask^bit]|E[i]
        assert 2*im[mask].bit_count()>=7*mask.bit_count()
# EvenA16 has deficit only1 relative13U>=35B. One odd source repairs it.
assert 13*43-35*16==-1
for n in range(1,16):assert 13*(43+(7*n+1)//2)>=35*(16+n)
negative_even=sorted({h-s for h in holes for s in T})
negative_odd=list(range(-31,90,4))
print('PASS',len(patterns),'masks',checked,'all nonempty even subsets')
print('ONLY possible improvingH91 core:',A,'halfholes',holes,'required t divisible28224')
print('EXACT GATE positive norms t+A; negative norms t+d for d in',negative_even)
print('plus negative norms2t+d for d in',negative_odd)
print('All listed conditions together are sufficient; their realization is unresolved.')
