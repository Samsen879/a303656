const A=[9n,25n], mod=(x,m)=>(x%m+m)%m;
function pow(a,n,m) {
  let r=1n;
  for(a=mod(a,m);n;n>>=1n,a=a*a%m) if(n&1n) r=r*a%m;
  return r;
}
const memo=new Map();
function fac(n) {
  if(memo.has(n)) return memo.get(n);
  const z=n,f=[];
  for(let p=2n;p*p<=n;p+=p===2n?1n:2n) if(n%p===0n) {
    let e=0,m=1n;
    while(n%p===0n) {n/=p;e++;m*=p;}
    f.push([p,e,m]);
  }
  if(n>1n) f.push([n,1,n]);
  memo.set(z,f);return f;
}
function ord(a,q) {
  let r=q-1n;
  for(const [l] of fac(r)) while(r%l===0n&&pow(a,r/l,q)===1n) r/=l;
  return r;
}
const key=(a,p,d)=>[a,p,d].join(":");
const parts=k=>k.split(":");
const domain=k=>BigInt(parts(k)[1]);
const keys=(a,n)=>fac(n).flatMap(([p,e])=>
  Array.from({length:e},(_,d)=>key(a,p,d)));
const product=V=>V.reduce((s,k)=>s*domain(k),1n);

function crt(pairs) {
  let x=0n,M=1n;
  for(const [a,m] of pairs) {
    let [r,s,u,v]=[M,m,1n,0n];
    while(s) {
      const d=r/s;
      [r,s]=[s,r-d*s];
      [u,v]=[v,u-d*v];
    }
    if(r!==1n) throw Error("non-coprime CRT");
    x+=M*mod((a-x)*u,m);M*=m;
  }
  return [x,M];
}
function pinsFor(a,m,x) {
  const out=[];
  for(const [p,e] of fac(m)) {
    let y=x;
    for(let d=0;d<e;d++) {
      out.push([key(a,p,d),mod(y,p)]);
      y=(y-mod(y,p))/p;
    }
  }
  return out;
}
function exponent(a,n,d) {
  return crt(fac(n).map(([p,e,m])=>{
    let x=0n;
    for(let j=e-1;j>=0;j--) x=x*p+BigInt(d.get(key(a,p,j))??0);
    return [x,m];
  }))[0];
}

// input: [prime, optional explicit avoid-root boolean]
function repairPlan(rows, protectedDigits, enabled) {
  const blocked=new Set(protectedDigits), kept=new Set(), axes=new Map();

  function keep(t) {
    kept.add(t);
    if(t.avoid||t.D!==1) for(let a=0;a<2;a++)
      for(const k of keys(a,t.P[a])) blocked.add(k);
  }

  const privateAxis=(t,a)=>
    [0,1].every(d=>!blocked.has(key(a,t.q,d)));

  for(const t of rows) {
    const list=t.avoid?[]:[0,1].filter(a=>
      pow(A[a],t.R[a],t.q*t.q)!==1n);
    axes.set(t,list);
    if(!enabled||!list.length) keep(t);
  }

  let changed=true;
  while(changed) {
    changed=false;
    for(const t of rows) {
      if(!kept.has(t)&&!axes.get(t).some(a=>privateAxis(t,a))) {
        keep(t);
        changed=true;
      }
    }
  }

  const todo=rows.filter(t=>!kept.has(t))
    .map(t=>[t,axes.get(t).find(a=>privateAxis(t,a))])
    .sort(([t],[u])=>t.q<u.q?-1:1);
  return {blocked,kept,todo};
}

function backfill(n,plan,d,require) {
  for(const [t,a] of plan.todo) {
    const q=t.q,m=q**3n,x=mod(n,m);
    const R=t.R.map((r,b)=>{
      while(pow(A[b],r,m)!==1n) r*=q;
      for(const [p,e] of fac(r)) require(b,p,e);
      return r;
    });
    const k=key(a,q,0),l=key(a,q,1);
    if(plan.blocked.has(k)||plan.blocked.has(l))
      throw Error("protected write");
    require(a,q,2);

    const tag=(u,v)=>{
      d.set(k,u);
      d.set(l,v);
      return mod(A.reduce((s,b,i)=>
        s+pow(b,exponent(i,R[i],d),m),0n),m);
    };
    let h=tag(0n,0n);
    if(mod(x-h,q)===0n) {
      const c=mod((tag(1n,0n)-h)/q,q);
      const u=mod((x-h)/q*pow(c,q-2n,q),q);
      h=tag(u,0n);
      if(h===x) h=tag(u,1n);
      if(h===x||mod(x-h,q*q)!==0n) throw Error("repair failed");
    }
  }
}

function repairAudit(n,plan,w) {
  return plan.todo.map(([t,a])=>{
    const q=t.q,m=q**3n;
    const h=mod(n-pow(9n,w[0],m)-pow(25n,w[1],m),m);
    if(h%q===0n&&(h%(q*q)!==0n||h===0n))
      throw Error("bad repair witness");
    return [q,A[a],h%q===0n?2:0,mod(w[a],q*q)];
  });
}

function solve(n,r,input,pins=[],limit=1000000n,hybrid=false) {
  if(mod(n,216n)!==r) throw Error("target slice mismatch");
  const seen=new Set(), fixed=new Map();
  for(const [k,v] of pins) {
    const [a,p,d]=parts(k), l=BigInt(p);
    if(!["0","1"].includes(a)||fac(l).length!==1||fac(l)[0][0]!==l||
       !Number.isSafeInteger(Number(d))||Number(d)<0||k!==key(Number(a),l,Number(d))||
       v<0n||v>=l||(fixed.has(k)&&fixed.get(k)!==v))
      throw Error("inconsistent exponent pin");
    fixed.set(k,v);
  }
  const rows=[];
  for(const [q,avoid=false] of input) {
    if(q<7n||q%4n!==3n||fac(q)[0][0]!==q||seen.has(q))
      throw Error("bad row");
    seen.add(q);
    if(n%q!==0n) rows.push({q,avoid,R:A.map(a=>ord(a,q))});
  }

  const levels=[new Map(),new Map()];
  function require(a,p,e) {
    levels[a].set(p,Math.max(e,levels[a].get(p)??0));
  }
  for(const k of fixed.keys()) {
    const [a,p,d]=parts(k);
    require(Number(a),BigInt(p),Number(d)+1);
  }
  for(const t of rows) for(let a=0;a<2;a++)
    for(const [p,e] of fac(t.R[a])) require(a,p,e);
  for(const t of rows) {
    const q=t.q;
    t.D=t.avoid?1:Math.min(...A.map((a,i)=>{
      let w=1;
      while(pow(a,t.R[i],q**BigInt(w+1))===1n) w++;
      return w+(levels[i].get(q)??0);
    }));
    t.m=q**BigInt(t.D);
    t.P=A.map((a,i)=>{
      let u=t.R[i];
      while(pow(a,u,t.m)!==1n) u*=q;
      for(const [p,e] of fac(u)) require(i,p,e);
      return u;
    });
  }
  const period=levels.map(M=>
    [...M].reduce((s,[p,e])=>s*p**BigInt(e),1n));

  const plan=repairPlan(rows,fixed.keys(),hybrid);
  const removed=plan.todo.map(([t,a])=>[t.q,A[a]]);
  let peak=1, initial=0, steps=0;
  const size=V=>{
    const s=product(V);
    if(s>limit||s>2147483647n) throw "resource_limit";
    peak=Math.max(peak,Number(s));
    return Number(s);
  };
  function decode(V,i,d) {
    for(const k of V) {
      const p=Number(domain(k));
      d.set(k,i%p);i=Math.floor(i/p);
    }
  }
  function index(V,d) {
    let i=0;
    for(let j=V.length-1;j>=0;j--)
      i=i*Number(domain(V[j]))+(d.get(V[j])??0);
    return i;
  }

  let F=[];
  const d=new Map();
  const report=status=>({status,period,initial,peak,steps});
  try {
    for(const [k,v] of fixed) {
      const f=new Uint8Array(size([k]));
      f[Number(v)]=1;
      F.push({V:[k],f});initial+=f.length;
    }
    for(const t of plan.kept) {
      if(!t.avoid&&t.D===1) continue;
      const B=t.P.map((m,a)=>keys(a,m)),V=B.flat(),len=size(V);
      const v=B.map((H,a)=>Array.from({length:Number(t.P[a])},(_,i)=>{
        decode(H,i,d);
        return pow(A[a],exponent(a,t.P[a],d),t.m);
      }));
      const f=new Uint8Array(len);
      let k=0,x=mod(n,t.m);
      for(const b of v[1]) for(const a of v[0]) {
        let h=mod(x-a-b,t.m),e=0;
        while(e<t.D&&h%t.q===0n) {h/=t.q;e++;}
        f[k++]=Number(t.avoid?e===0:(e===t.D||e%2===0));
      }
      F.push({V,f});initial+=len;
    }

    const trace=[];
    while(F.length) {
      const all=[...new Set(F.flatMap(t=>t.V))];
      if(!all.length) {
        if(F.some(t=>!t.f[0])) return report("extinct");
        break;
      }
      let best;
      for(const k of all) {
        const bucket=F.filter(t=>t.V.includes(k));
        const U=[...new Set(bucket.flatMap(t=>t.V))].filter(v=>v!==k);
        const s=product(U)*domain(k);
        if(!best||s<best.s) best={k,bucket,U,s};
      }
      const {k,bucket,U}=best;
      size([...U,k]);
      const f=new Uint8Array(size(U)), choice=new Int32Array(f.length);
      choice.fill(-1);
      let live=0;
      for(let i=0;i<f.length;i++) {
        decode(U,i,d);
        for(let v=0;v<Number(domain(k));v++) {
          d.set(k,v);
          if(bucket.every(t=>t.f[index(t.V,d)])) {
            f[i]=1;choice[i]=v;live++;break;
          }
        }
      }
      steps++;
      if(!live) return report("extinct");
      F=F.filter(t=>!bucket.includes(t));
      if(live<f.length) F.push({V:U,f});
      trace.push({k,U,choice});
    }

    d.clear();
    for(const {k,U,choice} of trace.reverse()) {
      const v=choice[index(U,d)];
      if(v<0) throw Error("failed backtrack");
      d.set(k,v);
    }
    backfill(n,plan,d,require);
    const witnessPeriod=levels.map(M=>
      [...M].reduce((s,[p,e])=>s*p**BigInt(e),1n));
    const w=witnessPeriod.map((m,a)=>exponent(a,m,d));
    const repaired=repairAudit(n,plan,w);
    for(const t of rows) {
      let h=mod(n-pow(9n,w[0],t.m)-pow(25n,w[1],t.m),t.m),e=0;
      while(e<t.D&&h%t.q===0n) {h/=t.q;e++;}
      if(t.avoid?e!==0:(e<t.D&&e%2)) throw Error("bad witness");
    }
    for(const [k,v] of fixed)
      if(BigInt(d.get(k)??0)!==v) throw Error("bad pin");
    return {...report("live"),depth:rows.map(t=>[t.q,t.D]),witness:w,witnessPeriod,removed,repaired};
  } catch(e) {
    if(e==="resource_limit") return report(e);
    throw e;
  }
}

const show=x=>JSON.stringify(x,(_,v)=>typeof v==="bigint"?String(v):v);
const [n,Q]=crt([[71n,216n],[2n,49n],[2n,121n],[45n,1849n],[66n,947n]]);
console.log(show([n,Q,solve(n,71n,[7n,11n,43n,947n].map(q=>[q]))]));

const pinned=[...pinsFor(0,21n,3n),...pinsFor(1,21n,0n)];
console.log(show([solve(n,71n,[[7n]]),solve(n,71n,[[7n]],pinned)]));

let checks=0;
for(let x=0n;x<49n;x++) {
  const [m]=crt([[71n,216n],[x,49n],[2n,43n]]);
  for(const pin of [false,true]) {
    let brute=false;
    for(let i=0n;i<21n;i++) for(let j=0n;j<21n;j++) {
      if(pin&&(i!==3n||j!==0n)) continue;
      const h=mod(x-pow(9n,i,49n)-pow(25n,j,49n),49n);
      brute ||= h===0n||h%7n!==0n;
    }
    const got=solve(m,71n,[[7n],[43n]],pin?pinned:[]).status;
    const mixed=solve(m,71n,[[7n],[43n]],pin?pinned:[],1000000n,true).status;
    if(mixed!==got) throw Error("hybrid mismatch");
    if(got!==(brute?"live":"extinct")) throw Error("oracle mismatch");
    checks++;
  }
}
console.log("oracle checks",checks);

{
const n=1508477111n;
const main=[[7n],[11n],[43n],[947n],[1583n,true]];
const fixed=[...pinsFor(0,129n,0n),...pinsFor(1,903n,0n)];
const wrong=[...fixed,...pinsFor(0,49n,0n)];

for(const [name,panel,pins,cap,h] of [
  ["base",main,[],1000000n,false],
  ["hybrid",main,[],1000000n,true],
  ["budget base",main,[],100000n,false],
  ["budget hybrid",main,[],100000n,true],
  ["boundary",[[7n],[43n]],fixed,1000000n,true],
  ["forced overwrite",[[7n],[43n]],wrong,1000000n,true]
]) {
  const u=solve(n,71n,panel,pins,cap,h);
  console.log(show([name,u.status,u.initial,u.peak,u.steps,
                    u.removed??[],u.repaired??[],u.witness??[]]));
}
}
