from pathlib import Path

src=Path("p18.py").read_text().split("\nrows=[",1)[0]
begin="for s,y,want in ["
end="]:\n    D=jet"
i=src.index(begin)+len(begin)
j=src.index(end,i)
src=src[:i]+"""
    (5,7,((6,one),(10,a),(4,b))),
    (9,8,((2,one),(1,a),(7,b))),
"""+src[j:]
exec(compile(src,"<p18 s=5,9>","exec"))

packets={
  5:[
    (6,(31723315597134,170440787,38590163,6235496,195970275165)),
    (6,(30498167785730,170440787,40361724,6235496,57572386723)),
    (0,(26602651410320,170528633,32704481,6235496,185507435899)),
  ],
  9:[
    (2,(3467110994783,349958268,73081356,12792200,45572047889)),
    (2,(23928436815268,349958268,74852917,12792200,121961758209)),
    (0,(24925729715795,350090037,64252833,12792200,74464436238)),
  ],
  0:[
    (3,(15615504993392,389286931,72695256,14234982,196149459346)),
    (3,(16983670924326,389286931,74466817,14234982,251103281566)),
  ],
  3:[
    (2,(8079514328376,97419795,23004021,3540727,80597297280)),
    (0,(21024514284891,97419795,30090265,3540727,74692684467)),
  ],
}
for s,items in packets.items():
    v0,v1=items[0][1],items[1][1]
    assert all((x-y)%p**6==0 for x,y in zip(v0,v1))
    assert any((x-y)%p**7 for x,y in zip(v0,v1))
    if s in (5,9):
        assert any((x-y)%p**5 for x,y in zip(v0,items[2][1]))
    for c,v in items:
        assert all((x-y)%p**4==0 for x,y in zip(v,A[s]))
        _,x,ff=out(v,True)
        assert [(i,r) for i,r in enumerate(ff) if r]==(
            [(28,c*p**17)] if c else [])
        cols=[tuple((a-b)%m//p**17 for a,b in
                    zip(original(x[:i]+(x[i]+p**17,)+x[i+1:],m),ff))
              for i in range(32)]
        Frame=N["r"].Frame
        assert Frame(list(zip(*cols)),32).rank==27
        assert Frame(list(zip(*cols,[r//p**17 for r in ff])),33).rank==27+bool(c)
        print("raw",s,c,sha256(repr(x).encode()).hexdigest())
