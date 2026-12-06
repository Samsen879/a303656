const A=[9n,25n];
const mod=(x,m)=>(x%m+m)%m;
function pow(a,n,m) {
  let r=1n;
  for(a=mod(a,m);n;n>>=1n,a=a*a%m) if(n&1n) r=r*a%m;
  return r;
}
const fc=new Map();
function factors(n) {
  if(fc.has(n)) return fc.get(n);
  const z=n, f=[];
  for(let p=2n;p*p<=n;p+=p===2n?1n:2n) if(n%p===0n) {
    let e=0,m=1n;
    while(n%p===0n) {n/=p;e++;m*=p;}
    f.push([p,e,m]);
  }
  if(n>1n) f.push([n,1,n]);
  fc.set(z,f);
  return f;
}
function ord(a,p) {
  let r=p-1n;
  for(const [l] of factors(r))
    while(r%l===0n && pow(a,r/l,p)===1n) r/=l;
  return r;
}
function lift(a,r,q,k) {
  const m=q**BigInt(k);
  while(pow(a,r,m)!==1n) r*=q;
  return r;
}
const key=(a,p,d)=>[a,p,d].join(":");
const base=k=>BigInt(k.split(":")[1]);
const keys=(a,n)=>factors(n).flatMap(([p,e])=>
  Array.from({length:e},(_,d)=>key(a,p,d)));
const gcd=(a,b)=>b?gcd(b,a%b):a;
const lcm=(a,b)=>a/gcd(a,b)*b;
function exponent(a,n,get) {
  let x=0n,M=1n;
  for(const [p,e,m] of factors(n)) {
    let y=0n;
    for(let d=e-1;d>=0;d--) y=y*p+get(key(a,p,d));
    x+=M*mod((y-x)*pow(M,m-m/p-1n,m),m);
    M*=m;
  }
  return x;
}

function compile(input) {
  const seen=new Set(), rows=[];
  for(const [p0,x0,avoid=false] of input) {
    for(const v of [p0,x0]) if(typeof v==="number"&&!Number.isSafeInteger(v))
      throw Error("use a decimal string for large inputs");
    const q=BigInt(p0),x=BigInt(x0);
    if(q<7n||q%4n!==3n||factors(q)[0][2]!==q||
       factors(q)[0][1]!==1||seen.has(q)) throw Error("bad prime");
    seen.add(q);
    if(x%q===0n) continue;
    const r=A.map(a=>ord(a,q));
    const axis=A.findIndex((a,i)=>pow(a,r[i],q*q)!==1n);
    rows.push({q,x,r,avoid,repair:!avoid&&axis>=0,axis});
  }
  rows.sort((a,b)=>a.q<b.q?-1:1);
  const owners=new Map();
  const expand=ks=>new Set(ks.flatMap(k=>
    owners.has(k)?[...owners.get(k).deps]:[k]));
  for(const o of rows.filter(o=>o.repair)) {
    o.own=[0,1].map(d=>key(o.axis,o.q,d));
    o.r3=A.map((a,i)=>lift(a,o.r[i],o.q,3));
    o.deps=expand(o.r3.flatMap((r,i)=>keys(i,r))
                       .filter(k=>!o.own.includes(k)));
    for(const k of o.own) owners.set(k,o);
  }
  const events=rows.filter(o=>!o.repair);
  for(const o of events) {
    o.raw=o.r.flatMap((r,i)=>keys(i,r));
    o.deps=expand(o.raw);
  }

  function evaluator(values) {
    const memo=new Map();
    const label=(r,m,get)=>mod(A.reduce((s,a,i)=>
      s+pow(a,exponent(i,r[i],get),m),0n),m);
    function get(k) {
      if(!owners.has(k)) return values.get(k)??0n;
      const o=owners.get(k);
      if(!memo.has(o)) {
        const q=o.q,m=q**3n,x=mod(o.x,m);
        const t=(u,v)=>label(o.r3,m,k=>k===o.own[0]?u:
                                            k===o.own[1]?v:get(k));
        const s=t(0n,0n);
        let u=0n,v=0n;
        if(mod(s-x,q)===0n) {
          const c=mod((t(1n,0n)-s)/q,q);
          u=mod((x-s)/q*pow(c,q-2n,q),q);
          v=t(u,0n)===x?1n:0n;
          if(mod(t(u,v)-x,q*q)!==0n||t(u,v)===x) throw Error("repair");
        }
        memo.set(o,[u,v]);
      }
      return memo.get(o)[o.own.indexOf(k)];
    }
    return o=>label(o.r,o.q,get);
  }

  function screen(fixed=new Map(),limit=100000n) {
    for(const [k,v] of fixed)
      if(owners.has(k)||v<0n||v>=base(k)) throw Error("not a free digit");
    const D=events.map(o=>[...o.deps].filter(k=>!fixed.has(k)));
    const N=D.map((ds,i)=>D.flatMap((ts,j)=>j!==i&&
      ds.some(k=>ts.includes(k))?[j]:[]));
    const caps=events.map((o,i)=>{
      const indirect=expand(o.raw.filter(k=>owners.has(k)));
      const M=o.r.map((r,a)=>keys(a,r).filter(k=>
        !owners.has(k)&&!fixed.has(k)&&!indirect.has(k))
        .reduce((n,k)=>n*base(k),1n)).reduce((a,b)=>a>b?a:b);
      const size=D[i].reduce((n,k)=>n*base(k),1n);
      if(size>limit) return [1n,M];
      const values=new Map(fixed);
      let bad=0n;
      function visit(j) {
        if(j===D[i].length) {
          bad+=BigInt(evaluator(values)(o)===mod(o.x,o.q));
          return;
        }
        const k=D[i][j];
        for(let v=0n;v<base(k);v++) {values.set(k,v);visit(j+1);}
      }
      visit(0);
      return bad*M<=size?[bad,size]:[1n,M];
    });
    const K=N.map(ns=>BigInt(ns.length+2));
    const certified=caps.every(([a,b],i)=>{
      let L=a*K[i],R=b;
      for(const j of N[i]) {L*=K[j]; R*=K[j]-1n;}
      return L<=R;
    });
    return {certified,D,N,caps,K};
  }

  function exact() {
    for(const o of rows) {
      const q=o.q;
      const d=o.r.map((r,a)=>{
        let w=1,e=0;
        while(pow(A[a],r,q**BigInt(w+1))===1n) w++;
        for(const t of rows) if(t!==o)
          e=Math.max(e,factors(t.r[a]).find(([p])=>p===q)?.[1]??0);
        return w+e;
      });
      o.d=o.avoid?1:Math.min(...d);
      o.m=q**BigInt(o.d);
      o.period=A.map((a,i)=>lift(a,o.r[i],q,o.d));
    }
    const L=A.map((_,a)=>rows.reduce((m,o)=>lcm(m,o.period[a]),1n));
    const depth=rows.map(o=>[o.q,o.d]);
    function ok(i,j,o) {
      let v=mod(o.x-pow(9n,i,o.m)-pow(25n,j,o.m),o.m),d=0;
      if(o.avoid) return v!==0n;
      while(d<o.d && v%o.q===0n) {v/=o.q; d++;}
      return d===o.d||d%2===0;
    }
    for(let i=0n;i<L[0];i++) for(let j=0n;j<L[1];j++)
      if(rows.every(o=>ok(i,j,o))) return {status:"live",L,depth,witness:[i,j]};
    return {status:"extinct",L,depth};
  }
  return {events,screen,exact};
}

const show=x=>JSON.stringify(x,(_,v)=>typeof v==="bigint"?String(v):v);
const c=compile([[7,1],[43,45],[431,66,true],[947,508,true]]);
const pivot=key(1,43,0);
const fixed=new Map(c.events.flatMap(o=>[...o.deps]
  .filter(k=>k!==pivot).map(k=>[k,0n])));
const s=c.screen(fixed);
console.log(show([c.events[0].raw.includes("1:7:0"),
                  c.events[0].deps.has("1:7:0"),s.D,s.N,s.caps,s.K,s.certified]));

const b=compile([[11,123],[683,2,true]]);
const z=new Map([...b.events[0].deps].map(k=>[k,0n]));
const t=b.screen(z);
console.log(show([t.caps,t.certified,b.exact()]));

const native=compile([[7,2],[11,123],[43,45]]);
console.log(show(native.exact()));
