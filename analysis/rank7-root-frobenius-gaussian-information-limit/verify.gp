must(b)=if(!b,error("check failed"));
a=3^540-3^113+7986363; t=5^10;
g=x^27-x^20+a; f=subst(g,x,x^2);
c=subst(g,x,t)/(441*39929);
b=27^27*a^7-7^7*20^20;
must(type(c)=="t_INT" && #binary(c)==832);
must([a%9,a%8,b%3,b%8]==[6,1,2,3]);

m2=factormod(g,2); m5=factormod(g,5);
must(apply(poldegree,m2[,1])==[8,19]~ && m2[,2]==[1,1]~);
must(apply(poldegree,m5[,1])==[10,17]~ && m5[,2]==[1,1]~);

dg=poldisc(g); df=poldisc(f);
must(dg==-a^19*b && df==-4^27*a*dg^2);
must(gcd(c,2*a*b*5)==1);
must([kronecker(dg,c),kronecker(df,c),kronecker(b,c)]==[-1,1,-1]);

must(apply(poldegree,factormod(g,19)[,1])==[1,3,5,18]~);
must(apply(poldegree,factormod(f,19)[,1])==[1,1,5,5,6,36]~);
must(subst(f,x,6)%19==0 && c%19==18);
print("literal Jacobi signs G,F,B = ",[
  kronecker(dg,c),kronecker(df,c),kronecker(b,c)
]);
