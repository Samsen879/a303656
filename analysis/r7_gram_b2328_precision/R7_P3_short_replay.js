// Self-contained Node.js replay. No packages, files, or network.
const p=11n, M=p**9n, a=[1n,5n,25n,125n], b=[9n,81n,1n,729n], sg=[1n,1n,-1n,-1n];
const F=[[[20,1707536874,1198704868,705150287,1971832308,321174172,2035631400,753274126,450664621],[7,1751273744,983186929,2300482978,2052571540,2175083581,686869447,109313699,1062614498],[0,617727772,2171476023,480548903,1856404870,2106245603,2089381173,1242239603,2119138340],[87,1982835413,487163124,533,697410565,7139,890045024,1229129253,1748852809]],[[21,1325804197,2279577270,699531352,1280099331,154665709,1458834564,2188937311,1345698233],[2,1031065857,1809067924,329731242,1181657348,695989899,2173336418,1076812275,1894442913],[21,1252577105,1467411074,316632478,180708703,878669638,879410334,2082424036,674613357],[84,1235232182,854617723,331284820,84543718,1739815682,2355233782,638359579,1070505997]],[[19,1509376181,1427712626,1810373111,406591802,84432337,365417338,83731879,30863228],[8,1332207897,1202204248,1421150245,1515146886,1576887389,376245870,164558185,1059042094],[59,24910201,1191751048,1709412310,918993220,1368344923,1972676431,2301920577,221459766],[-64,2043442584,2131385622,367671201,2011304427,2046997095,1960262194,1948775664,238282275]],[[17,877293565,220945436,1087387786,188169949,244388199,2087202447,1429438098,1007827876],[6,1712355644,1068496104,2121796636,2268022756,405556316,62515134,1414818394,1018867190],[57,500967175,1894147740,935762434,1007783381,19548441,127645562,1607903902,1506236798],[-60,1373523773,638174695,37766794,369685589,1572170699,317234533,1743460928,1857225491]]];
const ball=[[1740,11915,10930,7656,2945,2497,5566,5324,0],[1722,11914,11313,14109,487,3058,7381,0,0],[1688,8537,3040,10078,13978,2926,8349,7986,0],[1362,6804,294,7,39,770,363,9317,0]];
const anchor=[[20,7,0,87],[21,2,21,84],[19,8,59,-64],[17,6,57,-60]];
function ok(x){if(!x)throw Error("certificate check failed")}
function mod(x,m=M){return (BigInt(x)%m+m)%m}
function cv(f,g){let h=Array(f.length+g.length-1).fill(0n);f.forEach((x,i)=>g.forEach((y,j)=>h[i+j]+=BigInt(x)*BigInt(y)));return h}
function sum(...parts){return Array.from({length:Math.max(...parts.map(q=>q[1].length))},(_,j)=>parts.reduce((s,[c,f])=>s+BigInt(c)*BigInt(f[j]||0),0n))}
function eq(f,g){return sum([1,f],[-1,g]).every(v=>mod(v)===0n)}
function sh(f,c){let r=f.map(BigInt);r[0]+=BigInt(c);return r}
function nm(f,g){return sum([1,cv(f,f)],[1,cv(g,g)])}
function canon(f){return f.map(x=>Number(mod(x)))}
const A=canon(sh(nm(F[0][0],F[0][1]),1)),B=canon(sh(nm(F[0][2],F[0][3]),9));
const C=canon(sum([1,cv(F[0][0],F[0][2])],[1,cv(F[0][1],F[0][3])]));
const Y=F.map(([u,v,w,z],i)=>{let y=sum([sg[i],cv(u,z)],[-sg[i],cv(v,w)]);ok(y.slice(9).every(x=>mod(x)===0n));return canon(y.slice(0,9))});
function check(d){
 ok(d.F.length===4 && d.A.length===17 && d.B.length===17 && d.C.length===17);
 ok(d.A[0]===450&&d.B[0]===7578&&d.C[0]===609);
 for(let i=0;i<4;i++){
  const [u,v,w,z]=d.F[i];ok(d.F[i].every((f,j)=>f.length===9&&f[0]===anchor[i][j]));
  ok(d.Y[i].length===9&&d.Y[i].every((x,j)=>mod(BigInt(x)-BigInt(ball[i][j]),p**4n)===0n));
  ok(eq(nm(u,v),sh(d.A,-a[i])));ok(eq(nm(w,z),sh(d.B,-b[i])));
  ok(eq(sum([1,cv(u,w)],[1,cv(v,z)]),d.C));
  ok(eq(sum([1,cv(u,z)],[-1,cv(v,w)]),d.Y[i].map(x=>BigInt(x)*sg[i])));
  ok(eq(sum([1,cv(sh(d.A,-a[i]),sh(d.B,-b[i]))],[-1,cv(d.C,d.C)]),cv(d.Y[i],d.Y[i])));
 }
 ok(mod(BigInt(d.Y[0][1])-BigInt(d.Y[1][1])-1n)===0n)
}
const d={A,B,C,Y,F};check(d);
let rejected=0;const clone=()=>JSON.parse(JSON.stringify(d));
function reject(e){let failed=false;try{check(e)}catch(_){failed=true}ok(failed);rejected++}
for(let i=0;i<4;i++)for(let j=0;j<4;j++){const e=clone();e.F[i][j][8]+=Number(p**8n);reject(e)}
let e=clone();e.Y[0][8]+=Number(p**8n);reject(e);
e=clone();e.C[16]+=Number(p**8n);reject(e);
console.log("PASS: actual four-row Gram mod11^9; all degree32 determinant coefficients; "+rejected+" highest-coefficient mutations rejected.");

const S=11n**5n,N10=S*S;
const xx=[74172,2275,69009,84915,38478,107811,38599,43923,5170,131625,30494,137596,89826,147983,121121,0,97187,25390,133770,131044,20625,66550,53240,29282,136552,144900,533,59735,7139,77198,149072,0,129043,40212,51579,61509,119625,93412,122452,102487,129042,143082,145878,29769,149468,65945,131769,14641,67101,105527,54001,57901,17567,66913,154396,87846,6804,294,7,39,770,363,82522,73205].map(BigInt);
function residual10(x){
 const cs=[20,7,0,87,1740,1722,1688,1362].map(BigInt);
 const [f,g,h,k,...ys]=cs.map((c,j)=>[c,...x.slice(8*j,8*j+8)]);
 const U=nm(f,g),V=nm(h,k),delta=sum([1,cv(f,k)],[-1,cv(g,h)]),Y0=cv(ys[0],ys[0]);
 const out=delta.slice(1).map((v,j)=>v-(ys[0][j+1]||0n));
 for(let i=1;i<4;i++){
  const Yi=cv(ys[i],ys[i]);
  for(let j=1;j<=16;j++)out.push(Yi[j]-Y0[j]-(1n-a[i])*V[j]-(9n-b[i])*U[j]);
 }
 out.push(ys[0][1]-ys[1][1]-1n);
 return out.map(v=>mod(v,N10));
}
const left=Array(65).fill(0n);
for(const [j,c]of [[11,102487],[12,30613],[27,58564],[29,23716],[43,43923],[47,7],[59,43923],[60,103818]])left[j]=BigInt(c);
const fx=residual10(xx);ok(fx.every(v=>v%S===0n));
const rhs=fx.map(v=>mod(-v/S,S)),columns=[];
for(let j=0;j<64;j++){
 const x=xx.slice();x[j]+=S;const q=residual10(x);
 const col=q.map((v,k)=>{ok((v-fx[k])%S===0n);return mod((v-fx[k])/S,S)});
 columns.push(col);ok(mod(col.reduce((s,v,k)=>s+v*left[k],0n),S)===0n);
}
ok(mod(rhs.reduce((s,v,k)=>s+v*left[k],0n),S)===14641n);
const badLeft=left.slice();badLeft[47]++;
ok(columns.some(col=>mod(col.reduce((s,v,k)=>s+v*badLeft[k],0n),S)!==0n));
const lowActual=F[0].concat(Y).flatMap(row=>row.slice(1)).map(x=>mod(x,S));
ok(lowActual.every((v,j)=>v===xx[j]));
console.log("PASS: the same actual Gram9 point's entire row0-plus-roots p5 ball has no Gram10 lift; all64 high directions retained; corrupted annihilator rejected.");
