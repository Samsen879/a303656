import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const names = ["axes.json", "arithmetic.json", "receipt.json"];
const raw = Object.fromEntries(names.map(n => [n, readFileSync(n, "utf8")]));
const sha = s => createHash("sha256").update(s, "utf8").digest("hex");

function replay(raw, sha) {
  const ok = (x, where) => { if (!x) throw Error(where); };
  const inspect = (name, pin) => {
    ok(sha(raw[name]) === pin, name + " byte pin");
    return JSON.parse(raw[name].replace(
      /"(?:\\.|[^"\\])*"|-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?/g,
      s => s[0] === '"' ? s : JSON.stringify(s)));
  };
  const axes = inspect("axes.json",
    "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88");
  const stock = inspect("arithmetic.json",
    "92a27a16c98a890324fc1fb7537c0d8356c547b98771676234fa2436f32fffb0");
  const signed = inspect("receipt.json",
    "ae3ea0c907d697d39cb731cfcfa0e4a9db849687ea1193c86b031d6777b7b805");
  const z = BigInt, mod = (x,m) => (x%m+m)%m;
  const h = j => 3n**z(j)+1n;
  function exact(a,b){ok(a%b===0n,"exact division");return a/b}
  function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a}
  function pow(a,n,m){let r=1n;a=mod(a,m);for(;n;n>>=1n){if(n&1n)r=r*a%m;a=a*a%m}return r}
  function phi(n){
    const fs=[2n,3n,17n,19n].filter(p=>n%p===0n);
    let a=1n,b=1n;
    for(let mask=0;mask<1<<fs.length;mask++){
      let j=n,k=0;
      fs.forEach((p,i)=>{if(mask>>i&1){j/=p;k^=1}});
      if(k)b*=3n**j-1n;else a*=3n**j-1n;
    }
    return exact(a,b);
  }
  function isqrt(n){let x=1n<<z(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)/2n;if(y>=x)return x;x=y}}
  function prime(n){if(n%2n===0n)return n===2n;for(let s=3n;s*s<=n;s+=2n)if(n%s===0n)return false;return n>1n}
  const first = (L,r,m) => L+mod(r-L,m);
  const leg = (x,p) => {const y=pow(x,(p-1n)/2n,p);return y===p-1n?-1:Number(y)};

  const tags=[], g=3n**22610n, B=3n**92378n, A=(B-g)/2n,S=(B+g)/2n;
  const es=[20748n,45220n,13260n,184756n,15708n,20020n,12540n];
  const fs=[73n,1181n,29n,5501n,53n,956353n,5301533n];
  const inert=[7n,11n,19n,23n,31n,101399n];
  let C=0n;
  for(const row of axes){
    const a=z("0x"+row.a_hex), d=z(row.q)*3n**z(row.ell)*row.J.reduce((x,j)=>x*phi(z(j)),1n);
    const b=exact(A,a),t=exact(S,d),L=b-13n*a,T=t-13n*d;
    const x=exact(3n*L+2n*T,26n),y=exact(3n*T-2n*L,26n);
    const U=exact(169n*(a*a+d*d)+b*b+t*t,26n);
    const ga=([r,s],[t,v])=>[r+t,s+v], gn=([r,s])=>r*r+s*s;
    const gp=([r,s],[t,v])=>[2n*(r*t-s*v),2n*(r*v+s*t)];
    const w=[x,y],wa=ga(w,[3n*a,-2n*a]),wb=ga(w,[2n*d,3n*d]);
    const wab=ga(wa,[2n*d,3n*d]),mi=gp(w,wab),pl=gp(wa,wb);
    ok(gn(mi)===U*U-B*B&&gn(pl)===U*U-g*g&&pl[0]-mi[0]===24n*a*d&&pl[1]-mi[1]===10n*a*d,"signed norms");
    ok(U>B&&U*U<=2n*B*B+25n&&U%64n===27n&&U%3n===2n&&sha(U.toString(16))===row.expected_U_hex_sha256,"receiver");
    for(let i=0;i<7;i++){
      for(let j=0;j<7;j++){
        const p=fs[j],n=p*p,x=mod(U*U-pow(3n,es[i],n),n);
        const marked=(((i+1)&(j+1)).toString(2).replace(/0/g,"").length%2)===1;
        ok(x!==0n&&(x%p===0n)===marked,"physical row");
      }
      for(const p of inert)ok(U*U%p!==pow(3n,es[i],p),"inert");
    }
    const tag=U%2n**32n;tags.push(String(tag));if(tag===1694572635n)C=26n*(U-B);
  }
  ok(tags.join(",")==="1694572635,337744603","receiver tags");
  const H=phi(15504n)*exact(phi(139536n),5302369n), N=exact(S,g*H);
  const E=z(stock.F)*222241n,Q=exact(N,E), aa=g*Q, bb=13n*H*E;
  ok(E===9824664692498665570145013293200417n&&sha(N.toString(16))===
    "fa8f9ee0dae26a17c0e307ac75f6db880ac882a061b18f7157208551755d7fa2","literal quotient");
  const delta=[C-(aa-bb)**2n,C+52n*A-(aa-bb)**2n];
  const K=34226703361n, M=exact(h(4104)*h(72),h(1368)*h(216)*K);
  ok(M===z("0x"+stock.stock33_hex)&&gcd(M,exact(Q,M))===1n&&gcd(M,K)===1n,"literal M33");
  ok(h(4104)%M===0n&&gcd(M,h(1368)*h(216))===1n,"primitive order");

  const d=16416n,D=17n*d,phase=131329n,F=296728550909n;
  const [el,eu]=stock.e_inclusive.map(z),L=first((el+E-1n)/E,phase,D),U=eu/E-mod(eu/E-phase,D);
  const j1=signed.phase_inventory.find(x=>x.j==="1");
  const entry=j1.singletons.find(x=>x[0]==="191"&&x[1]==="33");
  ok(j1.phase_mod27==="1"&&j1.pair_lanes==="1"&&j1.plan_sha256===
    "432f154ed65d9e70bdd1ff502bc8c294495df3ce524601c1a6456c95a0ea8592","j1 lane");
  ok(L===z(entry[2])&&U===z(entry[3])&&L===616035366399731492266849n&&U===629284043240904691815553n,"signed endpoints");
  const rmax=U/first(F,1n,d), maximum=isqrt(U)-mod(isqrt(U)-1n,d);
  ok(rmax===2120739740544n&&maximum===793274242177n,"axis caps");

  const sieve=new Uint8Array(266669),primes=[];
  for(let n=2;n<sieve.length;n++)if(!sieve[n]){
    primes.push(n);for(let j=n*n;j<sieve.length;j+=n)sieve[j]=1;
  }
  let Wm=d,Wp=2n;
  for(const n of primes)if(n<=12000){
    const p=z(n);let a=p,b=p;
    while(a*p<=129187362n)a*=p;
    while(b*p<=1060369870272n)b*=p;
    Wm*=a;if(n!==2)Wp*=b;
  }
  const v=pow(2n,Wm,M), gaps=new Map();
  let position=1n,total=1n,prev=0,count=0;
  for(const p of primes)if(12000<p&&p<=266649){
    const gap=p-prev;if(!gaps.has(gap))gaps.set(gap,pow(v,z(gap),M));
    position=position*gaps.get(gap)%M;total=total*(position-1n)%M;prev=p;count++;
  }
  const floorOrder=z(primes.find(p=>p>266649));
  ok(count===21923&&floorOrder===266663n&&gcd(v-1n,M)===1n&&gcd(total,M)===1n&&total%2n**64n===10514435813753812691n,"minus order floor");
  const cs=[];
  for(let c=160;c<=181;c++)if(c%2&&c%17&&primes.filter(p=>p>=5&&p<=c&&c%p===0).every(p=>delta.every(x=>leg(x,z(p))!==-1)))cs.push(c);
  ok(cs.join(",")==="169,171,175","common coefficients");
  const caps=cs.map(c=>{const h=d*z(c),p=1n+h*floorOrder;return (U/p-p)/h});
  ok(caps.join(",")==="39939,32809,19275","plus label cap");
  const labels=primes.filter(p=>p>12000&&p<=Number(caps[0])&&delta.every(x=>leg(x,z(p))!==-1));
  ok(labels.length===700&&labels[0]===12041&&labels.at(-1)===39901,"label inventory");

  function ring(m){
    const zero=[0n,0n],one=[1n,0n],two=[2n,0n];
    const add=(a,b)=>a.map((x,i)=>mod(x+b[i],m)),sub=(a,b)=>a.map((x,i)=>mod(x-b[i],m));
    const mul=([a,b],[c,d])=>[mod(a*c+3n*b*d,m),mod(a*d+b*c,m)];
    const norm=([a,b])=>mod(a*a-3n*b*b,m);
    function V(T,n){let a=two,b=T;for(const k of n.toString(2)){
      const c=sub(mul(a,b),T);
      if(k==="0"){a=sub(mul(a,a),two);b=c}else{a=c;b=sub(mul(b,b),two)}
    }return a}
    const alpha=V([m-4n,m-2n],Wp),base=sub(alpha,two);
    function Dodd(n){let a=zero,b=one;for(const k of ((n+1n)/2n).toString(2)){
      const aa=mul(a,a),bb=mul(b,b),ab=mul(a,b);
      a=add(mul(alpha,aa),add(ab,ab));b=sub(bb,aa);
      if(k==="1"){const c=add(mul(alpha,a),b);b=sub(zero,a);a=c}
    }return sub(a,b)}
    return {one,two,sub,mul,norm,V,alpha,base,Dodd};
  }
  function fold(m){
    const {one,mul,norm,V,sub,alpha,base,two,Dodd}=ring(m);
    let x=one,y=one,k=one;
    for(const i of labels){
      const p=z(i),a=sub(V(alpha,p),two),b=Dodd(p);
      ok(a.join(",")===mul(base,mul(b,b)).join(","),"pointwise torus identity");
      x=mul(x,a);y=mul(y,b);k=mul(k,base);
    }
    ok(x.join(",")===mul(k,mul(y,y)).join(","),"whole torus identity");
    return {alpha,base:norm(base),raw:norm(x),reduced:norm(y)};
  }
  const f=fold(M), j=fold(K);
  ok([f.base,f.raw,f.reduced].every(x=>gcd(x,M)===1n),"M33 torus gcd");
  ok(f.raw%2n**64n===5511176072143391284n&&f.reduced%2n**64n===7576992762758471607n,"torus residues");
  ok(j.alpha.join(",")==="2,0"&&gcd(j.raw,K)===K&&gcd(j.reduced,K)===1n,"stripped cofactor adverse");

  const examples=[
    [700820889697n,879415757569n,286519n,6696331n,12281n,4793n*5953n,
      2705834385827057349467594317631508689944137231169540062256n],
    [379236965473n,1625272006177n,344801n,362657n,15739n,61n*313n*631n,
      2498314495244950304899250937716921124370735665264489412044n]
  ];
  for(const [p,q,l,m,label,s,adverse] of examples){
    const u=p*q;
    ok([p,q,l,m,label].every(prime)&&L<=u&&u<=U&&u%D===phase&&E*u%32n===1n&&p<q,"physical adverse");
    ok((q+1n)%(2n*l)!==0n&&(p+1n)%(2n*m)!==0n&&gcd(u,M)===1n&&N%(E*u)===adverse,"nonreuse adverse");
    ok(pow(2n,Wm,p)!==1n&&pow(2n,Wm*l,p)===1n&&pow(2n,Wm,q)!==1n&&pow(2n,Wm*m,q)===1n,"adverse minus orders");
    ok(p%64n===33n&&pow(3n,(p-1n)/4n,p)===p-1n&&(p+1n)/2n===label*s&&labels.includes(Number(label)),"adverse plus order");
    const R=ring(p);
    ok(R.alpha.join(",")!=="2,0"&&R.V(R.alpha,label).join(",")==="2,0","active adverse torus");
    for(const r of [11n,23n,37n,61n]){
      const t=mod(aa*pow(u,r-2n,r)-bb*u,r);
      ok(leg(C-t*t,r)!==-1&&leg(C+52n*A-t*t,r)!==-1,"adverse trace masks");
    }
  }
  ok(M>=F**106n&&M<F**107n,"distinct-label capacity");
  return "PASS shared labels; raw/reduced unit; two signed controls; distinct-label capacity 106";
}

console.log(replay(raw, sha));
