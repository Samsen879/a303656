from itertools import product
for m, b0 in ((5,4),(25,7)):
    k=75//m
    for phase in (2,5,8):
        pts=[(a,b) for a,b in product((1,4,7),repeat=2) if (a+b)%9==phase]
        residues=[(13*(k*a+b-1))%9 for a,b in pts]
        assert sorted(residues)==[0,3,6]
        assert [b for (a,b),e in zip(pts,residues) if e==0]==[b0]
print("Both native blocks: one identity, two exact cube roots in each ninth phase.")
