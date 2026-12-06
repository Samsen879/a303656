"""Cross-check exact finite windows directly on the 5-adic discriminant."""
from fractions import Fraction as F
from runpy import run_path
q=run_path('h91_five_adic_R_pruning.py')
orig=run_path('h91_first_joint_odd_veto.py')
for t in (0,1,2,43494):
    z=orig['pell'](orig['E']+t*orig['S'],5**12)[1]
    assert z%25==8
    for lo in (0,1,37,235):
        for N in (1,24,25,26,124,125,126,624,625,626,2711):
            brute=0
            for j in range(lo,lo+N):
                v=q['square_rhs'](z,2+8*j)
                e=0
                while v%5==0:
                    v//=5
                    e+=1
                assert e<12
                brute+=int(e%2==0 and v%5 in (1,4))
            L,U,K=q['interval_count'](z,lo,lo+N-1)
            assert L<=brute<=U and U-L<=2
            assert abs((N-brute)-F(23*N,150))<=7+4*(K//2)
print('PASS: 176 finite windows at four fixed-orbit modular coordinates')
