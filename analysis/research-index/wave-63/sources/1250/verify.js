function ck(v) { if (!v) throw Error("certificate"); }
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function prime(p) {
  for(let d=2n;d*d<=p;d++) if(p%d===0n) return false;
  return p>=2n;
}
function factors(n) {
  const F=[];
  for(let q=2n;q*q<=n;q++) if(n%q===0n) {
    let w=1n;
    while(n%q===0n) { n/=q; w*=q; }
    F.push([q,w]);
  }
  if(n>1n) F.push([n,n]);
  return F;
}
function ord(a,p) {
  let d=p-1n;
  for(const [q] of factors(d))
    while(d%q===0n && pow(a,d/q,p)===1n) d/=q;
  return d;
}
function release(p) {
  let z=p;
  for(const d of [ord(9n,p),ord(pow(5n,18n,p),p)])
    for(const [q,w] of factors(d)) if(q*w>z) z=q*w;
  return z;
}

const P=[7n,19n,31n,11n,71n];
const K=[43n,127n,211n,379n,631n,883n];
const T=[30n,55n,124n,26n,134n,243n],p=34651n;
const seed=566731091n;
ck(seed%216n===11n && P.every(q=>seed%q===3n));
const read=([u,v],q)=>(pow(3n,2n*u,q)+pow(5n,5n+18n*v,q))%q;
const x=[0n,100n],y=[945n,100n];
const fixed=new Map([...P.map(q=>[q,3n]),...K.map((q,i)=>[q,T[i]])]);
ck([...fixed].every(([q,t])=>read(x,q)!==t && read(y,q)!==t));
ck(prime(p)&&release(p)===p);
ck(ord(9n,p)===693n&&ord(pow(5n,18n,p),p)===35n);
ck(K.every(q=>prime(q)&&release(q)<p&&10395n%ord(9n,q)===0n&&
                              105n%ord(pow(5n,18n,q),q)===0n));

const lifts=Array.from({length:7},(_,j)=>[0n,10n+15n*BigInt(j)]);
const H=lifts.filter(e=>K.every((q,i)=>read(e,q)!==T[i]));
ck(H.length===1&&H[0][1]===100n);
const killer=read(x,p);
ck(killer===4022n&&read(y,p)===6657n);

let prev=0,next=0;
for(let q=7n;q<=p;q+=4n) if(!P.includes(q)&&prime(q)) {
  const a=release(q);
  if(a<p) prev++;
  if(a>p) continue;
  next++;
  let t=q===p?killer:fixed.get(q);
  if(t===undefined)
    t=[0n,1n,2n].find(j=>j!==read(x,q)&&j!==read(y,q));
  ck(read(y,q)!==t);
  if(q!==p) ck(read(x,q)!==t);
}
ck(prev===788&&next===789);
const den=K.reduce((z,q)=>z*q,p*(p-1n)*(p-2n));
ck(den===10122636018096802972123609950n);
console.log(prev,next,String(H[0][1]),String(killer),String(read(y,p)));
