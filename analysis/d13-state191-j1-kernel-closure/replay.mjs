import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";

const source=readFileSync("shared-replay.mjs","utf8");
const want="aa63bd6285de89f3d047b4f82871d9434ebaf9292e535e49b79ca6e048804aba";
const marker='  return "PASS shared labels; raw/reduced unit; two signed controls; distinct-label capacity 106";';
if(createHash("sha256").update(source).digest("hex")!==want||source.split(marker).length!==2)
  throw Error("unexpected predecessor replay");
const add=`
  const kernelPrimes=[5n,7n,13n,41n,47n,67n,71n];
  const sqrt=n=>n===0n?0n:isqrt(n);
  let kernels=[1n];
  for(const p of kernelPrimes) kernels=kernels.concat(kernels.map(k=>p*k).filter(k=>k<=19969n));
  ok(kernels.length===50,"all bounded squarefree kernels");
  function lift(c,s,role){
    const dc=d*c, shift=2n*dc*s;
    let lo=(isqrt(shift*shift+4n*L)-shift)/2n;
    if(lo*(lo+shift)<L) lo++;
    if(lo<1n+dc*floorOrder)lo=1n+dc*floorOrder;
    const hi=(isqrt(shift*shift+4n*U)-shift)/2n;
    let r=1n+dc, step=2n*dc;
    // Small exact inverses by Bezout, valid even for composite s.
    const inv=(a,b)=>{
      const m=b;
      let x=1n,y=0n;
      while(b){const k=a/b;[a,b]=[b,a-k*b];[x,y]=[y,x-k*y]}
      ok(a===1n,"invertible CRT modulus");
      return mod(x,m);
    };
    r+=step*mod((-1n-r)*inv(step,s),s); step*=s;
    r+=step*mod((role-r)*inv(step,17n),17n);step*=17n;
    const hit=first(lo,r,step);
    ok(hit%(2n*dc)===1n+dc&&hit%(2n*s)===2n*s-1n&&hit%17n===role,"exact three-way CRT");
    return [lo,hi,hit];
  }
  const counted=[0,0,0,0], rows=[];
  for(const c of [169n,171n,175n]){
    const dc=d*c, p0=1n+dc*floorOrder, cap=(U/p0-p0)/(2n*dc);
    for(const role of [8n,9n]) for(const k of kernels){
      if(k>cap) continue;
      const lo=sqrt((cap/2n)/k)+1n,hi=sqrt(cap/k);
      for(let r=1n;r<17n;r++){
        if(mod(2n*dc*k*r*r,17n)!==mod(17n-2n*role,17n))continue;
        const odd=r%2n?r:r+17n;
        for(let t=first(lo,odd,34n);t<=hi;t+=34n){
          counted[0]++;
          const s=k*t*t;
          if(gcd(s,dc)!==1n)continue;
          counted[1]++;
          const supp=primes.filter(p=>z(p)<=s&&s%z(p)===0n).map(z);
          if(supp.some(p=>delta.some(x=>leg(x,p)===-1)))continue;
          counted[2]++;
          const [left,right,hit]=lift(c,s,role);
          if(hit<=right)counted[3]++;
          rows.push([c,role,s,left,right,hit].join());
        }
      }
    }
  }
  ok(counted.join()==="17,8,6,0","exact stage counts");
  ok(rows.join(";")===[
    "169,8,15463,743151632805,751534303129,944453536417",
    "169,8,16415,740659059717,749040162718,1308270214369",
    "171,8,8405,761639771960,770031071324,1543820935969",
    "171,8,8575,761177042575,769568188799,868087158049",
    "171,9,15463,748559307169,751054198220,1522194760225",
    "175,9,6241,767154812897,775547696370,777256149601"
  ].join(";"),"six exact closed interval failures");
  const [lo,hi,p]=lift(171n,9697n,8n),q=p+2n*d*171n*9697n,u=p*q;
  ok(lo<=p&&p<=hi&&p===759282566689n&&q===813724162273n,"out-of-kernel in-cut projection");
  ok(L<=u&&u<=U&&u%D===phase&&E*u%32n===1n,"actual signed mask");
  ok((q-1n)/(d*171n)===7n*41411n&&q%11n===0n&&gcd(u,M)===1n&&N%(E*u)!==0n,"exact nonwitness reasons");
  return "PASS: 50 squarefree kernels, 17 role addresses, six square-compatible, zero in-cut lifts; out-of-kernel adverse verified.";
`;
const executable=source.replace(marker,add).replace(/^import .*;\n/gm,"");
new Function("readFileSync","createHash",executable)(readFileSync,createHash);
