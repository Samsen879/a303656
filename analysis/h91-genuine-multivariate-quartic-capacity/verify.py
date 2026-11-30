from runpy import run_path

A = {0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29}
D = {24,27,28,30,31,32,34,36,37,38,39,40,41,42,43,44}
S = {j*j for j in range(6)}
P, Q = {1,5,9,13}, {2,10,18,26}
assert P <= A and Q <= A and not P & Q
starts = [q for q in range(5) if {q+a for a in S} <= A]
assert starts == [0,1,4] and {q+36 for q in starts} <= D

p, N, b = 4259, 28224, 857538
assert (2*(N*b)**2+73) % (p*p) == p*4017
assert S <= A and 36 in D

# 与 #213 冻结的 verify_nine.py 同目录运行。
s = run_path("verify_nine.py")
assert set(s["D"]) == D
assert set(s["coordinates"](1,0))-{0,5,17,18,26,29} == {1,13,16}
print("six-term starts", starts, "e73", p*4017)
