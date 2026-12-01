default(parisizemax, 2000000000);
C=(3^540+5^270-3^113-5^200+7986363)/(441*39929);
K=2^17;
IF=vector(K+1);
IF[K+1]=1/Mod(K!,C);
forstep(j=K,1,-1,IF[j]=j*IF[j+1]);

sh(f,a,d,h)={
  my(n=#f-1,t=vector(n+h,j,Mod(a+d*(j-1-n),C)));
  my(pre=vector(n+h+1),ti=vector(n+h),v,q,R,p,s);
  pre[1]=1;
  for(j=1,n+h,pre[j+1]=pre[j]*t[j]);
  q=1/pre[n+h+1];
  forstep(j=n+h,1,-1,ti[j]=q*pre[j];q*=t[j]);
  v=vector(n+1,j,(-1)^(n+1-j)*f[j]*IF[j]*IF[n+2-j]);
  R=Polrev(v)*Polrev(ti);
  p=pre[n+2]/Mod(d,C)^n;
  s=vector(h);
  for(j=1,h,
    s[j]=polcoef(R,n+j-1)*p;
    if(j<h,p*=t[n+j+1]*ti[j]);
  );
  return(s)
};

f=[Mod(3,C),Mod(4*K+3,C)];
n=1;
{while(n<K,
  a=concat(f,sh(f,n+1,1,n));
  b=sh(f,n,K,2*n+1);
  f=vector(2*n+1,j,a[j]*b[j]);
  n*=2;
);}
R=lift(prod(j=1,K,f[j]));
print(gcd(R,C)); /* 1 */