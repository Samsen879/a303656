function pow(a,n,m) {
  let r=1;
  for(;n;n=Math.floor(n/2),a=a*a%m) if(n%2) r=r*a%m;
  return r;
}
function ord(a,p) {
  for(let n=1;;n++) if(pow(a,n,p)===1) return n;
}
function tag(h,u,v,m) {
  return (pow(9,h*u,m)+pow(25,h*v,m))%m;
}

const q=43, H=1155;
const a=(pow(9,H,q*q)-1)/q, b=(pow(25,H,q*q)-1)/q;
let line=0, hit431=0, hit947=0, kept=0, lifts=0;
for(let u=0;u<q;u++) for(let v=0;v<q;v++) {
  if((a*u+b*v)%q) continue;
  line++;
  if(tag(H,u,v,7)===1) throw Error("old gate");
  const f=tag(H,u,v,431)===132, g=tag(H,u,v,947)===132;
  hit431+=Number(f);
  hit947+=Number(g);
  if(f||g) continue;
  kept++;
  let count=0;
  for(let z=0;z<q;z++) {
    const t=tag(H,u+q*z,v,q**3);
    if((t-1851)%q**2) throw Error("lost root");
    if(tag(H,u+q*z,v,431)===132 || tag(H,u+q*z,v,947)===132)
      throw Error("changed downstream address");
    count+=Number(t!==1851);
  }
  if(count!==42) throw Error("lift count");
  lifts+=count;
}
console.log(a,b,line,hit431,hit947,kept,lifts);

let root2=0, escape=0;
for(let u=0;u<11;u++) for(let v=0;v<11;v++) {
  if(tag(155,u,v,121)!==2) continue;
  root2++;
  escape+=Number(tag(155,u,v,683)!==2);
}
console.log(ord(9,683),ord(25,683),
            pow(9,155,121),pow(25,155,121),root2,escape);
