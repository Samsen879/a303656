function pow(a,n,m) {
  let r=1;
  for(;n;n=Math.floor(n/2),a=a*a%m) if(n%2) r=r*a%m;
  return r;
}
function ord(a,p) {
  for(let i=1;;i++) if(pow(a,i,p)===1) return i;
}
const tag=(i,j,m)=>(pow(9,i,m)+pow(25,j,m))%m;
const n=1508477111;
console.log(n,n%216,n%7,n%1849,n%1583);

function gate(i,j,q,k) {
  let h=n-tag(i,j,q**k),v=0;
  while(v<k&&h%q===0) {v++;h/=q;}
  return v===k||v%2===0;
}

let good=0;
for(let t=0;t<49;t++)
  good+=Number(gate(129*t,0,7,3)&&gate(129*t,0,43,2));
console.log(good,Number(gate(0,0,7,3)&&gate(0,0,43,2)),
            [tag(0,0,1849),tag(129,0,43)]);

function addr(a,u) {
  for(let k=0;k<147;k++) {
    const i=113*k;
    if(i%3===a&&i%49===u) return i;
  }
  throw Error("CRT");
}

let phases=0,clear=0,repaired=0;
for(let a=0;a<3;a++) for(let b=0;b<3;b++) for(let v=0;v<7;v++) {
  const j=addr(b,v), old=tag(addr(a,0),j,1583);
  const iso=Array.from({length:49},(_,u)=>addr(a,u));
  if(iso.some(i=>tag(i,j,1583)!==old)) throw Error("read");
  let i=iso[0];
  if((n-tag(i,j,7))%7===0)
    i=iso.find(i=>(n-tag(i,j,49))%49===0&&
                  (n-tag(i,j,343))%343!==0);
  if(i===undefined||!gate(i,j,7,3)) throw Error("repair");
  repaired++;
  clear+=Number(old!==n%1583);
  phases++;
}
console.log(ord(9,1583),ord(25,1583),phases,repaired,clear);
