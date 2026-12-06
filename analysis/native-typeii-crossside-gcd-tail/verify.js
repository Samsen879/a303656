const X=10n**11n, q=13n, s=32n, j=108n, W=15120n;
const gcd=(a,b)=>b ? gcd(b,a%b) : a;
const prime=p=>{
  for(let d=2n;d*d<=p;d++) if(p%d===0n) return false;
  return p>1n;
};
const ck=x=>{if(!x) throw Error("check failed")};
const sign=x=>x%4n===1n ? 1 : -1;

for(const [u,v,x,y,d,e,A,B] of [
  [11n,9n,20n,23n,7171n,4687n,[39971n,60091n],[39047n,79939n]],
  [17n,7n,20n,27n,4597n,5969n,[39079n,61043n],[40429n,72869n]],
  [11n,9n,19n,20n,3487n,10039n,[46507n,59183n],[44123n,68059n]],
]){
  const t=3n**u+5n**v, w=(t-s)/4n, D=(x*x+y*y)*d, e2=e+q*j;
  ck(4n*w===t-s && gcd(D,q)===1n && prime(q));
  ck(new Set([...A,...B]).size===4 && [...A,...B].every(prime));
  const K=[A,B].map(([l,r],i)=>{
    const z=i?e2:e, V=D*z+w;
    ck((d*z)**3n>X**2n && (d*z)**10n<=X**7n);
    ck(e2<l && l<r && l**12n>X**5n && gcd(q*w,l*r)===1n);
    ck(V%(q*l)===0n && (V/q)%W===(l*r)%W && 8n*q*l*r>2n*X-s);
    for(const n of [4n*D*z+t,4n*q*l*r+s])
      ck(X<n && n<=2n*X && n%216n===4n &&
         [s,t].every(f=>(n-f)%16n===4n && gcd(n-f,35n)===1n));
    return V/q;
  });
  const delta=gcd(D,w), G=gcd(...K), k=[K[0]/A[0],K[1]/B[0]];
  ck(K[1]-K[0]===D*j && e2*K[0]-e*K[1]===w*j);
  ck(G===delta*gcd(K[0]/delta,j) && G===gcd(...k));
  ck(sign(A[0]*B[0])===sign((k[0]/G)*(k[1]/G)));
  console.log(Number(delta),Number(G),sign(A[0]*B[0]),...K.map(Number));
}
