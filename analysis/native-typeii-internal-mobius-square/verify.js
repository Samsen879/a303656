const X=10n**11n,s=32n,c=13n,W=15120n;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=b=>{if(!b)throw Error("check failed")};
const prime=p=>{
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return p>1n;
};
const chi=p=>p%4n===1n?1:-1;

for(const [u,v,x,y,d,e,j,A,B] of [
  [17n,7n,20n,27n,4597n,5969n,108n,[39079n,61043n],[40429n,72869n]],
  [15n,9n,22n,23n,1063n,24739n,1188n,[48533n,57349n],[50377n,50957n]],
]){
  const t=3n**u+5n**v,w=(t-s)/4n,D=(x*x+y*y)*d;
  const delta=gcd(D,w),e2=e+c*j;
  ck(4n*w===t-s && gcd(D,c)===1n && j%108n===0n);
  ck(new Set([...A,...B]).size===4 && [...A,...B,c].every(prime));
  const K=[A,B].map(([l,r],i)=>{
    const z=i?e2:e,V=D*z+w;
    ck(V%(c*l)===0n && (V/c)%W===l*r%W && gcd(c*w,l*r)===1n);
    ck(e2<l && l<r && l**12n>X**5n && 8n*c*l*r>2n*X-s);
    ck((d*z)**3n>X**2n && (d*z)**10n<=X**7n);
    for(const n of [4n*D*z+t,4n*c*l*r+s])
      ck(X<n && n<=2n*X && n%216n===4n &&
         [s,t].every(a=>(n-a)%16n===4n && gcd(n-a,35n)===1n));
    return V/c;
  });
  const L=K.map(k=>k/delta),h=gcd(...L);
  ck(L[1]-L[0]===(D/delta)*j && gcd(L[0],D/delta)===1n);
  const Q=f=>{
    const a=L.map((k,i)=>k%f===0n?chi([A,B][i][0]):0);
    return (a[0]+a[1])**2-a[0]**2-a[1]**2;
  };
  ck(h===1n || h===11n);
  ck(Q(1n)-Q(11n)===(h===1n?2*chi(A[0])*chi(B[0]):0));
  console.log([delta,h,Q(1n),Q(11n),Q(1n)-Q(11n)].join(" "));
}
