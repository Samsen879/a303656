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
function order(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
function release(p) {
  let y=p;
  for(let n of [order(9n,p),order(pow(5n,18n,p),p)])
    for(let q=2n;q<=n;q++) if(n%q===0n) {
      let w=q;
      while(n%q===0n) { n/=q; w*=q; }
      if(w>y) y=w;
    }
  return y;
}

const P=[7n,19n,31n,11n,71n], seed=566731091n;
ck(seed%216n===11n && P.every(p=>seed%p===3n));
const old=[], fresh=[];
for(let p=7n;p<=121n;p+=4n) if(!P.includes(p)&&prime(p)) {
  const y=release(p);
  if(y<=120n) old.push(p);
  else if(y===121n) fresh.push(p);
}
ck(old.join()==="43" && fresh.join()==="23,67");
ck(fresh.every(p=>order(9n,p)===11n &&
                  order(pow(5n,18n,p),p)===11n));
const prefix=[...P,...old];
ck(prefix.every(p=>315n%order(9n,p)===0n &&
                 35n%order(pow(5n,18n,p),p)===0n));

const read=(u,v,p)=>(pow(3n,2n*u,p)+pow(5n,5n+18n*v,p))%p;
ck(prefix.every(p=>read(0n,0n,p)!==3n));
const reads=(i,j)=>fresh.map(p=>read(315n*i,35n*j,p));
const good=[0n,1n,2n].map(i=>reads(i,0n));
const bad=[[0n,0n],[1n,8n],[2n,6n]].map(([i,j])=>reads(i,j));
ck(good.map(x=>x.join()).join(";")==="21,44;1,16;13,35");
ck(bad.map(x=>x.join()).join(";")==="21,44;21,43;21,64");

const crt=44919518202947n, mod=46088143466904n;
ck(crt%216n===11n&&prefix.every(p=>crt%p===3n));
ck(crt%23n===21n&&crt%67n===16n);
ck([...prefix,...fresh].reduce((a,p)=>a*p,216n)===mod);
const live=R=>R.map((v,i)=>v!==crt%fresh[i]).every(Boolean);
ck(good.map(live).join()==="false,false,true");
ck(bad.map(live).join()==="false,false,false");

console.log("old",old.join(),"new",fresh.join());
console.log("separated",good.map(live).join(),"aligned",bad.map(live).join());
