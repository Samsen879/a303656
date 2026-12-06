Q=103*131*151; P=127*Q; G=72*P^2; D=16*Q^2;
C=20186395111860173428050; U=696150; W=156026934144900;
s=(P+1)/2; K=C-U*s; e=C/U; j=K/U; w=W/U;
L=lcm([64,27,103,127,131,151]);
x=3^U; y=5^U;
check(t)={if(!t,error("check failed"))};
check(e==1+s*w && j==1+s*(w-1));
check(s==3*19*239*9497 && w-1==25*8965133);
check(prod(i=1,6,isprime([3,5,19,239,9497,8965133][i]))==1);

clock(A,z,n)=gcd(A,lift(Mod(z,A)^n)-1);
a=clock(x-1,y,w);
b=clock(y-x,x,w-1);
c=clock(x+y-1,x,j-1);
check(c==1 && Mod(x,b)^5==1 && Mod(y,a)^25854==1);
check([logint(a,2)+1,logint(b,2)+1,logint(x+y-1,2)+1]==[942,699,1616411]);

F(k)=G*D*((2+L*k)^2+179^2);
check(F(2^100)<2^512 && C>512);
m=[64,27,103,127,131,151];
check(vector(6,i,(F(0)/G)%m[i])==[16,2,0,73,0,0]);

raw(t,k)={
    my(u=Mod(x,t),v=Mod(y,t));
    gcd(t,lift(F(k)+u^e+v^e-u^(j+1)-v))
};
check([raw(a,0),raw(b,0)]==[104*P,8*P]);
check([raw(a,2741),raw(b,2741)]==[104*P,8*P*751]);

actual(k,m)={
    my(M=G*m,H=Mod(3,M)^C+Mod(5,M)^C,
       h1=Mod(3,M)^(K+U)+Mod(5,M)^U,
       h2=Mod(3,M)^K+Mod(5,M)^(U+W),
       u=lift(F(k)+H-h1),v=lift(F(k)+H-h2));
    check(u%G==0 && v%G==0);
    [u/G,v/G]
};
check(isprime(751) && 751%4==3 && Mod(x,751)==80 && Mod(y,751)==80);
check(actual(0,751)==[334,334]);
check(actual(2741,751^2)==[685*751,384*751]);
print([raw(a,0),raw(b,0),c,raw(a,2741),raw(b,2741)]);
