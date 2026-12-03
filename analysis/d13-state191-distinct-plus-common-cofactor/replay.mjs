import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";

// The prior verifier authenticates the axes, stock and signed cut
// before control reaches this fixed audit insertion point.
const ancestor = readFileSync("shared-replay.mjs","utf8");
const digest = s => createHash("sha256").update(s,"utf8").digest("hex");
const marker = '  return "PASS shared labels; raw/reduced unit; two signed controls; distinct-label capacity 106";';
const add = `
  const width = U-L, gapFactor = isqrt(4n*L-1n)+1n;
  const expectedRows = [
    [169n,19969n,18523818n,90n,[10n,7n]],
    [171n,16404n,22816366n,89n,[7n,10n]],
    [175n,9637n,39746263n,87n,[15n,2n]]
  ];
  for(const [c,cap,low,unique,roles] of expectedRows) {
    const dc=d*c, p0=1n+dc*floorOrder, qmax=U/p0;
    ok((qmax-p0)/(2n*dc)===cap,"height cap for s times j");
    ok((p0+2n*cap)/(2n*cap)===low && low>(qmax-1n)/dc,"separated large-label floor");
    ok(width/(34n*dc*gapFactor)+1n===unique,"owner CRT uniqueness");
    ok(34n*dc*unique*gapFactor>width,"strict separation");
    for(let direction=0;direction<2;direction++){
      const residues = Array.from({length:17},(_,j)=>BigInt(j))
        .filter(s=>mod(2n*dc*s,17n)===(direction===0?1n:16n));
      ok(residues.length===1&&residues[0]===roles[direction],"opposite signed mod-17 roles");
    }
  }
  const controlRows=[
    [296977472929n,2076197889889n,[[1,1],[-1,1]]],
    [296876678689n,2103764950369n,[[1,-1],[1,-1]]]
  ];
  const torus=ring(M);
  for(const [p,q,expected] of controlRows){
    const s=5n, u=p*q, shift=q-p;
    const lp=exact(p-1n,d), lq=exact(q-1n,d), j=exact(lq-lp,2n*s);
    const lam=exact(p+1n,2n*s), mu=exact(q+1n,2n*s);
    ok([p,q,lp,lq,lam,mu].every(prime)&&p<q&&j>0n,"prime projected factors and labels");
    ok(gcd(s,d)===1n&&mu-lam===d*j&&shift===2n*d*s*j,"coupled gap");
    ok(L<=u&&u<=U&&u%D===phase&&E*u%32n===1n&&N%(E*u)!==0n,"original cuts and stock adverse");
    ok(p%17n+q%17n===17n&&(p%17n===8n||p%17n===9n),"physical roles");
    ok((q+1n)%(2n*lp)!==0n&&(p+1n)%(2n*lq)!==0n,"original nonreuse");
    for(const [i,x,r] of [[0,1n-shift,lam],[1,1n+shift,mu]]){
      ok(mod(u,r)===mod(x,r),"opposite shift congruence");
      const values=[C,C+52n*A].map(K=>leg(mod(K*x*x-(aa-bb*x*x)**2n,r),r));
      ok(values.join()===expected[i].join(),"four original cleared square characters");
      const [f0,f1]=torus.Dodd(r);
      ok(gcd(gcd(M,f0),f1)===1n,"exact reduced torus owner stock");
      ok(torus.sub(torus.V(torus.alpha,r),torus.two).join()===torus.mul(torus.base,torus.mul([f0,f1],[f0,f1])).join(),"direct and reduced torus");
    }
    if(p%17n===9n) for(const r of [11n,23n,37n,61n]){
      const t=mod(aa*pow(u,r-2n,r)-bb*u,r);
      ok(leg(C-t*t,r)!==-1&&leg(C+52n*A-t*t,r)!==-1,"second control passes old small-prime tests");
    }
  }
  return "PASS distinct-label equal-smooth-cofactor caps, both physical directions, four genuine torus-stock controls";
`;
const wanted = "aa63bd6285de89f3d047b4f82871d9434ebaf9292e535e49b79ca6e048804aba";
if(digest(ancestor)!==wanted || ancestor.split(marker).length!==2) throw Error("unexpected predecessor replay");
// The pinned predecessor has only these two static built-in imports.
const executable = ancestor.replace(marker,add).replace(/^import .*;\n/gm,"");
new Function("readFileSync","createHash",executable)(readFileSync,createHash);
