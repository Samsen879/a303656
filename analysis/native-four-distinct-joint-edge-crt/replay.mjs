const X=10n**12n,s=32n,t=3n**11n+5n**9n,w=(t-s)/4n;
const c=17n,W=15120n,L0=11n*W,C=c*L0;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const lcm=(a,b)=>a/gcd(a,b)*b;
const abs=x=>x<0n?-x:x;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=n=>{
  for(let p=2n;p*p<=n;p++)if(n%p===0n)return false;
  return n>1n;
};
for(const [x,y,d,D,Z,K,rows,expected] of [
 [20n,41n,1523n,3169363n,25569788n,512n,[
  [88391n,157n,114089n,143501n],[108587n,108587n,116593n,141121n],
  [128783n,1447n,140557n,151681n],[148979n,7841n,156521n,183761n]],1n],
 [20n,43n,1433n,3222817n,770888946n,16n,[
  [81041n,81041n,122453n,147197n],[101237n,1511n,127867n,167071n],
  [121433n,9341n,138661n,191413n],[141629n,141629n,159079n,167611n]],317n],
]){
  ck(D===(x*x+y*y)*d&&prime(d)&&prime(c)&&gcd(D,c*w)===1n&&w%c!==0n);
  ck(new Set(rows.map(([e])=>e)).size===4);
  ck(new Set(rows.flatMap(([, ,p,r])=>[p,r])).size===8);
  const fs=rows.map(([e,h,p,r])=>{
    const A=(D*e+w)/c,B=L0*e,g=gcd(A,B);
    ck(prime(h)&&e%h===0n&&h**80n>X);
    ck(prime(p)&&prime(r)&&e<p&&p<r&&p**12n>X**5n&&gcd(c*w,p*r)===1n);
    ck((D*e+w)%(11n*c)===0n&&A%W===p*r%W&&8n*c*p*r>2n*X-s);
    ck((d*e)**3n>X**2n&&(d*e)**10n<=X**7n);
    for(const n of [4n*D*e+t,4n*c*p*r+s])
      ck(X<n&&n<=2n*X&&n%216n===4n&&
         [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
    const F=(A+B*Z)/g;
    ck(F%p===0n);
    return [A/g,B/g,F,F/p];
  });
  for(const [,,p] of rows.slice(0,2))for(const [,,q] of rows.slice(2))
    ck(2n*K*(Z-100n)>p*q&&K*(Z+100n)<=p*q);
  const ds=[];
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){
    const [a,b,F,u]=fs[i],[a2,b2,F2,v]=fs[j],d=gcd(u,v);
    ck(F%rows[j][2]!==0n&&F2%rows[i][2]!==0n);
    ck(abs(b2*a-b*a2)%d===0n&&gcd(d,b*b2)===1n&&gcd(F,F2)===d);
    ds.push(d);
  }
  const M=ds.reduce(lcm,1n),product=ds.reduce((a,b)=>a*b,1n);
  ck(M===expected&&ds.every(d=>d===expected));
  console.log([Z,ds.join(","),M,product].join(" "));
}
