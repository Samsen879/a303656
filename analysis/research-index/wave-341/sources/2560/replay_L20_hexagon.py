import sys
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path

case = sys.argv[3]
B,J,off,credit,after,tail,expected = {
    "jensen": (F(1967,1000),9,519331355844550462,
       (1942791888457829,543083185592546,218493974714936,
        105988459991430,57913787478544,34421305599179,
        21792057566820,14494868925998,7867709510672),
       516384508606712508,548462800278157636,
       ("88388264433034377","88356146710395346")),
    "hex": (F(909,500),10,503610246420658671,
       (1821601498950550,515150477191262,209245445647311,
        102264013607345,56203535334955,33556117128477,
        21320179791996,14221484168950,9837217874479,166429685062),
       500826680021278284,532904971692723412,
       ("87370130660349871","87338012937710840")),
}[case]
assert (B/F(17,50))**2*(J+1)**4 >= (J+2)*27225
assert off-sum(credit) == after
assert after+2801378708131500+6874886269932490+22402026693381137+1 == tail
assert F(3,2)*(1-F(4,36)*(F(16,3)-2+F(1,5))) == F(41,45)

guard = {
    "jensen": """assert ln(F(3))[1]<F(1099,1000) and ln(F(5))[1]<F(161,100)
    M=B-(F(1099,1000)+F(161,100))/330
    assert M>0 and M*M>F(17,20)**2*3*F(1099,1000)*F(161,100)""",
    "hex": """U,V=F(1098613,10**6),F(1609439,10**6)
    assert 1<ln(F(3))[0] and 1<ln(F(5))[0]
    assert ln(F(3))[1]<U and ln(F(5))[1]<V
    M=B-(U+V)**2/(2*H)
    assert M>0 and M*M>F(41,30)**2*U*V""",
}[case]

p = Path(sys.argv[1]).resolve()/"a303656-stage-L20-ranked/replay_L20_order_gap.py"
data = p.read_bytes()
assert sha256(data).hexdigest() == (
    "e58fccf2b3bbd8a72eb395cf5f40a0c9caa2232466d80b3c9b183d9344cd3cce")
s = data.decode()

def swap(s, old, new):
    assert s.count(old) == 1, old
    return s.replace(old,new,1)

btext = f"F({B.numerator},{B.denominator})"
s = swap(s,"F(391,100)",btext)
s = swap(s,"for j in range(1, 7):",f"for j in range(1, {J+1}):")
key = 's = swap(s, "assert off == 673005679032534044",'
patch = (
    f's = swap(s, "F(391,100)", {btext!r})\n'
    f's = swap(s, "assert F(6,5)**2*6*ln(F(3))[1]*ln(F(5))[1] < B*B", {guard!r})\n'
    f's = swap(s,"673005679032534044","{off}")\n')
s = swap(s,key,patch+key)
assert s.count("assert off == 673005679032534044") == 2
s = s.replace("assert off == 673005679032534044",f"assert off == {off}")
s = swap(s,
    "credit==(3259297520620827,809519097836023,298571636155793,\n"
    "    136046827323858,70984540073649,2862288035136)",
    f"credit=={credit!r}")
for old,new in (("4577281910045286",sum(credit)),
                ("668428397122488758",after),
                ("700506688793933886",tail)):
    s = swap(s,old,str(new))
s = swap(s,"98229878242348456,98197760519709425",",".join(expected))
exec(compile(s,"<new order capacities>","exec"),{"__name__":"audit"})
