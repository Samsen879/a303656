\\ PARI/GP
must(b)=if(!b,error("check failed"));
a=3^540-3^113+7986363; t=5^10; g=y^27-y^20+a;
d=441*39929; n=subst(g,y,t); c=n/d;
must(type(c)=="t_INT" && #binary(c)==832);
must(apply(poldegree,factormod(g,2)[,1])==[8,19]~);
must(apply(poldegree,factormod(g,5)[,1])==[10,17]~);
must(a>1 && gcd(n,subst(deriv(g),y,t))==1);
must(gcd(c,2*d)==1 && d==21^2*(100^2+173^2));

\\ Base-8 digits are the coefficients, in ascending order.
digitpoly(v)=sum(j=0,26,((v\8^j)%8)*y^j);
X=digitpoly(513794427461381121160503);
Y=digitpoly(2254133759375617868422420);
must(Mod(Mod(1,8)*(X^2+Y^2+y-t),Mod(1,8)*g)==0);

N(z)=z*conj(z);
drop(z,d)={
  my(h=gcd(z,d), w=z/(h*conj(d/h)));
  must(denominator(real(w))==1 && denominator(imag(w))==1);
  must(N(w)*N(d)==N(z));
  return(w);
};
q=z^3-2;
p=polresultant(q,z+I);
must(p==2-I && N(p)==5 && polresultant(q,1+z)==3);
must(N(drop(p^3,conj(p)^2))==5);
print("literal: degree 27; derivative gcd 1; both 2-adic places lift");
print("controls: norm 5; nonnorm 3; opposing Gaussian orientation cancels");
