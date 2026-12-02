function ck(ok) { if (!ok) throw Error("certificate"); }
function pow(a,e,p) {
  let z=1n;
  for(a%=p;e;e>>=1n,a=a*a%p) if(e&1n) z=z*a%p;
  return z;
}
function order(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
function activation(a,b,p) {
  let y=p;
  for(let n of [a,b]) for(let q=2n;q<=n;q++) if(n%q===0n) {
    let w=q;
    while(n%q===0n) { n/=q; w*=q; }
    if(w>y) y=w;
  }
  return y;
}
const P=[7n,19n,31n,11n,71n], Q=[19927n,163n,487n,1459n];
const read=(u,p)=>(pow(3n,2n*u,p)+pow(5n,5n,p))%p;
ck(P.every(p=>read(0n,p)!==3n));

const rows=Q.map((p,j)=>{
  const k=BigInt(j+3), r=3n**k, x=3n**(r/3n);
  ck(p%4n===3n && (x*x-x+1n)%p===0n);
  for(let d=2n;d*d<=p;d++) ck(p%d!==0n);
  const a=order(9n,p), b=order(pow(5n,18n,p),p);
  const y=activation(a,b,p);
  ck(a===r && y<=19927n);
  const t=(3n**(k-3n)-1n)/2n;
  return [p,a,b,y,read(315n*t,p)];
});
const U=Array.from({length:81},(_,i)=>315n*BigInt(i));
const rejected=rows.map(([p,a,b,y,t])=>U.filter(u=>read(u,p)===t));
ck(rejected.map(R=>R.length).join()==="27,9,3,1");
ck(new Set(rejected.flat()).size===40);

let target=11n,m=216n;
for(const [p,t] of [...P.map(p=>[p,3n]),...rows.map(r=>[r[0],r[4]])]) {
  const j=((t-target)*pow(m,p-2n,p)%p+p)%p;
  target+=j*m;
  m*=p;
}
ck(target===502878783258917084099n);
ck(m===1605210153547962271464n);
console.log(rows.map(r=>r.map(String)));
console.log("survivors",81-new Set(rejected.flat()).size);
