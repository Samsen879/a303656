# Literal independent common-grid controls (no CRT convolution in the counts).
for c,d,z1,z2,expected in ((1,0,0,0,(3703,2093,23)), (0,0,206,5,None)):
    X1=[pow(3,c+2*x,547) for x in range(161)]
    X2=[pow(3,c+2*x,967) for x in range(161)]
    Y1=[pow(5,d+18*y,547) for y in range(2093)]
    Y2=[pow(5,d+18*y,967) for y in range(2093)]
    m1=m2=both=0
    for a,b in zip(X1,X2):
        for u,v in zip(Y1,Y2):
            h1,h2=(a+u)%547==z1,(b+v)%967==z2
            m1+=h1;m2+=h2;both+=h1 and h2
    assert (m1,m2,both)==expected if expected else m1+m2==2532 and both==0
print("literal common-grid replay passed")
