// From here: node code/polarcheck.js
function polarCheck() {
  function ok(b){if(!b)throw Error("polar");}
  let seed=129739;
  function rng(n){seed=(seed*48271)%2147483647;return seed%n;}
  let sets=0,choices=0,strict=0,exact=0,oldExact=0,dualImprove=0;
  function test(A,R,g){
    let n=A.length,m=1+Math.max(...g),X=Array(m).fill(0),K=Array(m).fill(0);
    for(let i=0;i<n;i++){
      let x=Math.max(A[i]-R[i],0);
      X[g[i]]+=x;K[g[i]]+=Math.min(x,R[i]);
    }
    let L=Math.sqrt(X.reduce((s,x)=>s+x*x,0));
    let S=X.map((x,i)=>x-K[i]);
    let ss=S.reduce((s,x)=>s+x*x,0);
    let data=X.map((x,i)=>[x,K[i]]);
    data.sort((u,v)=>v[0]-u[0]);for(let i=0;i<4;i++)data.push([0,0]);
    let lo=0,hi=Infinity,w=0,N=ss;
    let best=Infinity,lambda=0;
    const phi=(x,l)=>(x*x-Math.max(x-l,0)**2)/(2*l);
    function chord(l){
      if(l===0)return X.reduce((s,x)=>s+x,0);
      return X.reduce((s,x,i)=>s+Math.max(phi(x-K[i],l),phi(x+K[i],l)-K[i]),l/2);
    }
    function precise(l){
      if(l===0)return X.reduce((s,x)=>s+x,0);
      let val=l/2;
      for(let i=0;i<m;i++){
        let idx=A.map((a,j)=>j).filter(j=>g[j]===i&&A[j]>R[j]);
        idx.sort((v,z)=>R[v]*A[z]-R[z]*A[v]);
        let a=0,r=0,h=0;
        for(let j of idx){a+=A[j];r+=R[j];h=Math.max(h,phi(a,l)-r);}
        val+=h;
      }
      return val;
    }
    if(!L){best=0;} else for(let i=0;i<4;i++){
      let [x,k]=data[i];
      let d=Math.max(lo,2*x);
      if(d<=hi){
        let l=Math.max(d,Math.min(Math.sqrt(N),hi));
        let val=(l*l+N)/(2*l)-w;
        ok(l>0&&Math.abs(val-chord(l))<1e-8);
        if(val<best){best=val;lambda=l;}
      }
      hi=2*x;lo=Math.max(lo,x+k);w+=k;N+=4*x*k;
    }
    let left=0,right=2*L;
    for(let i=0;i<90;i++){
       let a=(2*left+right)/3,b=(2*right+left)/3;
       if(chord(a)<chord(b))right=b;else left=a;
    }
    ok(Math.abs(chord((left+right)/2)-best)<1e-7);
    let h=precise(lambda);
    let primal=0;
    function rec(i,ts,z,w){
      if(i===n){primal=Math.max(primal,Math.sqrt(z)-w);choices++;return;}
      rec(i+1,ts,z,w);
      let d=g[i],t=ts[d];
      ts[d]+=A[i];
      rec(i+1,ts,z+A[i]*(2*t+A[i]),w+R[i]);
      ts[d]=t;
    }
    rec(0,Array(m).fill(0),0,0);
    ok(primal<=h+1e-8&&h<=best+1e-8&&best<=L+1e-8);
    sets++;if(best<L-1e-8)strict++;if(best<=primal+1e-8)exact++;
    if(L<=primal+1e-8)oldExact++;
    if(h<best-1e-8)dualImprove++;
  }
  for(let v=0;v<20000;v++){
    let n=1+rng(11),m=1+rng(9);
    let a=Array.from({length:n},()=>rng(64)),r=a.map(x=>rng(v%2?16:82)),g=a.map(()=>rng(m));
    test(a,r,g);
  }
  return {sets,choices,strict,exact,oldExact,dualImprove};
}
function verifyPolarDiscount(){
  let seed=1234567,sets=0,choices=0,smaller=0,discount=0,extra=0,first=0,second=0;
  const rng=m=>{seed=(seed*48271)%2147483647;return seed%m;};
  const pos=x=>Math.max(0,x);
  function ok(x){if(!x)throw Error("polar comparison " + sets);}
  function curve(v,cuts){
    cuts.sort((a,b)=>b[0]-a[0]);
    let right=Infinity,w=0;
    for(let [t,c] of cuts.concat([[0,0]])){
      if(v>=t*t){
        let l=Math.min(right,Math.sqrt(v));
        return l?(l*l+v)/(2*l)-w/2:0;
      }
      v+=t*c;w+=c;right=t;
    }
    throw Error("curve");
  }
  for(let m=0;m<12000;m++){
    const q=[3,5,7,11,37,101][rng(6)],n=1+rng(10),g=1+rng(5);
    let terms=[],V=0,origin=0,self=0;
    let angle=Array.from({length:g},()=>({x:0,s:0,z:0,h:0}));
    for(let i=0;i<n;i++){
      let a=1+rng(99),r=rng([8,22,80][rng(3)]),b=rng(g),t=rng(q+1);
      let active=rng(7)>0,x=pos(a-r),k=Math.min(x,r);
      if(rng(4)===0)k=Math.floor(k/5)*5;
      let c=angle[b]; c.x+=x; c.s+=x-k; c.z+=pos(x-3*k);
      if(active)self+=x*x;else c.h+=x;
      origin+=r;
      terms.push([a,r,b,t,active]);
    }
    let h2=0,cor=0,L2=0,half=0,quarter=0,l=[],p=[];
    for(let {x,s,z,h} of angle){
      h2+=h*h;cor+=h*(2*x-h);L2+=x*x;half+=s*s;quarter+=z*z;
      l.push([2*x,2*(x-s)]);
      p.push([4*s,s-z],[2*x+s-z,2*x-3*s+z]);
    }
    const B1=curve(half,l), B2=curve(quarter,p), u=Math.min(B1,B2);
    let M=origin+u;
    const beta=(3*q-1)/(q*(q+1)),alpha=(2*q-1)/(q*q);
    let k=Math.max(pos(u-Math.sqrt(h2))**2,u*u-cor);
    const a=alpha*(k-self),b=beta*k-self,loss=Math.max(0,a,b);
    const final=M*M-loss;
    ok(B1<=Math.sqrt(L2)+1e-8);
    if(B1>u+1e-8)extra++;
    if(u<Math.sqrt(L2)-1e-8)smaller++;
    if(loss>1e-8){discount++;if(a>=b)first++;else second++;}
    let z=Array(g).fill(0),s=Array(g).fill(0),t=Array(g*(q+1)).fill(0);
    function rec(i,z2,rem,cut){
      if(i===n){
        choices++;
        let v=rem+Math.sqrt(z2);
        ok(v<=M+1e-7&&v*v-cut<=final+1e-6);return;
      }
      let [a,r,b,h,active]=terms[i];
      rec(i+1,z2,rem+r,cut);
      let idx=b*(q+1)+h,sv=z[b];
      z[b]+=a;
      if(active){
        cut+=2*a*(t[idx]+alpha*(s[b]-t[idx]));
        s[b]+=a;t[idx]+=a;
      }
      rec(i+1,z2+2*a*sv+a*a,rem,cut);
      if(active){s[b]-=a;t[idx]-=a;}
      z[b]=sv;
    }
    rec(0,0,0,0);sets++;
  }
  return {sets,choices,smaller,extra,discount,first,second};
}
console.log(polarCheck(),verifyPolarDiscount());
