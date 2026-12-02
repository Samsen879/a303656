const P=[11,19,31], q=216, r=71, X=16384, m=11*19*31;
const mod=(x,d)=>((x%d)+d)%d;
function orbit(a,d){
  let v=[], x=1;
  while(!v.includes(x)){v.push(x); x=x*a%d}
  return v.slice(v.indexOf(x));
}
const K=Array(q).fill(0);
for(let x=0;x<q;x++) for(let y=0;y<q;y++) K[(x*x+y*y)%q]++;
const w=Array(m).fill(0);
for(const x of orbit(3,q*m)) for(const y of orbit(5,q*m))
  w[(x+y)%m]+=K[mod(r-x-y,q)];
const H=w.reduce((a,b)=>a+b), C=P.map(p=>p*(p-1));
const A=P.map(p=>Array(p).fill(0));
w.forEach((v,t)=>P.forEach((p,i)=>A[i][t%p]+=v));
const scale=BigInt(H)*BigInt(C.reduce((a,b)=>a*b));

function score(n,D){
  let g=0n;
  for(let mask=0;mask<8;mask++){
    let d=1, c=1;
    for(let i=0;i<3;i++){
      if(mask>>i&1){d*=P[i]; c*=P[i]}
      else c*=C[i]-1;
    }
    if(d>D || n%d) continue;
    g+=BigInt(c)*BigInt(H);
    for(let i=0;i<3;i++) if(!(mask>>i&1) && n%P[i])
      g+=BigInt(c/(C[i]-1))*BigInt(P[i]*H-C[i]*A[i][n%P[i]]);
  }
  return g;
}
const tags=[];
for(let a=1;a<2*X;a*=3) for(let b=1;a+b<=2*X;b*=5) tags.push(a+b);
const R=Math.floor(Math.sqrt(2*X)), norm=Array(2*X+1).fill(0);
for(let u=-R;u<=R;u++) for(let v=-R;v<=R;v++)
  if(u*u+v*v<=2*X) norm[u*u+v*v]++;
let N=0;
for(let n=X+1;n<=2*X;n++) if(n%q===r) N++;
console.log(N,tags.length,scale.toString());
for(const D of [1,11,31,m]){
  let direct=0n, switched=0n;
  for(let n=X+1;n<=2*X;n++) if(n%q===r)
    direct+=score(n,D)*BigInt(tags.reduce((z,s)=>z+(norm[n-s]||0),0));
  for(const s of tags) for(let u=-R;u<=R;u++) for(let v=-R;v<=R;v++){
    const n=s+u*u+v*v;
    if(n>X && n<=2*X && n%q===r) switched+=score(n,D);
  }
  if(direct!==switched) throw Error("mixed count mismatch");
  console.log(D,direct.toString());
}
