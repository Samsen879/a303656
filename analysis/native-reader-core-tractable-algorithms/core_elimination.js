function check(ok) { if (!ok) throw Error("certificate"); }
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
const lcm=(a,b)=>a/gcd(a,b)*b;
function pow(a,n,p) {
  let z=1n;
  for(a%=p;n;n>>=1n,a=a*a%p) if(n&1n) z=z*a%p;
  return z;
}
function order(a,p) {
  let z=1n;
  for(let j=1n;j<p;j++) {
    z=z*a%p;
    if(z===1n) return j;
  }
  throw Error("order");
}
function layers(n) {
  const out=[];
  for(let q=2n;q*q<=n;q++) {
    let j=0;
    while(n%q===0n) { n/=q; out.push([q,++j]); }
  }
  if(n>1n) out.push([n,1]);
  return out;
}
const P=[7n,19n,31n,11n,71n];
const Q=[43n,127n,211n,271n,379n,631n,883n,4159n,34651n];
const O=new Map([...P,...Q].map(p=>{
  for(let q=2n;q*q<=p;q++) check(p%q!==0n);
  return [p,[order(9n,p),order(pow(5n,18n,p),p)]];
}));
function period(S) {
  return S.reduce(([a,b],p)=>[lcm(a,O.get(p)[0]),lcm(b,O.get(p)[1])],
                  [1n,1n]);
}
const sequence=["1:3:1","1:7:1","0:3:3","0:11:1"];
const bit=i=>1n<<BigInt(i);
function masks(J) {
  let M=[0n];
  for(const j of J) M=M.concat(M.map(z=>z|bit(j)));
  return M;
}
function solve(S,E) {
  const base=period(E), groups=new Map();
  for(const p of S) for(let axis=0;axis<2;axis++)
    for(const [q,j] of layers(O.get(p)[axis]))
      if(base[axis]%(q**BigInt(j))!==0n) {
        const k=axis+":"+q+":"+j;
        if(!groups.has(k)) groups.set(k,{axis,q,rows:[]});
        groups.get(k).rows.push(p);
      }
  const G=sequence.filter(k=>groups.has(k)).map(k=>groups.get(k));
  check(G.length===groups.size);
  if(!G.length) return null;
  const D=period(S).reduce(lcm,1n), orig=[];
  for(const p of S) {
    const J=G.map((g,i)=>g.rows.includes(p)?i:-1).filter(i=>i>=0);
    if(!J.length) continue;
    const T=new Map();
    for(const z of masks(J)) {
      const d=[1n,1n];
      for(const j of J) if(z&bit(j)) d[G[j].axis]*=G[j].q;
      T.set(z,[z?D/(d[0]>d[1]?d[0]:d[1]):0n,0n]);
    }
    orig.push([J,T]);
  }
  let best=null, width=0;
  for(let force=0;force<G.length;force++) {
    let F=orig.slice();
    for(let x=0;x<G.length;x++) {
      const used=F.filter(([J])=>J.includes(x));
      F=F.filter(([J])=>!J.includes(x));
      const J=[...new Set(used.flatMap(([J])=>J))].filter(j=>j!==x);
      width=Math.max(width,J.length);
      const T=new Map();
      for(const z of masks(J)) {
        let bestHere=null;
        for(const on of x===force?[1]:[0,1]) {
          const row=z|(on?bit(x):0n);
          let c=0n, trace=on?bit(x):0n;
          for(const [scope,table] of used) {
            const key=scope.reduce((a,j)=>a|(row&bit(j)),0n);
            const [v,t]=table.get(key);
            c+=v; trace|=t;
          }
          if(bestHere===null||c<bestHere[0]) bestHere=[c,trace];
        }
        T.set(z,bestHere);
      }
      F.push([J,T]);
    }
    let c=0n, trace=0n;
    for(const [J,T] of F) {
      check(!J.length);
      const [v,t]=T.get(0n); c+=v; trace|=t;
    }
    if(best===null||c<best[0]) best=[c,trace];
  }
  const [c,trace]=best;
  const B=S.filter(p=>G.some((g,i)=>(trace&bit(i))&&g.rows.includes(p)));
  return [c,D,B,width];
}
function peel(E,expected) {
  let S=Q.filter(p=>!E.includes(p)), steps=[];
  while(S.length) {
    const result=solve(S,E);
    if(!result) break;
    const [c,D,B,w]=result, g=gcd(c,D);
    steps.push([String(c/g)+"/"+String(D/g),B.map(Number),w]);
    if(c>=D) break;
    S=S.filter(p=>!B.includes(p));
  }
  check(S.map(Number).join()===expected.join());
  console.log(JSON.stringify({steps,core:S.map(Number)}));
}
peel(P,[]);
peel([...P,271n],[]);
peel([...P,271n,4159n],[43,127,211,379,631,883,34651]);
