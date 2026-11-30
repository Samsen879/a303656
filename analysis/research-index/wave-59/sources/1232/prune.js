function ck(ok) { if (!ok) throw Error("certificate"); }
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function prime(p) {
  for(let d=2n;d*d<=p;d++) if(p%d===0n) return false;
  return p>1n;
}
function ord(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
function high(n,Y) {
  const out=[];
  for(let q=2n;q<=n;q++) if(n%q===0n) {
    let w=1n;
    while(n%q===0n) { n/=q; w*=q; }
    if(q*w>Y) out.push(q);
  }
  return out;
}

const Y=96n,P=[7n,19n,31n,11n,71n],seed=566731091n;
ck(seed%216n===11n && P.every(p=>seed%p===3n));
const core=[], blocks=new Map();
for(let p=7n;p<=Y;p+=4n) if(prime(p)&&!P.includes(p)) {
  const a=ord(9n,p), b=ord(pow(5n,18n,p),p);
  const H=[...new Set([...high(a,Y),...high(b,Y)])];
  if(!H.length) {
    ck(315n%a===0n && 35n%b===0n);
    core.push(p);
  } else {
    ck(H.length===1);
    const q=H[0];
    ck((3n*q)%a===0n && q%b===0n);
    if(!blocks.has(q)) blocks.set(q,[]);
    blocks.get(q).push(p);
  }
}
ck(core.join()==="43");
const read=(u,v,p)=>(pow(3n,2n*u,p)+pow(5n,5n+18n*v,p))%p;
const good=(u,v,S)=>S.every(p=>read(u,v,p)!==3n);
let initial=0n, C=[0n,0n,0n];
for(let u=0n;u<315n;u++) for(let v=0n;v<35n;v++) if(good(u,v,P)) {
  initial++;
  if(good(u,v,core)) C[Number(u%3n)]++;
}
ck(initial===9387n && C.join()==="3249,2694,3318");
const cut=C.reduce((a,b)=>a+b,0n);
let den=11025n, W=C.slice();
for(const [q,B] of blocks) {
  const H=[0n,0n,0n];
  for(let c=0n;c<3n;c++) for(let x=0n;x<q;x++) for(let y=0n;y<q;y++) {
    let u=x;
    while(u%3n!==c) u+=q;
    if(good(u,y,B)) H[Number(c)]++;
  }
  den*=q*q;
  W=W.map((w,j)=>w*H[j]);
}
const num=W.reduce((a,b)=>a+b,0n);
function frac(a,b) {
  const g=gcd(a,b);
  return String(a/g)+"/"+String(b/g);
}
const out=[frac(cut,11025n),frac(num,den),frac(num*11025n,den*cut)];
ck(out.join()==="21/25,176630524372/237362962837,4415763109300/4984622219577");
console.log(out.join(" "));
