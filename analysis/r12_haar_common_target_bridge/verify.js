const check = b => { if (!b) throw Error("check"); };
function pow(a, n, p) {
  let z = 1;
  for (; n; n = Math.floor(n/2), a = a*a%p)
    if (n%2) z = z*a%p;
  return z;
}
function factors(n) {
  const f = [];
  for (let d=2; d*d<=n; d++) if (n%d===0) {
    f.push(d);
    while (n%d===0) n/=d;
  }
  if (n>1) f.push(n);
  return f;
}
function order(a,p) {
  let n=p-1;
  for (const d of factors(n))
    while (n%d===0 && pow(a,n/d,p)===1) n/=d;
  return n;
}
const r=(p,i,j)=>(pow(3,630*i,p)+pow(5,5+90*j,p))%p;
check(String(factors(463))==="463");
check(order(9,463)===231 && order(pow(5,18,463),463)===77);
const old=(i,j)=>r(23,i,j)!==0 && r(67,i,j)!==0 && r(199,i,j)!==141;
const H=Array.from({length:463},()=>Array(7).fill(0));
const cells=[];
for (let i=0;i<11;i++) for (let j=0;j<77;j++) {
  H[r(463,i,j)][j%7]++;
  if (old(i,j)) cells.push([i,j]);
}
const sum=a=>a.reduce((x,y)=>x+y,0);
const top5=a=>sum(a.slice().sort((x,y)=>y-x).slice(0,5));
const common=Math.max(...H.map(top5));
const separate=top5(H[0].map((_,z)=>Math.max(...H.map(h=>h[z]))));
const fixed=Math.max(...H.map(h=>sum(h.slice(2))));
check(common===5 && separate===10 && fixed===4);
check([127,211].every(p=>new Set(Array.from({length:7},(_,j)=>r(p,0,j))).size===7));
function verify(a,b,t,expected) {
  const live=cells.filter(([i,j])=>r(127,i,j)!==a && r(211,i,j)!==b);
  const after=live.filter(([i,j])=>r(463,i,j)!==t).length;
  check(live.length===490 && after===expected);
  return after;
}
const rect=[[0,31],[0,20],[1,31],[1,20]];
check(rect.every(([i,j])=>old(i,j) && r(127,i,j)!==55 && r(211,i,j)!==124));
check(String(rect.map(([i,j])=>r(463,i,j)))==="25,166,79,220");
console.log(common,separate,fixed,verify(55,124,25,485),verify(78,200,40,486));
