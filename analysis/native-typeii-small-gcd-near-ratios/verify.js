const X=10n**11n, q=13n, s=32n, j=108n, W=15120n;
const gcd=(a,b)=>b ? gcd(b,a%b) : a;
const ck=x=>{if(!x) throw Error("check failed")};
const prime=p=>{
  for(let d=2n;d*d<=p;d++) if(p%d===0n) return false;
  return p>1n;
};
for(const [u,v,x,y,d,e,A,B] of [
  [11n,9n,20n,23n,7171n,4687n,[39971n,60091n],[39047n,79939n]],
  [17n,7n,20n,27n,4597n,5969n,[39079n,61043n],[40429n,72869n]],
  [11n,9n,19n,20n,3487n,10039n,[46507n,59183n],[44123n,68059n]],
]){
  const t=3n**u+5n**v, w=(t-s)/4n, D=(x*x+y*y)*d;
  const e2=e+q*j, delta=gcd(D,w);
  ck(4n*w===t-s && gcd(D,q)===1n);
  ck(new Set([...A,...B]).size===4 && [...A,...B,q].every(prime));
  const K=[A,B].map(([l,r],i)=>{
    const z=i?e2:e, V=D*z+w;
    ck(V%(q*l)===0n && (V/q)%W===(l*r)%W && gcd(q*w,l*r)===1n);
    ck(e2<l && l<r && l**12n>X**5n && 8n*q*l*r>2n*X-s);
    ck((d*z)**3n>X**2n && (d*z)**10n<=X**7n);
    for(const n of [4n*D*z+t,4n*q*l*r+s])
      ck(X<n && n<=2n*X && n%216n===4n &&
         [s,t].every(f=>(n-f)%16n===4n && gcd(n-f,35n)===1n));
    return V/q;
  });
  const k1=K[0]/A[0], k2=K[1]/B[0], G=gcd(k1,k2);
  ck(G===delta*gcd(K[0]/delta,j) && K[1]-K[0]===D*j);
  ck(39000n<=B[0] && B[0]<=47000n && D/delta>8000n);
  const a=k1/G, b=k2/G, sign=A[0]*B[0]%4n===1n?1:-1;
  ck((a*b%4n===1n?1:-1)===sign);
  let best=null, hit=[];
  for(let u=1n;u<=8n;u++) for(let v=1n;v<=8n;v++) {
    if(gcd(u,v)!==1n) continue;
    const z=u*a-v*b, r=z<0n?-z:z;
    if(best===null || r<best) { best=r; hit=[u,v]; }
  }
  console.log([G,sign,a,b,best,...hit].join(" "));
}
