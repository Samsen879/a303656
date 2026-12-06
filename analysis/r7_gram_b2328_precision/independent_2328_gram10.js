async function independent2328Audit(){
const P=11,M4=14641,M5=161051;
const roots=[[1740,11915,10930,7656,2945,2497,5566,5324,0],[1722,11914,11313,14109,487,3058,7381,0,0],[1688,8537,3040,10078,13978,2926,8349,7986,0],[1362,6804,294,7,39,770,363,9317,0]];
const anchor=[20,7,0,87],rc=[1740,1722,1688,1362],al=[1,5,25,125],be=[9,81,1,729];
function ok(v,s){if(!v)throw Error(s||'assert');}
const md=(x,m)=>((x%m)+m)%m;
function inv(a,m){let t=0,u=1,r=m,s=md(a,m);while(s){let q=Math.floor(r/s);[t,u]=[u,t-q*u];[r,s]=[s,r-q*s];}ok(r===1,'unit');return md(t,m);}
function cv(a,b,m=0){let c=Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)c[i+j]+=a[i]*b[j];return m?c.map(x=>md(x,m)):c;}
function add(a,b,k=1,m=0){let c=Array(Math.max(a.length,b.length)).fill(0).map((_,j)=>(a[j]||0)+k*(b[j]||0));return m?c.map(x=>md(x,m)):c;}
const nm=(f,g,m=0)=>add(cv(f,f),cv(g,g),1,m);
function mat(r,c){return Array.from({length:r},()=>Array(c).fill(0));}
function eye(n){let a=mat(n,n);for(let i=0;i<n;i++)a[i][i]=1;return a;}
function mm(A,B,m){let C=mat(A.length,B[0].length);for(let i=0;i<A.length;i++)for(let k=0;k<B.length;k++)if(A[i][k])for(let j=0;j<B[0].length;j++)C[i][j]+=A[i][k]*B[k][j];return C.map(r=>r.map(x=>md(x,m)));}
function mv(A,b,m){return A.map(r=>md(r.reduce((s,c,j)=>s+c*b[j],0),m));}
function zero(A,m){return A.every(r=>r.every(x=>md(x,m)===0));}
function solve11(A,b){let E=A.map((r,i)=>r.map(x=>md(x,11)).concat([md(b[i],11)])),n=A[0].length,row=0,ps=[];for(let j=0;j<n;j++){let k=row;while(k<E.length&&!E[k][j])k++;if(k===E.length)continue;[E[row],E[k]]=[E[k],E[row]];let q=inv(E[row][j],11);E[row]=E[row].map(x=>md(x*q,11));for(let i=0;i<E.length;i++)if(i!==row){q=E[i][j];if(q)E[i]=E[i].map((x,h)=>md(x-q*E[row][h],11));}ps.push(j);row++;}ok(E.slice(row).every(r=>!r[n]),'F11 solve');let x=Array(n).fill(0);ps.forEach((j,i)=>x[j]=E[i][n]);return x;}
function cm(z,w,m){return [md(z[0]*w[0]-z[1]*w[1],m),md(z[0]*w[1]+z[1]*w[0],m)];}
function cc(z,m){return [md(z[0],m),md(-z[1],m)];}
function cp(a,b,m){let c=Array.from({length:a.length+b.length-1},()=>[0,0]);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++){let q=cm(a[i],b[j],m);c[i+j]=[md(c[i+j][0]+q[0],m),md(c[i+j][1]+q[1],m)];}return c;}
function cd(f,g,m){let r=f.map(z=>z.slice()),q=Array.from({length:f.length-g.length+1},()=>[0,0]),z=g[g.length-1],iv=inv(md(z[0]*z[0]+z[1]*z[1],m),m),gi=[md(z[0]*iv,m),md(-z[1]*iv,m)];for(let j=r.length-1;j>=g.length-1;j--){let k=j-g.length+1,v=cm(r[j],gi,m);q[k]=v;for(let h=0;h<g.length;h++){let w=cm(v,g[h],m);r[k+h]=[md(r[k+h][0]-w[0],m),md(r[k+h][1]-w[1],m)];}}ok(r.every(z=>!z[0]&&!z[1]),'complex remainder');return q;}
let qs=[1,2,3].map(i=>{let q=cv(roots[i],roots[i],M4);q[0]=md(q[0]-al[i]*be[i],M4);return q;});
const combine=(weights,den)=>Array.from({length:17},(_,j)=>md(md(weights.reduce((s,c,i)=>s+c*qs[i][j],0),M4)*inv(den,M4),M4));
let A=combine([-5,6,-1],1128),B=combine([91,-81,-10],2820),D=combine([905,324,-101],1128),SQ=add(cv(A,B),D,-1,M4),C=[609];for(let j=1;j<=16;j++){let v=SQ[j];for(let h=1;h<j;h++)v-=C[h]*C[j-h];C[j]=md(v*inv(1218,M4),M4);}ok(add(cv(C,C),SQ,-1,M4).every(x=>!x),'matrix recovery');
let aa=A.slice();aa[0]--;let F=aa.slice().reverse(),H=Array(8).fill(0).concat([1]),G=F.slice(8).map(x=>md(x,11));G[8]=449;
for(let k=1;k<4;k++){let step=11**k,err=add(F,cv(H,G),-1,11**(k+1));ok(err.every(x=>x%step===0),'small error');let r=err.map(x=>md(x/step,11)),dh=[];for(let j=0;j<8;j++){let s=r[j];for(let h=0;h<j;h++)s-=dh[h]*G[j-h];dh[j]=md(s*inv(G[0],11),11);}let v=cv(dh,G,11),dg=Array.from({length:8},(_,j)=>md(r[j+8]-(v[j+8]||0),11));for(let j=0;j<8;j++){H[j]=md(H[j]+step*dh[j],M4);G[j]=md(G[j]+step*dg[j],M4);}}
ok(add(cv(H,G),F,-1,M4).every(x=>!x),'H factor');
let of=[6,6,9,10,20],og=[8,2,10,0,7],N=mat(8,8);for(let c=0;c<8;c++){let f=c<4?of:og;for(let j=0;j<5;j++)if(j+c%4<8)N[j+c%4][c]=md(2*f[j],11);}
for(let k=1;k<4;k++){let step=11**k,e=add(G,nm(of,og),-1,11**(k+1));ok(e.every(x=>x%step===0),'ordinary error');let d=solve11(N,e.slice(0,8).map(x=>x/step));for(let j=0;j<4;j++){of[j]=md(of[j]+step*d[j],M4);og[j]=md(og[j]+step*d[j+4],M4);}}
ok(add(nm(of,og),G,-1,M4).every(x=>!x),'ordinary factor');let L=of.map((x,j)=>[x,og[j]]),Yhat=roots[0].concat(Array(8).fill(0)).reverse(),Qhat=C.slice().reverse().map((x,j)=>[x,Yhat[j]]);
function unpack(x,constants=true){let cs=constants?anchor.concat(rc):Array(8).fill(0);return Array.from({length:8},(_,i)=>[cs[i]].concat(x.slice(i*8,i*8+8)));}
function equations(x,hom=false){let [f,g,h,k,...ys]=unpack(x,!hom),a=nm(f,g),b=nm(h,k),de=add(cv(f,k),cv(g,h),-1),out=[];for(let j=1;j<=16;j++)out.push(de[j]-(ys[0][j]||0));if(hom){for(let j=0;j<16;j++)out[j]=de[j+1];}let y0=cv(ys[0],ys[0]);for(let i=1;i<4;i++){let yy=cv(ys[i],ys[i]);for(let j=1;j<=16;j++)out.push(yy[j]-y0[j]-(1-al[i])*b[j]-(9-be[i])*a[j]);}out.push(hom?0:ys[0][1]-ys[1][1]-1);return out;}
function jac(x){let [f,g,h,k,...ys]=unpack(x),J=mat(65,64),get=(a,j)=>j>=0&&j<=8?a[j]:0;for(let j=1;j<=8;j++)for(let d=1;d<=16;d++){let r=d-1;J[r][j-1]=get(k,d-j);J[r][8+j-1]=-get(h,d-j);J[r][16+j-1]=-get(g,d-j);J[r][24+j-1]=get(f,d-j);J[r][32+j-1]=d===j?-1:0;for(let i=1;i<4;i++){r=16+(i-1)*16+d-1;let da=1-al[i],db=9-be[i];J[r][j-1]=-2*db*get(f,d-j);J[r][8+j-1]=-2*db*get(g,d-j);J[r][16+j-1]=-2*da*get(h,d-j);J[r][24+j-1]=-2*da*get(k,d-j);J[r][32+j-1]=-2*get(ys[0],d-j);J[r][32+i*8+j-1]=2*get(ys[i],d-j);}}J[64][32]=1;J[64][40]=-1;return J;}
function smith(J,ex){let m=11**ex,a=J.map(r=>r.map(x=>md(x,m))),nr=a.length,nc=a[0].length,U=eye(nr),V=eye(nc),vs=[],r=0;
while(r<Math.min(nr,nc)){let hit=null;for(let v=0;v<ex&&!hit;v++)for(let i=r;i<nr&&!hit;i++)for(let j=r;j<nc;j++)if(a[i][j]%11**(v+1)){hit=[i,j,v];break;}if(!hit)break;let [i,j,v]=hit;[a[r],a[i]]=[a[i],a[r]];[U[r],U[i]]=[U[i],U[r]];for(let h=0;h<nr;h++)[a[h][r],a[h][j]]=[a[h][j],a[h][r]];for(let h=0;h<nc;h++)[V[h][r],V[h][j]]=[V[h][j],V[h][r]];let pp=11**v,iv=inv(a[r][r]/pp,m);a[r]=a[r].map(x=>md(x*iv,m));U[r]=U[r].map(x=>md(x*iv,m));for(let h=r+1;h<nr;h++){ok(a[h][r]%pp===0,'row divisor');let q=a[h][r]/pp;if(q){a[h]=a[h].map((x,l)=>md(x-q*a[r][l],m));U[h]=U[h].map((x,l)=>md(x-q*U[r][l],m));}}for(let h=r+1;h<nc;h++){ok(a[r][h]%pp===0,'col divisor');let q=a[r][h]/pp;if(q){for(let l=0;l<nr;l++)a[l][h]=md(a[l][h]-q*a[l][r],m);for(let l=0;l<nc;l++)V[l][h]=md(V[l][h]-q*V[l][r],m);}}vs.push(v);r++;}
let t=mm(mm(U,J.map(r=>r.map(x=>md(x,m))),m),V,m);ok(t.every((row,i)=>row.every((x,j)=>x===(i===j&&i<vs.length?11**vs[i]:0))),'UJV');
return {U,V,vs,rank:vs.length};}
function canonical(branch,h){let z=(branch?[2,5,10,9]:[9,6,1,2]).slice(),u=branch?9:1,v=branch?7:3;z[2]+=11*v;z[3]+=11*u+121*h;let im=Array.from({length:4},(_,j)=>md(11**(4-j)*z[j],M4)).concat([0]),re=[0,0,0,0,1];for(let d=7;d>=4;d--){let s=0;for(let j=0;j<=4;j++)if(d-j>=0&&d-j<=4)s+=re[j]*re[d-j]+im[j]*im[d-j];re[d-4]=md((H[d]-s)*inv(2,M4),M4);}ok(add(nm(re,im),H,-1,M4).every(x=>!x),'T norm');let Z=cp(re.map((x,j)=>[x,im[j]]),L,M4),W=cd(Qhat,Z.map(z=>cc(z,M4)),M4),cols=[];for(let pair of [Z,W])for(let j=0;j<2;j++)cols.push(pair.slice().reverse().map(z=>z[j]));cols.forEach((r,i)=>{ok(md(r[0]-anchor[i],M4)===0,'anchor');r[0]=anchor[i];});return cols.concat(roots).flatMap(r=>r.slice(1));}
function rrefWithCertificate(C,mons){let A=C.map(r=>r.slice()),T=eye(A.length),nr=A.length,nc=mons.length,r=0;for(let j=0;j<nc;j++){let k=r;while(k<nr&&!A[k][j])k++;if(k===nr)continue;[A[r],A[k]]=[A[k],A[r]];[T[r],T[k]]=[T[k],T[r]];let v=inv(A[r][j],11);A[r]=A[r].map(x=>md(x*v,11));T[r]=T[r].map(x=>md(x*v,11));for(let i=0;i<nr;i++)if(i!==r){v=A[i][j];if(v){A[i]=A[i].map((x,h)=>md(x-v*A[r][h],11));T[i]=T[i].map((x,h)=>md(x-v*T[r][h],11));}}r++;if(r===nr)break;}let idx=mons.indexOf('');for(let i=0;i<r;i++)if(A[i][idx]&&A[i].every((x,j)=>j===idx||x===0)){let cert=T[i].map(x=>md(x*inv(A[i][idx],11),11));ok(mons.every((m,j)=>md(cert.reduce((s,c,k)=>s+c*C[k][j],0),11)===(m===''?1:0)),'certificate');return cert;}return null;}
let results=[],started=Date.now();
for(let branch=0;branch<2;branch++)for(let h=0;h<11;h++){
let base=canonical(branch,h),fb=equations(base);ok(fb.every(v=>v%M4===0),'base equations');let J4=jac(base),s4=smith(J4,4),rhs4=fb.map(v=>md(-v/M4,M4)),tr=mv(s4.U,rhs4,M4);ok(s4.vs.every((v,i)=>tr[i]%11**v===0)&&tr.slice(s4.rank).every(x=>!x),'Gram8 rhs');let w=Array(64).fill(0);s4.vs.forEach((v,i)=>w[i]=tr[i]/11**v);let cor=mv(s4.V,w,M4);ok(mv(J4.map(r=>r.map(x=>md(x,M4))),cor,M4).every((x,j)=>x===rhs4[j]),'Gram8 linear');
let x5=base.map((v,i)=>md(v+M4*cor[i],M5)),f0=equations(x5);ok(f0.every(v=>v%M5===0),'base p5');
let K=Array.from({length:64-s4.rank},(_,j)=>s4.V.map(row=>row[s4.rank+j]%11));ok(K.length===7,'seven gammas');
let J=jac(x5),s=smith(J,5),{U,V,vs,rank}=s;ok(rank===57&&Math.max(...vs)===3,'p5 DVR type');let lower=U.slice(rank),upper=U.slice(0,rank),Lp=new Map([['',lower]]),R=new Map([['',f0.map(v=>md(-v/M5,M5))]]),Hs=[];
for(let j=0;j<K.length;j++){
let jk=J.map(r=>r.reduce((a,c,k)=>a+c*K[j][k],0));ok(jk.every(v=>v%11===0),'linear quotient');R.set(''+j,jk.map(v=>md(-v/11,M5)));
let jj=jac(x5.map((x,k)=>x+M4*K[j][k])),Hj=jj.map((r,i)=>r.map((x,k)=>md(x-J[i][k],M5)));ok(Hj.every(r=>r.every(v=>v%M4===0)),'derivative weight');Hs.push(Hj);
let T=mm(mm(U,Hj,M5),V,M5);ok(T.slice(rank).every(r=>r.slice(rank).every(x=>!x)),'bottom-right zero');let lc=T.slice(rank).map(r=>r.slice(0,rank).map((x,k)=>{ok(x%11**vs[k]===0,'LC quotient');return x/11**vs[k];}));ok(lc.every(r=>r.every(x=>x%11===0)),'LC weight');let Lj=mm(lc,upper,M5).map(r=>r.map(x=>md(-x,M5)));Lp.set(''+j,Lj);let ll=mm(lower,Hj,M5),ll2=mm(Lj,J.map(r=>r.map(x=>md(x,M5))),M5);ok(ll.every((r,i)=>r.every((x,k)=>md(x+ll2[i][k],M5)===0)),'linear annihilator');}
for(let i=0;i<7;i++)for(let j=i;j<7;j++){let q=equations(K[i],true);if(i!==j){let qj=equations(K[j],true),qi=equations(K[i].map((v,k)=>v+K[j][k]),true);q=qi.map((v,k)=>v-q[k]-qj[k]);}R.set([i,j].join(','),q.map(v=>md(-1331*v,M5)));}
for(let b of R.values()){let u=mv(upper,b,M5);ok(vs.every((v,i)=>u[i]%11**v===0),'all pivot rhs divisibility');}
let Cc=new Map();for(let [e,a] of Lp)for(let [f,b] of R){let mon=[...e.split(',').filter(x=>x!==''),...f.split(',').filter(x=>x!=='')].map(Number).sort((x,y)=>x-y).join(','),v=mv(a,b,M5),old=Cc.get(mon)||Array(lower.length).fill(0);Cc.set(mon,v.map((x,j)=>md(x+old[j],M5)));}
for(let [e,a] of Cc){ok(a.every(x=>x%M4===0),'cubic quotient');Cc.set(e,a.map(x=>x/M4%11));}
let mons=[...Cc.keys()].sort((a,b)=>((a===''?0:a.split(',').length)-(b===''?0:b.split(',').length))||a.localeCompare(b)),Cmat=Array.from({length:lower.length},(_,i)=>mons.map(e=>Cc.get(e)[i])),cert=rrefWithCertificate(Cmat,mons);ok(cert!==null,'constant contradiction');
let nonlin=mons.reduce((s,m,j)=>s+((m.split(',').filter(Boolean).length>=2)?Cmat.filter(r=>r[j]).length:0),0);
results.push({branch,h,rank4:s4.rank,rank5:rank,free:7,coefficients:mons.map((m,j)=>[m,Cmat.map(r=>r[j])]).filter(x=>x[1].some(Boolean)),constant_combination:cert,nonlinear_entries:nonlin});
if(results.length%4===0){console.log({independent_completed:results.length,seconds:(Date.now()-started)/1000});await Promise.resolve();}
}
return {assertions:'PASS independent Gaussian Hensel, analytic 65x64 Jacobian, two-sided DVR, exact p5 linear systems, all seven prior gamma digits, coefficientwise complete cubic gates, constant contradictions',count:results.length,elapsed_s:(Date.now()-started)/1000,results};
}
independent2328Audit().then(r=>console.log('PASS',r.count,'complete terminal balls;',r.elapsed_s,'seconds; all constant contradictions verified')).catch(e=>{console.error(e);process.exitCode=1;});

