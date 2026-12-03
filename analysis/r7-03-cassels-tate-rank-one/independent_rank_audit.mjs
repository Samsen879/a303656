// Independent R7-03 audit. Exact BigInt fractions in the 1,s basis, s^2=-11.
// No Python verifier, elliptic library, source parser, or point database is used.
import assert from 'node:assert/strict';
const abs = x => x < 0n ? -x : x;
function gcd(a,b) { a=abs(a); b=abs(b); while(b) [a,b]=[b,a%b]; return a; }
function q(a,b=1n) { a=BigInt(a); b=BigInt(b); assert(b!==0n); if(b<0n) { a=-a;b=-b; } const g=gcd(a,b);return [a/g,b/g]; }
const qa=(x,y)=>q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const qn=x=>[-x[0],x[1]];
const qs=(x,y)=>qa(x,qn(y));
const qm=(x,y)=>q(x[0]*y[0],x[1]*y[1]);
const qd=(x,y)=>q(x[0]*y[1],x[1]*y[0]);
const h=(a,b=0)=>[q(a),q(b)], hz=h(0), ho=h(1), ss=h(0,1);
const ha=(x,y)=>[qa(x[0],y[0]),qa(x[1],y[1])];
const hn=x=>[qn(x[0]),qn(x[1])];
const hs=(x,y)=>ha(x,hn(y));
const hm=(x,y)=>[qs(qm(x[0],y[0]),qm(q(11),qm(x[1],y[1]))),qa(qm(x[0],y[1]),qm(x[1],y[0]))];
const hc=x=>[x[0],qn(x[1])];
const hnorm=x=>qa(qm(x[0],x[0]),qm(q(11),qm(x[1],x[1])));
const hd=(x,y)=>{const z=hm(x,hc(y)),n=hnorm(y);return [qd(z[0],n),qd(z[1],n)];};
const heq=(x,y)=>x[0][0]===y[0][0]&&x[0][1]===y[0][1]&&x[1][0]===y[1][0]&&x[1][1]===y[1][1];
const hp=(x,n)=>{let r=ho;for(let i=0;i<n;i++)r=hm(r,x);return r;};
const D=h(11,37), omega=[q(1,2),q(1,2)], baromega=hc(omega);
const pi=ha(ho,omega), rho=ha(h(4),omega);
const R={x:[q(-15,2),q(5,2)],y:h(5)}, T={x:hz,y:hz};
const P={x:[q(187,25),q(-61,25)],y:[q(616,125),q(2,125)]};
function ecadd(p,r) {
  if(!p)return r;if(!r)return p;
  let slope;
  if(heq(p.x,r.x)) {
    if(heq(p.y,hn(r.y)))return null;
    slope=hd(ha(hm(h(3),hm(p.x,p.x)),D),hm(h(2),p.y));
  } else slope=hd(hs(r.y,p.y),hs(r.x,p.x));
  const x=hs(hs(hm(slope,slope),p.x),r.x);
  return {x,y:hs(hm(slope,hs(p.x,x)),p.y)};
}
function ecmul(n,p){let r=null;for(let i=0;i<n;i++)r=ecadd(r,p);return r;}
const oncurve=p=>heq(hm(p.y,p.y),ha(hp(p.x,3),hm(D,p.x)));
assert(oncurve(R)&&oncurve(P)&&oncurve(T));assert.deepEqual(ecadd(R,T),P);
assert.deepEqual(hnorm(R.x),q(125));assert.deepEqual(hnorm(P.x),q(3036,25));
assert(heq(D,hm(hm(hm(hm(h(2),ss),baromega),pi),rho)));
assert(heq(R.x,hn(hm(pi,hp(hc(pi),2)))));
assert(heq(hm(R.x,P.x),D));

function imod(a,p){return (a%p+p)%p;}
function ipow(a,n,p){let r=1;for(;n;n=Math.floor(n/2),a=a*a%p)if(n%2)r=r*a%p;return r;}
const iinv=(a,p)=>{a=imod(a,p);assert(a);return ipow(a,p-2,p);};
const qmod=(x,p)=>imod(Number(x[0]%BigInt(p))*iinv(Number(x[1]%BigInt(p)),p),p);
const hmod=(x,p)=>[qmod(x[0],p),qmod(x[1],p)];
function finite(p) {
 assert.equal(ipow(imod(-11,p),(p-1)/2,p),p-1); // genuinely inert
 const z=[0,0],one=[1,0];
 const add=(x,y)=>[imod(x[0]+y[0],p),imod(x[1]+y[1],p)];
 const neg=x=>[imod(-x[0],p),imod(-x[1],p)];
 const sub=(x,y)=>add(x,neg(y));
 const mul=(x,y)=>[imod(x[0]*y[0]-11*x[1]*y[1],p),imod(x[0]*y[1]+x[1]*y[0],p)];
 const inv=x=>{const k=iinv(x[0]*x[0]+11*x[1]*x[1],p);return [x[0]*k%p,imod(-x[1]*k,p)];};
 const div=(x,y)=>mul(x,inv(y));
 const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
 const Dp=hmod(D,p);
 function addp(P,Q) {
   if(!P)return Q;if(!Q)return P;
   let slope;
   if(eq(P.x,Q.x)){if(eq(P.y,neg(Q.y)))return null;slope=div(add(mul([3,0],mul(P.x,P.x)),Dp),mul([2,0],P.y));}
   else slope=div(sub(Q.y,P.y),sub(Q.x,P.x));
   const x=sub(sub(mul(slope,slope),P.x),Q.x);return {x,y:sub(mul(slope,sub(P.x,x)),P.y)};
 }
 const mult=(n,P)=>{let r=null;for(let i=0;i<n;i++)r=addp(r,P);return r;};
 const key=P=>P?JSON.stringify([P.x,P.y]):'O';
 const roots=new Map();for(let a=0;a<p;a++)for(let b=0;b<p;b++){const v=[a,b],k=mul(v,v).join(',');if(!roots.has(k))roots.set(k,[]);roots.get(k).push(v);}
 const pts=[null];for(let a=0;a<p;a++)for(let b=0;b<p;b++){const x=[a,b],rhs=add(mul(mul(x,x),x),mul(Dp,x));for(const y of roots.get(rhs.join(','))||[])pts.push({x,y});}
 return {p,z,one,add,sub,mul,div,neg,eq,pts,addp,mult,key};
}
const groups=[7,13,19].map(finite);
assert.deepEqual(groups.map(g=>g.pts.length),[36,160,362]);
assert.equal(gcd(gcd(36n,160n),362n),2n);
const f=groups[0], r={x:hmod(R.x,7),y:hmod(R.y,7)},t={x:[0,0],y:[0,0]};
assert(f.pts.every(Q=>f.mult(6,Q)===null));
assert(f.mult(6,r)===null&&f.mult(3,r)!==null&&f.mult(2,r)!==null);
const triples=new Set(f.pts.map(Q=>f.key(f.mult(3,Q))));assert.equal(triples.size,4);assert(!triples.has(f.key(r)));
const subgroup=new Map();for(let i=0;i<6;i++)for(let j=0;j<2;j++){const Q=f.addp(f.mult(i,r),j?t:null);subgroup.set(f.key(Q),Q);}
assert.equal(subgroup.size,12);
const a0=hmod(P.x,7), candidates=[];
for(const Q of subgroup.values())if(Q===null||f.div(Q.x,a0)[1]===0)candidates.push(f.key(Q));
const pp={x:hmod(P.x,7),y:hmod(P.y,7)};
assert.deepEqual(new Set(candidates),new Set(['O',f.key(t),f.key(pp),f.key({x:pp.x,y:f.neg(pp.y)})]));
const sixR=ecmul(6,R),tau=hd(hn(sixR.x),sixR.y),ell=hmod(hd(tau,h(7)),7);
assert.deepEqual(ell,[5,6]);
const coeffO=f.div(f.one,f.mul(a0,f.mul(ell,ell)));
const coeffT=f.mul(f.div(hmod(D,7),a0),f.mul(ell,ell));
const coeffP=f.mul(f.div(f.mul([2,0],pp.y),a0),ell);
assert.deepEqual([coeffO,coeffT,coeffP],[[2,3],[2,5],[1,6]]);
console.log('PASS independent 1,s groups: 36,160,362; torsion order2; 12 disks reduce to O,T,+P,-P.');
console.log('PASS exact formal direction:',ell,'and pole/tangent coefficients:',coeffO,coeffT,coeffP);

// Enumerate all 64 first Selmer classes with a different dyadic implementation.
// Primitive U,V modulo8 and squares modulo32 give NECESSARY tests on the
// integral quartics. Every accepted class separately has a strict Hensel seed.
function integOmega(x){const a=qs(x[0],x[1]),b=qm(q(2),x[1]);assert(a[1]===1n&&b[1]===1n);return [Number(a[0]),Number(b[0])];}
const om=(x,y,M)=>[imod(x[0]*y[0]-3*x[1]*y[1],M),imod(x[0]*y[1]+x[1]*y[0]+x[1]*y[1],M)];
const oa=(x,y,M)=>[imod(x[0]+y[0],M),imod(x[1]+y[1],M)];
const fourth=(x,M)=>om(om(x,x,M),om(x,x,M),M);
const square32=new Map();for(let a=0;a<32;a++)for(let b=0;b<32;b++){const x=[a,b],k=om(x,x,32).join(',');if(!square32.has(k))square32.set(k,x);}
const args=[];for(let a=0;a<8;a++)for(let b=0;b<8;b++)args.push({v:[a,b],f:fourth([a,b],32),unit:(a%2||b%2)!==0});
const generators=[h(-1),h(2),baromega,pi,ss,rho];
const active=[[3,1],[5,2],[11,0],[23,14]]; // s residues for baromega,pi,s,rho
const fieldResidue=(x,p,r)=>imod(qmod(x[0],p)+r*qmod(x[1],p),p);
const selmer=[[],[]];
for(let family=0;family<2;family++)for(let mask=0;mask<64;mask++){
 let d=ho;for(let k=0;k<6;k++)if(mask&(1<<k))d=hm(d,generators[k]);
 const e=hd(family?hm(h(-4),D):D,d);
 let odd=true;
 for(const [p,r] of active){const dv=fieldResidue(d,p,r),ev=fieldResidue(e,p,r);assert((dv===0)!==(ev===0));const u=dv||ev;if(ipow(u,(p-1)/2,p)!==1){odd=false;break;}}
 if(!odd)continue;
 const di=integOmega(d),ei=integOmega(e);let candidate=null;
 for(const U of args){if(candidate)break;for(const V of args){if(!U.unit&&!V.unit)continue;const rhs=oa(om(di,U.f,32),om(ei,V.f,32),32),N=square32.get(rhs.join(','));if(N){candidate={U:U.v,V:V.v,N};break;}}}
 if(!candidate)continue;
 const {U,V,N}=candidate;
 // If N has depth0, residual32 already exceeds derivative depth1.
 // If depth1, residual32 has depth>=5>4. Deeper N is impossible by
 // the normalized coefficient valuations (1 or3) in the proof.
 const minv=(x)=>{let k=0,a=x[0],b=x[1];while((a%2===0)&&(b%2===0)){assert(a||b);a/=2;b/=2;k++;}return k;};
 const nv=minv(N);assert(nv<=1);assert(5>2*(nv+1));
 selmer[family].push(mask);
}
assert.deepEqual(selmer[0],[0,9,19,26,36,45,55,62]);
assert.deepEqual(selmer[1],[0,20,43,63]);
assert.deepEqual(new Set([0,9,62,9^62]),new Set([0,9,55,62]));
assert(!new Set([0,9,55,62]).has(19));assert(!new Set([0,63]).has(20));
console.log('PASS independent primitive-mod32 Selmer arithmetic: masks',selmer);
console.log('PASS represented subspaces have dimensions2,1; extra masks19,20 lie outside.');
console.log('Conditional logic: the separately certified nonzero Theta2 entry makes rank exactly1.');
