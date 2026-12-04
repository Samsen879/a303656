def check(ok):
    if not ok: raise ArithmeticError("certificate failed")
S={"o":((32,452),),"ee":((34,754),(274,15874)),"eo":((112,5812),(52,2032))}
def cycle(m,x,y):
    a,b=x%m,y%m
    origin=(a,b)
    out=[]
    while True:
        out.append(a)
        a,b=b,(62*b-a-1080)%m
        if (a,b)==origin: return out
def power_tail(m,a):
    x=pow(3,a,m)
    out=[]
    while x not in out:
        out.append(x)
        x=81*x%m
    return out
check(cycle(275,32,452)==[32,177,237,237,177])
check(cycle(61,32,452)==[32,25,11,4,11,25])
check(power_tail(275,11)==[47,232,92,27,262])
check(power_tail(61,11)==[3,60,41,27,52])
data=(("o",275,5,{4}),("o",61,30,{1,7,21,27}),("ee",275,5,{2,4}),
      ("ee",61,30,{0,2,6,10,18,20,26}),("ee",16,4,{2}),("eo",275,5,{2,3}),
      ("eo",63,6,{2,4}),("eo",16,4,{2}),("eo",41,20,{0,2,6,8,12,16}))
for key,m,q,mask in data:
    check(pow(5,3,m)==pow(5,3+q,m))
    s={r for row in S[key] for r in cycle(m,*row)}
    p=power_tail(m,10 if key=="ee" else 11)
    r={b for b in range(q) if (q%2 or b%2==(key=="o"))
       and any((x+pow(5,b+3*q,m))%m in s for x in p)}
    check(r==mask)
for key,want in (("o",[]),("ee",[2]),("eo",[2,22])):
    r=[b for b in range(60) if b%2==(key=="o")
       and all(b%q in mask for k,_,q,mask in data if k==key)]
    check(r==want)
for residues,n in (({2},7202),({2,22},7162)):
    check(next(b for b in range(7155,7210) if b%60 in residues)==n)
print("odd b excluded; even-a mask [2], odd-a mask [2, 22] modulo 60")
