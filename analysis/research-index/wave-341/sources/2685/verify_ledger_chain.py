# Reconcile the released exact fixed-U all-depth ledger, not the faster mask counts.
remaining=1125170414385
rows=[
 (2665,(769,35),7981288411,1117189125974),
 (2669,(289,31),42474815142,1074714310832),
 (2674,(769,30),48331135373,1026383175459),
 (2677,(769,29),111738037746,914645137713),
 (2681,(193,30),192573280318,722071857395),
 (None,(17,31),722071857395,0),
]
assert len({pair for _,pair,_,_ in rows})==6
for pr,pair,delta,expect in rows:
    remaining-=delta
    assert remaining==expect
    print(pr,pair,remaining)
assert remaining==0
