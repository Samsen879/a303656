function ck(ok) { if (!ok) throw Error("certificate"); }
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function prime(p) {
  for(let d=2n;d*d<=p;d++) if(p%d===0n) return false;
  return p>=2n;
}
function ord(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
function release(p) {
  let y=p;
  for(let n of [ord(9n,p),ord(pow(5n,18n,p),p)])
    for(let q=2n;q<=n;q++) if(n%q===0n) {
      let w=q;
      while(n%q===0n) { n/=q; w*=q; }
      if(w>y) y=w;
    }
  return y;
}
const P=[7n,19n,31n,11n,71n], Q=[23n,67n,127n];
const seed=566731091n;
ck(seed%216n===11n&&P.every(p=>seed%p===3n));
const active=[];
for(let p=7n;p<=127n;p+=4n) if(prime(p)&&!P.includes(p)) {
  const y=release(p);
  if(y<=127n) active.push(p+":"+y);
}
ck(active.join()==="23:121,43:49,67:121,127:127");
ck([23n,67n].every(p=>ord(9n,p)===11n&&ord(pow(5n,18n,p),p)===11n));
ck(ord(9n,127n)===63n&&ord(pow(5n,18n,127n),127n)===7n);

const read=(u,v,p)=>(pow(3n,2n*u,p)+pow(5n,5n+18n*v,p))%p;
const H=[new Map(),new Map()];
for(let i=0n;i<11n;i++) for(let j=0n;j<11n;j++) {
  const mask=1n<<(11n*i+j);
  [23n,67n].forEach((p,k)=>{
    const t=read(315n*i,35n*j,p);
    H[k].set(t,(H[k].get(t)||0n)|mask);
  });
}
const pc=x=>x.toString(2).replaceAll("0","").length;
let max=0;
for(const a of H[0].values()) for(const b of H[1].values())
  max=Math.max(max,pc(a|b));
ck(max===21&&pc(H[0].get(0n)|H[1].get(0n))===21);
const V=Array.from({length:7},(_,i)=>5n*BigInt(i));
ck(V.every(v=>[...P,43n].every(p=>read(0n,v,p)!==3n)));
ck(new Set(V.map(v=>read(0n,v,127n))).size===7);

const reps=[[0n,0n],[315n,110n],[630n,220n],[945n,330n]];
const table=reps.map(([u,v])=>Q.map(p=>read(u,v,p)));
ck(table.map(R=>R.join()).join(";")==="21,44,78;1,16,55;13,35,90;15,58,103");
const pass=([u,v],T)=>Q.every((p,k)=>read(u,v,p)!==T[k]);
ck(reps.map(e=>pass(e,[21n,16n,90n])).join()==="false,false,false,true");
const stuck=[0n,315n,630n].map(u=>[u,0n]);
ck(stuck.every(e=>!pass(e,[21n,16n,78n])));

let count=0;
for(let i=0n;i<11n;i++) for(let j=0n;j<77n;j++) {
  const e=[315n*i,5n*j];
  ck([...P,43n].every(p=>read(...e,p)!==3n));
  count+=Number(pass(e,[0n,0n,78n]));
}
ck(count===600);
console.log(active.join(),"max first-layer hits",max);
console.log("whole-fibre survivors",count,"/ 847");
console.log("four classes",reps.map(e=>pass(e,[21n,16n,90n])).join());
