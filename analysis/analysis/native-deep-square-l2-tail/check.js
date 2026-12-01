const s=3**8+5**8, t=3**16+5**8, x=50_000_005, Y=60_000_000;
const M=216, ps=[7,11,19,31];
const gcd=(a,b)=>b?gcd(b,a%b):a;
function depth(n) {
  let w=1;
  for (const p of ps) {
    let k=0;
    while (n%p===0) { n/=p; ++k; }
    if (k%2) return 0;
    w*=p**k;
  }
  return w;
}
function b2(n) {
  for (let p=2;p*p<=n;++p) {
    let k=0;
    while(n%p===0) { n/=p; ++k; }
    if(p%4===3 && k%2) return false;
  }
  return n%4!==3;
}
for (const r of [71,179]) for (const [w,v] of [[49,121],[49,49],[49,361]]) {
  const lo=Math.floor((x-r)/M), hi=Math.floor((x+Y-r)/M);
  const g=gcd(w,v), period=w*v/g, addresses=[];
  for(let j=0;j<period;++j) {
    const n=r+M*j;
    if((n-s)%w===0 && (n-t)%v===0) addresses.push(j);
  }
  if(addresses.length!==Number((t-s)%g===0)) throw Error("CRT");
  let raw=0, truePairs=0, first=0, floors=0;
  for(const a of addresses) {
    floors+=Math.floor((hi-a)/period)-Math.floor((lo-a)/period);
    for(let j=a+period*(Math.floor((lo-a)/period)+1);j<=hi;j+=period) {
      ++raw;
      const n=r+M*j;
      if(depth(n-s)===w && depth(n-t)===v && b2(n-s) && b2(n-t)) {
        ++truePairs;
        if(!first) first=n;
      }
    }
  }
  if(raw!==floors) throw Error("endpoints");
  console.log(r,w,v,raw,truePairs,first);
}
