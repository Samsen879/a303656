"""Recompute all 180 same-parent branches with only five domain replacements."""
import weighted as W

S = W.SELECTED | {1063, 1279, 1747}
REPLACE = {
    (1,0,(0,1,3,7)): ((0,1,3), -693579680,1090919361),
    (1,6,(0,1,3,4)): ((0,1,3), -1317511234,34907341458),
    (1,6,(0,1,4,6)): ((0,1,6), -1432528959,33029094747),
    (1,6,(1,2,7,8)): ((1,2,8), -4276036627,3769878711),
    (1,6,(1,3,4,6)): ((1,3,6), -1444919618,32676552491),
}

def margin(row):
    return row[3]-sum(row[4][p] for p in S)

def label(p,x):
    return (pow(3,1+2*x,p)+pow(5,6,p))%p

def main():
    assert W.SIX <= S and len(S)==48
    assert all(D and set(D)<set(E) for (_,_,E),(D,_,_) in REPLACE.items())
    assert (label(7,0),label(19,5))==(4,17)
    assert all(label(7,x)!=4 and label(19,x)!=17 for x in (1,2,7,8))
    G=W.columns()
    assert [G[p] for p in (1063,1279,1747)]==[
        (1063,531,59),(1279,639,71),(1747,873,97)]
    assert len(G.keys()-S)==32
    original=W.make_states()
    assert {r[:3]:margin(r) for r in original if margin(r)<=0}=={
        k:v[1] for k,v in REPLACE.items()}
    old=W.domains
    def choose(c,d):
        for E,cut in old(c,d):
            yield REPLACE.get((c,d,E),(E,))[0],cut
    W.domains=choose
    try:
        revised=W.make_states()
    finally:
        W.domains=old
    for a,b in zip(original,revised):
        if a[:3] in REPLACE:
            D,_,want=REPLACE[a[:3]]
            assert b[:3]==(*a[:2],D) and margin(b)==want
        else:
            assert a==b
    low=min((margin(r),*r[:3]) for r in revised)
    assert len(revised)==180 and low==(627193871,1,0,(1,5,7,8))
    print("PASS: 48 rows on one parent; 32 gaps; minimum branch",low)

if __name__=="__main__":
    main()
