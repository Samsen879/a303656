// Wave 466. Standalone native controls for #357, #360 and #367.
// Run with node A303656_Wave466_replay.js. No network or input files.
// Integer data below are reproduced from the literal exponent orbit, not injected receipts.
"use strict";

const A=(v,m="assertion failed")=>{if(!v)throw Error(m)};
const add=(x,y)=>x+y;
const mul=(x,y)=>x*y;
const range=n=>Array.from({length:n},(_,i)=>i);
const total=x=>x.reduce(add,0);
const square=x=>x*x;
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
const F=(n,d=1)=>{n=BigInt(n);d=BigInt(d);const g=gcd(n,d);return [n/g,d/g];};
const plus=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const minus=(a,b)=>plus(a,neg(b));
const times=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const lt=(a,b)=>a[0]*b[1]<a[1]*b[0];
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const fmt=a=>String(a[0])+"/"+String(a[1]);
const ceil12=a=>Number((a[0]*10n**12n+a[1]-1n)/a[1]);
const sumF=xs=>xs.reduce(plus,F(0));
const prodF=xs=>xs.reduce(times,F(1));
const mod=(a,p)=>((a%p)+p)%p;
function power(a,e,p){let r=1;for(;e;e=Math.floor(e/2)){if(e%2)r=r*a%p;a=a*a%p;}return r;}
function label(c,d,u,v,p){return (power(3,c+2*u,p)+power(5,d+18*v,p))%p;}
const old=[7,19,31,11,71],fresh=[43,127,211,631,883];
const grid=n=>range(n).flatMap(u=>range(5).map(v=>[u,v]));
function select(n){
  let best;
  for(const c of [0,1])for(const d of range(18)){
    const dyad=mod(n-power(3,c,8)-power(5,d,8),8),tern=mod(n-power(5,d,27),27);
    if(![1,2,2,0,1,2,0,0][dyad]||!(tern%3||tern===9||tern===18))continue;
    const live=grid(315).filter(([u,v])=>old.every(p=>label(c,d,u,v,p)!==n%p));
    if(!best || live.length>best.live.length) best={c,d,live};
  }
  const counts=range(21).map(h=>best.live.filter(([u])=>u%21===h).length);
  return {...best,counts,k:best.live.length,n};
}
function hist(data, key){
  const m=new Map();
  for(const x of data){const k=key(x);m.set(k,(m.get(k)||0)+1);}
  return m;
}
const long=(phase,rows)=>rows.flatMap(([u,v])=>range(7).map(j=>fresh.map(p=>label(phase.c,phase.d,u,v+5*j,p))));
function projectionMoments(seed){
  const rows=long(seed,seed.live),full=long(seed,grid(315)),N=rows.length;
  let actual=F(0),outer=F(0),mixed=F(0),split;
  let peaks=[];
  const w=fresh.map(p=>F(p,(p-1)**2));
  for(let mask=0;mask<32;mask++){
    const ids=range(5).filter(i=>mask&(1<<i)), rest=range(5).filter(i=>!(mask&(1<<i)));
    const key=r=>ids.map(i=>r[i]).join("/");
    const h=hist(rows,key),h0=hist(full,key);
    if(ids.length===1) peaks[ids[0]]=Math.max(...h0.values());
    A([...h].every(([r,v])=>v<=h0.get(r)));
    const mass=rest.map(i=>fresh[i]-2).reduce(mul,1);
    const ns=total([...h.values()].map(square));
    let left=N, cap=0;
    for(const x of [...h0.values()].sort((a,b)=>b-a)){
      const y=Math.min(x,left);
      cap+=y*y;left-=y;
      if(!left)break;
    }
    A(!left && ns<=cap);
    actual=plus(actual,F(BigInt(mass)*BigInt(ns),N*N));
    outer=plus(outer,F(BigInt(mass)*BigInt(cap),N*N));
    if(mask && (mask&12) && mask!==4 && mask!==8)
      mixed=plus(mixed,times(prodF(ids.map(i=>w[i])),F(cap,N*N)));
    if(mask===3){split=F(ns,N*N);}
  }
  const marg=i=>F(total([...hist(rows,r=>r[i]).values()].map(square)),N*N);
  const ind=times(marg(0),marg(1));
  A(!eq(split,ind));
  return {actual:minus(times(prodF(w),actual),F(1)),old:minus(times(prodF(w),outer),F(1)),mixed,split,ind,peaks};
}
function fibres(seed,p,U){
  return grid(U).map(([u,v])=>range(7).map(j=>label(seed.c,seed.d,u,v+5*j,p)));
}
function singletonCertificate(seed,rows,U){
  const k=seed.k,t=seed.counts;
  const common=range(21).map(()=>new Int32Array(U));
  for(const [i,row] of rows.entries())for(const x of row)common[Math.floor(i/5)%21][x]++;
  const hC=range(63).map(()=>new Int32Array(U));
  const hF=range(525).map(()=>new Int32Array(U));
  if(U===631)for(const [i,row] of rows.entries())for(const x of row){
    const u=Math.floor(i/5),v=i%5;
    hC[u%63][x]++;
    hF[5*(u%105)+v][x]++;
  }
  const n=rows.length/21;
  const matrix=rows.map(row=>common.map(h=>U*total(row.map(x=>h[x]))-49*n));
  const den=49*n*(U-1)**2;
  const size=U===631?1:3;
  const linear=lin(t,k,matrix.map((r,i)=>[Math.floor(i/5)%21,r.map(BigInt)]),BigInt(den),size);
  const s=power(5,18*21,U);
  const delta=range(rows.length/5).find(i=>power(9,i,U)===s);
  A(delta%21===0&&power(s,5,U)===1&&s!==1);
  for(const [i,row] of matrix.entries()){
    const v=i%5,u=Math.floor(i/5),rep=5*mod(u-v*delta,rows.length/5);
    A(row.every((x,j)=>x===matrix[rep][j]));
  }
  const compressed=matrix.flatMap((r,i)=>i%5?[]:[[Math.floor(i/5)%21,r.map(BigInt)]]);
  A(eq(linear,lin(t,k,compressed,BigInt(den),5*size)));
  const product=(g,withRows=false)=>{
    const a=new Int32Array(U*U);
    if(withRows){
      for(const f of g)for(const x of f)for(const y of f)a[U*x+y]++;
    }else for(const h of g){
      const support=range(U).filter(i=>h[i]);
      for(const x of support)for(const y of support)a[U*x+y]+=h[x]*h[y];
    }
    return a;
  };
  const ss=product(rows,true),hh=product(common),cc=U===631?product(hC):null,ff=U===631?product(hF):null;
  let high=0,iso=0;
  for(let x=0;x<U;x++){
    let r=0,i=0,rs=0;
    for(let y=0;y<U;y++){
      const j=U*x+y;
      if(U===631){
        const weighted=75*ss[j]+9*cc[j]+25*ff[j]-5*hh[j];
        r+=Math.abs(weighted);
        i+=Math.abs(75*ss[j]-hh[j]);
        rs+=weighted;
      }else{
        const a=25*ss[j]-hh[j];r+=Math.abs(a);rs+=a;
      }
    }
    A(rs===0);
    high=Math.max(r,high);iso=Math.max(i,iso);
  }
  const ker=F(U,(U-1)**2);
  const operator=times(ker,U===631?F(high,4*75*49):F(3*high,25*49));
  return {linear,operator,grid:directedLinear(t,k,compressed,BigInt(den),5*size),iso:times(ker,F(iso,75*49)),delta,compressed:compressed.length,high};
}
function quotientFloor(n,d){return n>=0n?n/d:(n-d+1n)/d;}
function directedLinear(t,k,items,den,cap){
  let scale=10n**15n,table;
  for(;;scale/=10n){
    let size=1n;
    table=items.map(([h,row])=>[h,row.map(x=>{
      const z=quotientFloor(x*scale,den), abs=z<0n?-z:z;
      if(abs>size)size=abs;
      return z;
    })]);
    if(3n*BigInt(items.length/21)*1575n**2n*size<2n**63n)break;
  }
  const value=lin(t,k,table,scale,cap);
  const trueValue=lin(t,k,items,den,cap);
  A(!lt(trueValue,minus(value,F(1,scale)))&&!lt(plus(value,F(2,scale)),trueValue));
  return {value,scale};
}
function lin(t,k,items,den,cap){
  let val=F(0);
  for(const h of range(21)){
    const dots=items.filter(([i])=>i===h).map(([,row])=>row.reduce((a,x,j)=>a+x*BigInt(t[j]),0n));
    let rest=t[h],s=0n;
    for(const x of dots.slice().sort((a,b)=>a>b?-1:a<b?1:0)){
      const take=Math.min(rest,cap);s+=BigInt(take)*x;rest-=take;
    }
    A(rest===0&&dots.length*cap===75);
    val=plus(val,minus(F(2n*s),F(BigInt(t[h])*dots.reduce(add,0n),dots.length)));
  }
  return times(val,F(1,den*BigInt(k*k)));
}
function coarse(seed){
  const ps=[43,127,883],t=seed.counts,k=seed.k;
  const tab=range(63).map(u=>range(7).map(j=>ps.map(p=>label(seed.c,seed.d,u,5*j,p))));
  const den=49n*ps.map(p=>BigInt((p-1)**2)).reduce(mul,1n);
  const pprod=BigInt(ps.reduce(mul,1));
  const gram=tab.map(a=>tab.map(b=>{
    let s=0;
    for(const v of a)for(const w of b)s+=v.map((x,i)=>ps[i]-2+Number(x===w[i])).reduce(mul,1);
    return pprod*BigInt(s)-den;
  }));
  const block=gram.map(row=>range(21).map(j=>row[j]+row[j+21]+row[j+42]));
  const double=range(21).map(i=>range(21).map(j=>block[i][j]+block[i+21][j]+block[i+42][j]));
  let max=0n;
  const abs=x=>x<0n?-x:x;
  for(const i of range(63)){
    const n=gram[i].reduce((a,x,j)=>a+abs(9n*x-3n*(block[i][j%21]+block[j][i%21])+double[i%21][j%21]),0n);
    if(n>max)max=n;
  }
  const items=block.map((r,i)=>[i%21,r]);
  return {linear:lin(t,k,items,3n*den,25),operator:F(25n*max,9n*den),grid:directedLinear(t,k,items,3n*den,25)};
}
function exact(seed){
  const part=projectionMoments(seed), C=coarse(seed);
  const J=singletonCertificate(seed,fibres(seed,211,105),211), G=singletonCertificate(seed,fibres(seed,631,315),631);
  const k=seed.k,t=seed.counts;
  const cap=F(75*k-total(t.map(square)),75*k*k);
  const rem=b=>F(total(t.map(v=>v%b*(b-v%b))),b*k*k);
  const caps=[minus(cap,rem(25)),minus(cap,rem(3)),cap];
  const min=(a,b)=>lt(a,b)?a:b;
  function upper(s){
    let rest=cap;
    const orders=[plus(C.operator,s[0]),plus(J.operator,s[1]),s[2]].map((x,i)=>[x,caps[i]]).sort(([a],[b])=>lt(a,b)?1:lt(b,a)?-1:0);
    const alloc=orders.map(([v,c])=>{const take=min(c,rest);rest=minus(rest,take);return times(v,take);});
    A(eq(rest,F(0)));
    return sumF([C.linear,J.linear,G.linear,part.mixed,...alloc]);
  }
  const wt=upper([G.operator,times(G.operator,F(2)),times(G.operator,F(4))]);
  const iso=upper([G.iso,G.iso,G.iso]);
  A(lt(part.actual,wt)&&lt(wt,iso)&&lt(iso,part.old));
  const z=[part.actual,wt,iso,part.old].map(ceil12);
  const roundParts=[C.grid,J.grid,G.grid];
  const R=minus(plus(wt,sumF(roundParts.map(x=>x.value))),sumF([C.linear,J.linear,G.linear]));
  const err=sumF(roundParts.map(x=>F(1,x.scale)));
  const lo=minus(R,err), hi=plus(R,times(F(2),err));
  A(!lt(wt,lo)&&!lt(hi,wt)&&lt(hi,part.old));
  const div=(a,b)=>times(a,F(b[1],b[0]));
  const d5=prodF(fresh.map(p=>F(p-1,p)));
  const ell=div(minus(F(1),sumF(part.peaks.map(c=>min(F(c,7*k),F(1,7))))),d5);
  const d0=prodF(old.map(p=>F(p-1,p)));
  const K=F(15007470831624601n,14371504259765625n);
  const K5=div(K,prodF(fresh.map((p,j)=>plus(F(1),F(p-(7-j),p*p*(6-j))))));
  const [C0,D0,E0]=[271772074279126736580n,759407019371064967n,291803558458345998n].map(x=>F(x,10n**24n));
  const den=minus(F(1),E0);
  const [alpha,beta]=[div(E0,den),div(minus(C0,D0),den)];
  function score(v,takeUp){
    const x=plus(alpha,prodF([beta,K5,d0,F(1575,k),plus(F(1),div(v,ell))]));
    const d=x[0]+x[1];
    return (x[0]*10n**20n+(takeUp?d-1n:0n))/d;
  }
  const receipt=[score(part.old,true),score(lo,false),score(hi,true)].map(String);
  return {receipt,ell:fmt(ell),grid:roundParts.map(x=>String(x.scale)),phase:[seed.c,seed.d],k,t,actual:fmt(part.actual),weighted:fmt(wt),ceil:z,split:fmt(part.split),ind:fmt(part.ind),margins:{bound:fmt(cap),coarse:fmt(caps[0]),fine:fmt(caps[1]),excess:fmt(minus(plus(caps[0],caps[1]),cap))},gaps:[J.delta,G.delta],orbitRules:[J.compressed,G.compressed],linCeils:[ceil12(J.linear),ceil12(G.linear)]};
}
const sameN=[507953603,449176115].map(select);
const same=sameN.map(x=>[x.n,[x.c,x.d],x.k,total(x.counts.map(square))]);
A(JSON.stringify(same)===JSON.stringify([[507953603,[0,5],1341,86301],[449176115,[0,5],1341,86337]]));
const s=select(566731091);
const r=exact(s);
A(JSON.stringify(r.ceil)===JSON.stringify([75217916,85488999,85885204,285220982]));
A(r.weighted==="8443569536215234231674973/98767908235762305225436800000");
A(r.receipt.join(',')==='23279227734141280,23274252639802489,23274252639803387');
const q=range(4).map(i=>[0,105,63,168][i]);
const rect=q.map(u=>total(range(7).map(j=>Number(label(s.c,s.d,u,5*j,631)===2))));
A(rect[0]-rect[1]-rect[2]+rect[3]===1);

const extra = [169283315,530124059].map(n => {
  const x=exact(select(n));
  return [n,x.phase,x.k,x.ceil];
});
A(JSON.stringify(extra)===JSON.stringify([
  [169283315,[0,4],1264,[72202212,83461541,84009064,346408432]],
  [530124059,[0,2],1341,[75217567,85322305,85718510,270163475]]
]));
for(const [target,residue] of [[455,23],[347,131]]){
  const inWindow=(n,x4)=>x4<4*n&&4*n<=2*x4;
  A(target%216===residue);
  A(!inWindow(target,2*target-1)&&inWindow(target,2*target));
  A(inWindow(target,4*target-1)&&!inWindow(target,4*target));
  for(const x4 of [2*target-1,2*target,4*target-1,4*target]){
    const den=Math.floor((2*x4-4*residue)/864)-Math.floor((x4-4*residue)/864);
    const direct=range(Math.floor(x4/2)-Math.floor(x4/4))
      .filter(i=>(Math.floor(x4/4)+1+i)%216===residue).length;
    A(den===direct);
  }
}
console.log(JSON.stringify({
  sameMassDifferentSeparator:same,
  nativeScore:r,
  rectangleHits:rect,
  otherSeeds:extra,
  endpoints:"both residue slices and both half-open atoms passed"
},null,2));
