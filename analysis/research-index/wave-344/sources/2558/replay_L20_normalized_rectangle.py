import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

B, A = F(251,125), F(17,50)
a, b = F(1099,1000), F(161,100)
for capacity, error in ((B,F(3)), (F(1967,1000),F(1,2))):
    rem = capacity-error*(a+b)/165
    assert rem > 0 and rem**2 > F(17,20)**2*3*a*b
assert (B/A)**2*10**4 >= 11*27225
assert 1-(F(4,3)-1+F(1,5)) == F(7,15)

path = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_L20_order_gap.py"
data = path.read_bytes()
assert sha256(data).hexdigest() == (
    "e58fccf2b3bbd8a72eb395cf5f40a0c9caa2232466d80b3c9b183d9344cd3cce")
s = data.decode()

def swap(text, old, new):
    assert text.count(old) == 1, old
    return text.replace(old,new,1)

s = swap(s, "F(391,100)", "F(251,125)")
s = swap(s, "for j in range(1, 7):", "for j in range(1, 10):")
key = 's = swap(s, "assert off == 673005679032534044",'
patch = r'''s = swap(s, "F(391,100)", "F(251,125)")
s = swap(s, "assert F(6,5)**2*6*ln(F(3))[1]*ln(F(5))[1] < B*B",
"""assert ln(F(3))[1] < F(1099,1000) and ln(F(5))[1] < F(161,100)
    R = B-3*(F(1099,1000)+F(161,100))/165
    assert R>0 and R*R>F(17,20)**2*3*F(1099,1000)*F(161,100)""")
s = swap(s,"673005679032534044","523512576950895598")
'''
s = swap(s,key,patch+key)
assert s.count("assert off == 673005679032534044") == 2
s = s.replace("assert off == 673005679032534044",
              "assert off == 523512576950895598")
s = swap(s,
    "credit==(3259297520620827,809519097836023,298571636155793,\n"
    "    136046827323858,70984540073649,2862288035136)",
    """credit==(1975540357144825,550520886056423,220926951419535,
    106959007076935,58356207463609,34643846482245,
    21912888589236,14564622360927,6325239193848)""")
for old,new in (
    ("4577281910045286","2989750005787583"),
    ("668428397122488758","520522826945108015"),
    ("700506688793933886","552601118616553143"),
    ("98229878242348456,98197760519709425",
     "88658691721169033,88626573998530002"),
):
    s = swap(s,old,new)
exec(compile(s,"<normalized rectangle replay>","exec"),{"__name__":"audit"})
