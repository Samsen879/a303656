// node audit_2328.js
// Add --full-phase to recompute all 2662 canonical classes.
// No packages, files, or network. BigInt modular products preserve p10 precision.

const P=11, AL=[1,5,25,125], BE=[9,81,1,729], SIG=[1,1,-1,-1];
const ROOT0=[1740,1722,1688,1362];
const ANCH=[[20,7,0,87],[21,2,21,84],[19,8,59,-64],[17,6,57,-60]];
function md(x,m){return ((x%m)+m)%m}
function iv(a,m){a=md(a,m);let b=m,x=1,y=0;while(b){let q=Math.floor(a/b);[a,b]=[b,a-q*b];[x,y]=[y,x-q*y]}if(a!==1)throw Error("nonunit");return md(x,m)}

function add(a,b,m,c=1){return Array.from({length:Math.max(a.length,b.length)},(_,j)=>md((a[j]||0)+c*(b[j]||0),m))}
function norm(f,g,m){return add(cv(f,f,m),cv(g,g,m),m)}
function eq(a,b,m){return add(a,b,m,-1).every(x=>x===0)}

function cc(z,m){return [md(z[0],m),md(-z[1],m)]}

function cp(a,b,m){let r=Array.from({length:a.length+b.length-1},()=>[0,0]);a.forEach((x,j)=>b.forEach((y,k)=>{let z=cm(x,y,m);r[j+k]=[md(r[j+k][0]+z[0],m),md(r[j+k][1]+z[1],m)]}));return r}
function trim(a){while(a.length>1&&!a.at(-1)[0]&&!a.at(-1)[1])a.pop();return a}
function cd(a,b,m){a=a.map(z=>z.map(x=>md(x,m)));b=trim(b.map(z=>z.map(x=>md(x,m))));let q=Array.from({length:Math.max(1,a.length-b.length+1)},()=>[0,0]),ki=ci(b.at(-1),m);
 for(let j=a.length-1;j>=b.length-1;j--){let z=cm(a[j],ki,m),k=j-b.length+1;q[k]=z;b.forEach((x,h)=>{let w=cm(z,x,m);a[k+h]=[md(a[k+h][0]-w[0],m),md(a[k+h][1]-w[1],m)]})}return [trim(q),trim(a.slice(0,b.length-1))]}
function cgcd(a,b,m){a=trim(a.map(z=>z.slice()));b=trim(b.map(z=>z.slice()));while(b.some(z=>z[0]||z[1])){let r=cd(a,b,m)[1];a=b;b=r}let k=ci(a.at(-1),m);return a.map(z=>cm(z,k,m))}
function inverse(a,m){let n=a.length,r=a.map((row,i)=>row.map(x=>md(x,m)).concat(Array.from({length:n},(_,j)=>Number(i===j))));
 for(let j=0;j<n;j++){let k=j;while(k<n&&!r[k][j])k++;if(k===n)throw Error("rank");[r[j],r[k]]=[r[k],r[j]];let v=iv(r[j][j],m);r[j]=r[j].map(x=>md(x*v,m));for(let k=0;k<n;k++)if(k!==j){let z=r[k][j];r[k]=r[k].map((x,h)=>md(x-z*r[j][h],m))}}
 return r.map(row=>row.slice(n))}
function mv(a,b,m){return a.map(row=>row.reduce((s,x,j)=>md(s+x*b[j],m),0))}
function small(A,alpha,N){let m=11**N,F=A.slice();F[0]=md(F[0]-alpha,m);F.reverse();let H=Array(8).fill(0).concat(1),G=F.slice(8).map(x=>md(x,11));G[8]=F[16];
 let gi=[iv(G[0],11)];for(let j=1;j<8;j++)gi.push(md(-gi[0]*G.slice(1,j+1).reduce((s,v,k)=>s+v*gi[j-k-1],0),11));
 for(let n=1;n<N;n++){let prod=cv(H,G,m),e=F.map((v,j)=>{let z=md(v-prod[j],m);if(z%11**n)throw Error("small divisibility");return z/11**n%11});
 let dh=cv(e.slice(0,8),gi,11).slice(0,8),s=cv(dh,G.map(x=>md(x,11)),11);
 for(let j=0;j<8;j++)H[j]=md(H[j]+11**n*dh[j],m);
 for(let j=0;j<9;j++)G[j]=md(G[j]+11**n*md(e[j+8]-(s[j+8]||0),11),m)}
 if(!eq(cv(H,G,m),F,m))throw Error("small factor");
 return [H,G]}
function ordinary(G,Q,row,N){let m=11**N,gb=G.map(x=>[md(x,11),0]),qb=Q.map(z=>z.map(x=>md(x,11)));
 let Lb=cgcd(gb,qb,11);if(Lb.length!==5)throw Error("ordinary gcd degree "+Lb.length);
 Lb=Lb.map(z=>cm(z,[md(ANCH[row][0],11),md(-ANCH[row][1],11)],11));
 let L=Lb.map(z=>cc(z,11));L[4]=ANCH[row].slice(0,2);let f=L.map(z=>z[0]),g=L.map(z=>z[1]);
 let J=Array.from({length:8},()=>Array(8).fill(0));
 for(let col=0;col<8;col++){let v=col<4?f:g;v.forEach((x,j)=>{if(j+col%4<8)J[j+col%4][col]=md(2*x,11)})}
 let Inv=inverse(J,11);
 for(let n=1;n<N;n++){let nn=norm(f,g,m),e=G.map((v,j)=>{let z=md(v-nn[j],m);if(z%11**n)throw Error("ordinary divisibility");return z/11**n%11}),d=mv(Inv,e.slice(0,8),11);
 for(let j=0;j<4;j++){f[j]=md(f[j]+11**n*d[j],m);g[j]=md(g[j]+11**n*d[4+j],m)}}
 if(!eq(norm(f,g,m),G,m))throw Error("ordinary factor");
 return f.map((x,j)=>[x,g[j]])}

function equations(x,m,zero=false){let cs=zero?Array(8).fill(0):ANCH[0].concat(ROOT0);
 let rows=cs.map((c,j)=>[c].concat(x.slice(8*j,8*j+8))),[f,g,h,k,...ys]=rows;
 let A=norm(f,g,m),B=norm(h,k,m),D=add(cv(f,k,m),cv(g,h,m),m,-1);
 let out=D.slice(1).map((z,j)=>md(z-(ys[0][j+1]||0),m)),q0=cv(ys[0],ys[0],m);
 for(let i=1;i<4;i++){let qi=cv(ys[i],ys[i],m);for(let j=1;j<17;j++)out.push(md(qi[j]-q0[j]-(1-AL[i])*B[j]-(9-BE[i])*A[j],m))}
 out.push(zero?0:md(ys[0][1]-ys[1][1]-1,m));return out}
function homogeneous(x,m){let cs=Array(8).fill(0),rows=cs.map((c,j)=>[c].concat(x.slice(8*j,8*j+8))),[f,g,h,k,...ys]=rows;
 let A=norm(f,g,m),B=norm(h,k,m),D=add(cv(f,k,m),cv(g,h,m),m,-1),out=D.slice(1),q0=cv(ys[0],ys[0],m);
 for(let i=1;i<4;i++){let qi=cv(ys[i],ys[i],m);for(let j=1;j<17;j++)out.push(md(qi[j]-q0[j]-(1-AL[i])*B[j]-(9-BE[i])*A[j],m))}
 return out.concat(0)}
function solveDVR(J,rhs,m){let A=J.map(row=>row.slice()),b=rhs.slice(),n=A[0].length,nr=A.length,V=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Number(i===j))),vals=[],r=0,U=Array.from({length:nr},(_,i)=>Array.from({length:nr},(_,j)=>Number(i===j)));
 while(r<Math.min(n,nr)){let hit=null;for(let v=0;v<5&&!hit;v++)for(let i=r;i<nr&&!hit;i++)for(let j=r;j<n;j++)if(A[i][j]%11**(v+1)){hit=[i,j,v];break}
 if(!hit)break;let [ii,jj,v]=hit;[A[r],A[ii]]=[A[ii],A[r]];[b[r],b[ii]]=[b[ii],b[r]];[U[r],U[ii]]=[U[ii],U[r]];
 for(let i=0;i<nr;i++)[A[i][r],A[i][jj]]=[A[i][jj],A[i][r]];
 for(let i=0;i<n;i++)[V[i][r],V[i][jj]]=[V[i][jj],V[i][r]];
 let pp=11**v,unit=iv(A[r][r]/pp,m);A[r]=A[r].map(x=>md(x*unit,m));b[r]=md(b[r]*unit,m);U[r]=U[r].map(x=>md(x*unit,m));
 for(let i=r+1;i<nr;i++){if(A[i][r]%pp)throw Error("DVR division");let q=A[i][r]/pp;A[i]=A[i].map((x,j)=>md(x-q*A[r][j],m));b[i]=md(b[i]-q*b[r],m);U[i]=U[i].map((x,j)=>md(x-q*U[r][j],m))}
 for(let j=r+1;j<n;j++){if(A[r][j]%pp)throw Error("DVR column");let q=A[r][j]/pp;for(let i=0;i<nr;i++)A[i][j]=md(A[i][j]-q*A[i][r],m);for(let i=0;i<n;i++)V[i][j]=md(V[i][j]-q*V[i][r],m)}
 vals.push(v);r++}
 let z=Array(n).fill(0);
 for(let j=0;j<r;j++){if(b[j]%11**vals[j])return {ok:false,rank:r,where:j,vals};z[j]=b[j]/11**vals[j]}
 if(b.slice(r).some(x=>x))return {ok:false,rank:r,where:"bottom",vals,bottom:b.slice(r)};
 let sol=mv(V,z,m);if(!eq(mv(J,sol,m),rhs,m))throw Error("DVR replay");
 return {ok:true,solution:sol,rank:r,vals,V,U,diagonal:A}}

function mx(a,b,m){return Number((BigInt(a)*BigInt(b))%BigInt(m))}
function cv(a,b,m){let r=Array(a.length+b.length-1).fill(0);for(let j=0;j<a.length;j++)for(let k=0;k<b.length;k++)r[j+k]=md(r[j+k]+mx(a[j],b[k],m),m);return r}
function cm(z,w,m){return [md(mx(z[0],w[0],m)-mx(z[1],w[1],m),m),md(mx(z[0],w[1],m)+mx(z[1],w[0],m),m)]}
function ci(z,m){let k=iv(md(mx(z[0],z[0],m)+mx(z[1],z[1],m),m),m);return [md(mx(z[0],k,m),m),md(-mx(z[1],k,m),m)]}
function recover(ys,m){let q=ys.map((y,i)=>{let v=cv(y,y,m);v[0]=md(v[0]-AL[i]*BE[i],m);return v});
 let A=Array.from({length:17},(_,j)=>md(mx(-5*q[1][j]+6*q[2][j]-q[3][j],iv(1128,m),m),m));
 let B=A.map((x,j)=>md(mx(q[1][j]-q[2][j],iv(20,m),m)+4*x,m));
 let K=A.map((x,j)=>md(mx(5*q[1][j]-q[2][j],iv(4,m),m)+101*x,m));
 let h=add(cv(A,B,m),K,m,-1),C=[609];
 for(let j=1;j<17;j++){let z=0;for(let k=1;k<j;k++)z=md(z+mx(C[k],C[j-k],m),m);C.push(md(mx(h[j]-z,iv(1218,m),m),m))}
 return {A,B,C}}

function matmul(A,B,m){let out=Array.from({length:A.length},()=>Array(B[0].length).fill(0));
 for(let i=0;i<A.length;i++)for(let k=0;k<B.length;k++)if(A[i][k])for(let j=0;j<B[0].length;j++)out[i][j]=md(out[i][j]+A[i][k]*B[k][j],m);return out}

function hjac(x,m){let f=homogeneous(x,m),J=Array.from({length:65},()=>Array(64).fill(0));
 for(let j=0;j<64;j++){let z=x.slice();z[j]++;let e=Array(64).fill(0);e[j]=1;let fx=homogeneous(z,m),q=homogeneous(e,m);for(let k=0;k<65;k++)J[k][j]=md(fx[k]-f[k]-q[k],m)}return J}
function fpConstant(C){const mons=Object.keys(C).sort((a,b)=>a.length-b.length||a.localeCompare(b));if(mons[0]!=="")throw Error("constant missing");
 let A=Array.from({length:C[""].length},(_,i)=>mons.map(e=>md(C[e][i],11))),n=A.length,Tr=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>Number(i===j))),r=0;
 for(let j=0;j<mons.length&&r<n;j++){let k=r;while(k<n&&!A[k][j])k++;if(k===n)continue;[A[r],A[k]]=[A[k],A[r]];[Tr[r],Tr[k]]=[Tr[k],Tr[r]];
 let u=iv(A[r][j],11);A[r]=A[r].map(x=>md(x*u,11));Tr[r]=Tr[r].map(x=>md(x*u,11));
 for(let i=0;i<n;i++)if(i!==r){let q=A[i][j];A[i]=A[i].map((x,h)=>md(x-q*A[r][h],11));Tr[i]=Tr[i].map((x,h)=>md(x-q*Tr[r][h],11))}r++}
 for(let i=0;i<r;i++)if(A[i][0]&&!A[i].slice(1).some(x=>x))return Tr[i].map(x=>md(x*iv(A[i][0],11),11));return null}
function gate10(point){
 const m=11**5,m10=11**10,p4=11**4,p8=11**8;
 const x=point.coordinates[0].concat(point.roots).flatMap(row=>row.slice(1)).map(x=>md(x,m));
 const J=jac(x,m),D=solveDVR(J,Array(65).fill(0),m),{U,V,rank:r,vals}=D;
 if(r!==57||Math.max(...vals)!==3)throw Error("DVR pattern");
 if(matmul(matmul(U,J,m),V,m).some((row,i)=>row.some((v,j)=>v!==(i===j&&i<r?11**vals[i]:0))))throw Error("two-sided DVR identity");
 const K=Array.from({length:7},(_,j)=>V.map(row=>row[r+j])); // full p5-kernel representatives
 const L0=U.slice(r),Ls=[],Js=[];
 for(let q=0;q<7;q++){
  const Hj=hjac(K[q].map(x=>md(x,11)),11),T=matmul(matmul(U.map(row=>row.map(x=>md(x,11))),Hj,11),V.map(row=>row.map(x=>md(x,11))),11);
  if(T.slice(r).some(row=>row.slice(r).some(x=>x)))throw Error("nonzero lower right block");
  const L1=Array.from({length:8},(_,i)=>Array.from({length:65},(_,k)=>md(-T[r+i].slice(0,r).reduce((s,v,j)=>md(s+11**(4-vals[j])*v*U[j][k],m),0),m)));
  const J1=Hj.map(row=>row.map(x=>p4*x));Ls.push(L1);Js.push(J1);
  const res=matmul(L0,J1,m),res2=matmul(L1,J,m);
  if(res.some((row,i)=>row.some((x,j)=>md(x+res2[i][j],m))))throw Error("linear left identity");
  for(let k=0;k<q;k++)if(matmul(L1,Js[k],m).some(row=>row.some(x=>x)))throw Error("quadratic left identity");
 }
 const F0=equations(x,m10),bs={"":F0.map(v=>{if(v%m)throw Error("base rhs division");return md(-v/m,m)})},Qs=K.map(k=>homogeneous(k,m10));
 for(let j=0;j<7;j++){
  const fj=equations(x.map((v,k)=>v+p4*K[j][k]),m10);
  bs[String(j)]=fj.map((v,k)=>{let q=md(v-F0[k]-mx(p8,Qs[j][k],m10),m10);if(q%m)throw Error("linear rhs division");return md(-q/m,m)});
  for(let k=0;k<=j;k++){
   const q=j===k?Qs[j]:homogeneous(K[j].map((v,h)=>v+K[k][h]),m10).map((v,h)=>md(v-Qs[j][h]-Qs[k][h],m10));
   bs[[k,j].join(",")]=q.map(v=>md(-mx(11**3,v,m),m));
  }
 }
 const C={};function accum(key,v){if(!C[key])C[key]=Array(8).fill(0);C[key]=C[key].map((x,i)=>md(x+v[i],m))}
 for(let [key,b]of Object.entries(bs)){accum(key,mv(L0,b,m));for(let j=0;j<7;j++){let e=(key?key.split(",").map(Number):[]).concat(j).sort((a,b)=>a-b).join(",");accum(e,mv(Ls[j],b,m))}}
 for(let e of Object.keys(C)){if(C[e].some(v=>v%p4))throw Error("gate earlier digit "+e);C[e]=C[e].map(v=>v/p4%11);if(!C[e].some(v=>v)&&e!=="")delete C[e]}
 const cert=fpConstant(C);
 if(cert)for(let [e,v]of Object.entries(C))if(md(cert.reduce((s,w,j)=>s+w*v[j],0),11)!==(e===""?1:0))throw Error("constant certificate");
 return {rank:r,valuations:vals,formal_variables:7,monomials:Object.keys(C).length,max_degree:Math.max(...Object.keys(C).map(e=>e?e.split(",").length:0)),constant_combination:cert,cubic_obstruction:C,coordinate_ball:x.map(v=>md(v,11**4))};
}

const BALL2328=[[1740,11915,10930,7656,2945,2497,5566,5324,0],[1722,11914,11313,14109,487,3058,7381,0,0],[1688,8537,3040,10078,13978,2926,8349,7986,0],[1362,6804,294,7,39,770,363,9317,0]];
function point9(branch,h){
 const N=4,m=11**4,Y=BALL2328,D=recover(Y,m),[H,G]=small(D.A,1,N);
 const zb=branch?[2,5,10,9]:[9,6,1,2],u=branch?9:1,v=branch?7:3;
 const im=[0,1331*zb[1],md(121*(zb[2]+11*v),m),md(11*(zb[3]+11*u+121*h),m),0],re=[0,0,0,0,1];
 for(let k=7;k>=4;k--){let other=0;for(let a=0;a<5;a++)if(0<=k-a&&k-a<5)other=md(other+re[a]*re[k-a]+im[a]*im[k-a],m);re[k-4]=md((H[k]-other)*iv(2,m),m)}
 if(!eq(norm(re,im,m),H,m))throw Error("initial norm");
 const Q=D.C.slice().reverse().map((c,j)=>[c,md((Y[0].concat(Array(8).fill(0)).reverse())[j],m)]);
 const L=ordinary(G,Q,0,N),Z=cp(re.map((v,j)=>[v,im[j]]),L,m),[W,rem]=cd(Q,Z.map(z=>cc(z,m)),m);
 if(rem.some(z=>z[0]||z[1]))throw Error("initial dot");
 const F=[Z,W].flatMap(pair=>[0,1].map(j=>pair.slice().reverse().map(z=>z[j])));F.forEach((row,i)=>row[0]=ANCH[0][i]);
 const x=F.concat(Y).flatMap(row=>row.slice(1)),J=jac(x,m),big8=11**8,big9=11**9;
 let rhs=equations(x,big8).map(v=>{if(v%m)throw Error("rhs8");return md(-v/m,m)}),s=solveDVR(J,rhs,m);if(!s.ok)throw Error("Gram8 failed");
 const center=x.map((v,j)=>md(v+m*s.solution[j],big8)),fc=equations(center,big9);
 if(fc.some(v=>v%big8))throw Error("Gram8 substitution");
 const s9=solveDVR(J,fc.map(v=>md(-v/11**5,m)),m);if(!s9.ok)throw Error("Gram9 failed "+branch+","+h);
 const high=center.map((v,j)=>md(v+11**5*s9.solution[j],big9));
 if(equations(high,big9).some(v=>v))throw Error("Gram9 substitution");
 const rows=ANCH[0].concat(ROOT0).map((c,j)=>[c].concat(high.slice(j*8,j*8+8)));
 return {coordinates:[rows.slice(0,4)],roots:rows.slice(4),branch,h};
}

function jac(x,m){
 const rows=ANCH[0].concat(ROOT0).map((c,j)=>[c].concat(x.slice(j*8,j*8+8))),[f,g,h,k,...ys]=rows;
 const J=Array.from({length:65},()=>Array(64).fill(0));
 for(let n=1;n<=16;n++)for(let l=1;l<=8;l++){
  const t=n-l,at=r=>(t>=0&&t<=8?r[t]:0);
  J[n-1][l-1]=md(at(k),m);J[n-1][8+l-1]=md(-at(h),m);J[n-1][16+l-1]=md(-at(g),m);J[n-1][24+l-1]=md(at(f),m);
  if(n===l)J[n-1][32+l-1]=md(-1,m);
  for(let i=1;i<4;i++){
   let r=16*i+n-1,da=1-AL[i],db=9-BE[i];
   J[r][l-1]=md(-2*db*at(f),m);J[r][8+l-1]=md(-2*db*at(g),m);
   J[r][16+l-1]=md(-2*da*at(h),m);J[r][24+l-1]=md(-2*da*at(k),m);
   J[r][32+l-1]=md(-2*at(ys[0]),m);J[r][32+8*i+l-1]=md(2*at(ys[i]),m)
  }
 }
 J[64][32]=1;J[64][40]=m-1;return J;
}
function setup2328(){const m=14641,D=recover(BALL2328,m),[H,G]=small(D.A,1,4),yr=BALL2328[0].concat(Array(8).fill(0)).reverse(),Q=D.C.slice().reverse().map((x,j)=>[x,md(yr[j],m)]),L=ordinary(G,Q,0,4);return {H,Q,L}}
function base2328(data,branch,u,v,h){
 const m=14641,zb=branch?[2,5,10,9]:[9,6,1,2],im=[0,1331*zb[1],md(121*(zb[2]+11*v),m),md(11*(zb[3]+11*u+121*h),m),0],re=[0,0,0,0,1];
 for(let k=7;k>=4;k--){let other=0;for(let a=0;a<5;a++)if(0<=k-a&&k-a<5)other=md(other+re[a]*re[k-a]+im[a]*im[k-a],m);re[k-4]=md((data.H[k]-other)*iv(2,m),m)}
 if(!eq(norm(re,im,m),data.H,m))throw Error("initial full norm");const Z=cp(re.map((v,j)=>[v,im[j]]),data.L,m),[W,R]=cd(data.Q,Z.map(z=>cc(z,m)),m);
 if(R.some(z=>z[0]||z[1]))throw Error("initial dot");const rows=[Z,W].flatMap(pair=>[0,1].map(j=>pair.slice().reverse().map(z=>z[j])));rows.forEach((row,i)=>row[0]=ANCH[0][i]);
 return rows.concat(BALL2328).flatMap(row=>row.slice(1));
}
function classify9(base){
 const m=14641,F=equations(base,11**8),rhs=F.map(v=>{if(v%m)throw Error("base divisibility");return md(-v/m,m)}),J=jac(base,m),d=solveDVR(J,rhs,m);
 if(!d.ok)return {gram8:false,gram9:false,reason:"complete affine obstruction"};
 const center=base.map((v,j)=>v+m*d.solution[j]),Fc=equations(center,11**9);if(Fc.some(v=>v%11**8))throw Error("Gram8 section");
 const r=d.rank,K=Array.from({length:64-r},(_,j)=>d.V.map(row=>row[r+j])),L=d.U.slice(r).map(row=>row.map(x=>md(x,11)));
 const C={"":mv(L,Fc.map(v=>v/11**8%11),11)},JC=jac(center,11**5),qs=K.map(v=>homogeneous(v,11));
 for(let j=0;j<K.length;j++){let w=mv(JC,K[j],11**5);if(w.some(v=>v%m))throw Error("kernel derivative");C[String(j)]=mv(L,w.map(v=>v/m%11),11);
  for(let k=0;k<=j;k++){let q=j===k?qs[j]:homogeneous(K[j].map((v,h)=>v+K[k][h]),11).map((v,h)=>md(v-qs[j][h]-qs[k][h],11));C[[k,j].join(",")]=mv(L,q,11)}
 }
 const cert=fpConstant(C);
 if(cert){for(let [e,v]of Object.entries(C))if(md(cert.reduce((s,w,j)=>s+w*v[j],0),11)!==(e===""?1:0))throw Error("Gram9 constant");return {gram8:true,gram9:false,constant_combination:cert}}
 const s=solveDVR(J,Fc.map(v=>md(-v/11**5,m)),m);
 if(!s.ok)return {gram8:true,gram9:null,obstruction:C};
 const high=center.map((v,j)=>md(v+11**5*s.solution[j],11**9));if(equations(high,11**9).some(v=>v))throw Error("Gram9 positive");
 return {gram8:true,gram9:true,all_free_obstruction_zero:Object.values(C).every(row=>row.every(v=>!v))};
}

const fullPhase=typeof process!=="undefined"&&process.argv.includes("--full-phase");
if(fullPhase){
 const setup=setup2328();let n=0,pos=0,neg=0;
 for(let branch=0;branch<2;branch++)for(let h=0;h<11;h++){
  for(let v=0;v<11;v++)for(let u=0;u<11;u++){
   const q=classify9(base2328(setup,branch,u,v,h)),want=branch?(u===9&&v===7):(u===1&&v===3);
   if(q.gram9!==want)throw Error("full phase gate mismatch");
   if(q.gram9)pos++;else neg++;n++;
  }
  console.log("phase",n,"positive",pos,"excluded",neg);
 }
 if(n!==2662||pos!==22||neg!==2640)throw Error("phase coverage count");
}
const out=[];
for(let branch=0;branch<2;branch++)for(let h=0;h<11;h++){
 const q=gate10(point9(branch,h));
 if(!q.constant_combination)throw Error("missing Gram10 contradiction");
 if(q.cubic_obstruction[""][2]!==8||Object.entries(q.cubic_obstruction).some(([e,v])=>e!==""&&v[2]!==0))throw Error("third row is not the constant8");
 out.push({branch,h,constant_combination:q.constant_combination,max_degree:q.max_degree});
}
console.log("PASS",out.length,"complete terminal p4 balls; all seven gamma variables and all64 p5 corrections retained.");
console.log(JSON.stringify(out));
