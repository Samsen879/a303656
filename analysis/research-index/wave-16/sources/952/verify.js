const X=10n**11n,s=32n,t=3n**15n+5n**9n,w=(t-s)/4n;
const D=1076819n,W=15120n,c=13n,Z=5241564n,Dp=D+W*Z,m=1013n;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ck=x=>{if(!x)throw Error("check failed")};
const prime=p=>{
  for(let d=2n;d*d<=p;d++)if(p%d===0n)return false;
  return p>1n;
};
const rows=[
  [24739n,48533n,57349n],
  [40183n,48857n,55837n],
  [40183n,41863n,65123n],
];
const M=48533n*48857n;
ck(256n*Z<=M && 512n*Z>M && gcd(D,c*w)===1n);
ck((48857n+41863n)%W===0n && (55837n+65123n)%W===0n);
ck(48857n%4n===1n && 41863n%4n===3n);
for(const [i,[e,p,r]] of rows.entries()){
  const U=D*e+w,V=Dp*e+w;
  ck(e<p&&p<r&&prime(p)&&prime(r)&&gcd(c*w,p*r)===1n);
  ck(U%(11n*c)===0n&&U/c%W===p*r%W&&V/c%W===p*r%W);
  ck((D*e)**3n>X**2n*m**3n&&(D*e)**10n<=X**7n*m**10n);
  for(const n of [4n*D*e+t,4n*c*p*r+s])
    ck(X<n&&n<=2n*X&&n%216n===4n&&
       [s,t].every(a=>(n-a)%16n===4n&&gcd(n-a,35n)===1n));
  ck(V%p===(i<2?0n:28366n));
  if(i<2){
    const hit=[];
    for(let l=40184n;l<=64000n;l++)
      if(V%l===0n&&prime(l))hit.push(l);
    ck(hit.length===1&&hit[0]===p);
  }
  console.log([p,r,V/c%W,V%p].join(" "));
}
