rows = ((128205,0,(11,37)),(258300,2,(25,41)),(41328,3,(41,)),
        (37296,3,(37,)),(55473,0,(41,11)),(168100,2,(41,25)),
        (242064,3,(41,)),(210125,0,(41,25)),(52500,2,(25,)),
        (61875,0,(5,11)))
old = ((142065,0,(11,41)),(233100,2,(25,37)),(149184,5,(37,)))
def select(h,b,axes):
    return {m for m in range(1,h+1) if h%m==0 and m%2**b==0
            and all((h//a)%m for a in axes)}
sets=[select(*row) for row in rows]
all_orders=set.union(*sets)
assert sum(map(len,sets))==len(all_orders)==71
assert not (all_orders & set.union(*(select(*row) for row in old)))
assert all(630432%m for m in all_orders)
print('exact packed sets',*[len(s) for s in sets], 'union',len(all_orders))
