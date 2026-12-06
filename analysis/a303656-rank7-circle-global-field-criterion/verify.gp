must(b)=if(!b,error("check failed"));
rootK(P,u)={
  my(L=nffactor(P,x^2-u)[,1]);
  for(j=1,#L,if(poldegree(L[j])==1,return(-polcoef(L[j],0))));
  return([]);
};

a=3^540-3^113+7986363;
g=y^27-y^20+a; t0=5^5; D=441*39929;
f(t)=t^54-t^40+a;

gate(s)={
  my(b=Mod(y,g),B=b+t0^2-s^2,z);
  if(!issquare(f(t0+s)*f(t0-s)),return(0));
  z=rootK(g,B^2-4*b*t0^2);
  if(z==[],return(0));
  return(rootK(g,(B+z)/2)!=[] || rootK(g,(B-z)/2)!=[]);
};

must(apply(poldegree,factormod(g,2)[,1])==[8,19]~);
must(apply(poldegree,factormod(g,5)[,1])==[10,17]~);
must(a%9==6 && a>1 && f(t0)%D==0);
s=101871; R=f(t0+s)*f(t0-s); q=sqrtint(R);
must(q^2<R && R<(q+1)^2 && !gate(s));
for(i=1,3,p=[3,7,11][i];must(valuation(s,p)>valuation(f(t0),p)));
must(gcd(f(t0)/D,3*7*11)==1);

must(issquare((1^2+2)^2) && rootK(y^2+2,-3)==[]);
must(rootK(y^2+2,-18)!=[]);
u=(x^2-1+6*x)/(1+x^2); v=(x^2-1-6*x)/(1+x^2);
must(u^2+v^2==2+(8*x/(1+x^2))^2);
print("degree 27; 101871 resultant strictly between squares; both controls pass");
