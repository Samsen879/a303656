function pow(a,n,m) {
  let r=1;
  for(;n;n=Math.floor(n/2),a=a*a%m) if(n%2) r=r*a%m;
  return r;
}
function ord(a,p) {
  for(let k=1;;k++) if(pow(a,k,p)===1) return k;
}
function tag(i,j,m) {
  return (pow(9,i,m)+pow(25,j,m))%m;
}
function repair(j,H) {
  const q=43, x=45;
  if(tag(0,j,q)!==x%q) return 0;
  for(let a=0;a<q;a++) if(tag(H*a,j,q*q)===x)
    for(let b=0;b<q;b++)
      if(tag(H*(a+q*b),j,q**3)!==x) return H*(a+q*b);
  throw Error("repair");
}
console.log(JSON.stringify(
  [7,43,431,947].map(p=>[p,ord(9,p),ord(25,p)])));

for(const k of [0,1]) {
  const j=3*5*43**2*k, i=repair(j,735);
  if(i%49 || tag(i,j,7)===1) throw Error("old 7 gate");
  console.log(k,i,j,tag(i,j,43),tag(i,j,43**2),
              tag(i,j,43**3),tag(i,j,431));
}

const rows=[], maps=[new Map(),new Map()];
for(let v=0;v<43;v++) {
  const j=8085*v, i=repair(j,8085);
  if(i%49 || tag(i,j,7)===1 ||
     tag(i,j,43**2)!==45 || tag(i,j,43**3)===45)
    throw Error("old gate");
  const row=[tag(i,j,431),tag(i,j,947)];
  rows.push(row);
  row.forEach((s,k)=>maps[k].set(s,(maps[k].get(s)??0)+1));
}
console.log(maps.map(m=>Math.max(...m.values())).join(" "),
            rows.filter(([a,b])=>a!==66 && b!==508).length);
