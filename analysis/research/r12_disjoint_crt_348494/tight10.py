"""Install the independently counted exact block survival for phase (1,0)."""
from inspect import getsource
import packed61 as P

def with_q5(old,survival,supports):
    src=getsource(P.improved)
    tag='        sign=F(signs[c,d],5*203**2)'
    assert src.count(tag)==1
    env=dict(vars(P),survival=survival)
    exec(src.replace(tag,'        for row in cbeta:\n            row[1]=survival\n'+tag),env)
    return dict(env['improved'](old,P.REFINED[:4]+supports,keys=[(1,0)],supports=supports))

def phase_scores():
    import joint62 as J
    return J.scores_for((1,0),J.M.branches(1,0))
