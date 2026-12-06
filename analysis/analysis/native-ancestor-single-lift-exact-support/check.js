function pow(a,n,m) {
  let r=1;
  for(;n;n=Math.floor(n/2),a=a*a%m) if(n%2) r=r*a%m;
  return r;
}
function ord(a,p) {
  for(let n=1;;n++) if(pow(a,n,p)===1) return n;
}
function prime(p) {
  for(let d=2;d*d<=p;d++) if(p%d===0) return false;
  return p>=2;
}
function tag(i,j,m) {
  return (pow(9,i,m)+pow(25,j,m))%m;
}
for(const p of [11,31,683,1871]) {
  if(!prime(p)) throw Error("prime");
  console.log(p,ord(9,p),ord(25,p),pow(9,p-1,p*p),pow(25,p-1,p*p));
}

let root2=0, escape=0;
for(let u=0;u<11;u++) for(let v=0;v<11;v++) {
  if(tag(155*u,155*v,121)!==2) continue;
  root2++;
  escape+=Number(tag(155*u,155*v,683)!==2);
}
const counts=[0,0,0,0];
for(let k=0;k<31*17;k++) {
  const i=605*k;
  if(tag(i,0,1331)!==2) throw Error("lost valuation-two branch");
  const a=tag(i,0,683)===2, b=tag(i,0,1871)===2;
  counts[2*Number(a)+Number(b)]++;
}
console.log(root2,escape,JSON.stringify(counts));
