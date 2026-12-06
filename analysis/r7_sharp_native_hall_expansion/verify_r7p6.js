function runP6() {
  const S=[2,4,6,8,10,14,26,28,34], report=[];
  function assert(ok,msg){if(!ok)throw Error(msg);}
  function norms(q){
    const sq=[...new Set(Array.from({length:q},(_,a)=>a*a%q))];
    const set=new Set();
    for(const a of sq)for(const b of sq)set.add((a+b)%q);
    return set;
  }
  function trueNorm(n){
    if(n<0)return false;
    for(let a=0;a*a<=n;a++){
      const b=Math.floor(Math.sqrt(n-a*a));
      if(a*a+b*b===n)return true;
    }
    return false;
  }
  function transport(q,num,mods,odd,A,expected){
    const local=mods.map(m=>[m,norms(m)]);
    const R=[];
    for(let r=0;r<q;r++)if((!odd||r%2===1)&&local.every(([m,N])=>N.has(r%m)))R.push(r);
    assert(R.length===expected,"source count");
    const n=R.length,V=n+q+2,sink=V-1;
    const E=2*(n*10+q),head=new Int32Array(V).fill(-1);
    const to=new Int32Array(E),next=new Int32Array(E),cap=new Int32Array(E);
    const edgeIds=new Int32Array(n*9);let used=0;
    function edge(u,v,c){
      const id=used;
      to[used]=v;cap[used]=c;next[used]=head[u];head[u]=used++;
      to[used]=u;cap[used]=0;next[used]=head[v];head[v]=used++;
      return id;
    }
    for(let i=0;i<n;i++){
      edge(0,i+1,num);
      for(let j=0;j<9;j++)edgeIds[9*i+j]=edge(i+1,n+1+(R[i]+S[j])%q,num);
    }
    for(let t=0;t<q;t++)edge(n+1+t,sink,27);
    assert(used===E,"edge allocation");
    const level=new Int32Array(V),ptr=new Int32Array(V),queue=new Int32Array(V);
    function bfs(){
      level.fill(-1);let l=0,r=1;queue[0]=0;level[0]=0;
      while(l<r){
        const u=queue[l++];
        for(let e=head[u];e!==-1;e=next[e])if(cap[e]>0&&level[to[e]]===-1){
          level[to[e]]=level[u]+1;queue[r++]=to[e];
        }
      }
      return level[sink]!==-1;
    }
    function push(u,f){
      if(u===sink)return f;
      for(let e=ptr[u];e!==-1;e=next[e]){
        ptr[u]=e;const v=to[e];
        if(cap[e]>0&&level[v]===level[u]+1){
          const g=push(v,Math.min(f,cap[e]));
          if(g){cap[e]-=g;cap[e^1]+=g;return g;}
        }
      }
      ptr[u]=-1;return 0;
    }
    let flow=0;
    while(bfs()){
      ptr.set(head);let f;
      while((f=push(0,2147483647))>0)flow+=f;
    }
    assert(flow===num*n,"maxflow did not saturate");
    const F=Int32Array.from(edgeIds,e=>cap[e^1]);
    // Independently reconstruct source residues from squares modulo the FULL q.
    const sq=[...new Set(Array.from({length:q},(_,a)=>a*a%q))];
    const left=odd?sq.filter(a=>a%4===0):sq;
    const right=odd?sq.filter(a=>a%4===1):sq;
    const direct=new Uint8Array(q);
    for(const a of left)for(const b of right)direct[(a+b)%q]=1;
    const directR=[];for(let r=0;r<q;r++)if(direct[r])directR.push(r);
    assert(directR.length===n&&directR.every((r,i)=>r===R[i]),"CRT/direct mismatch");
    function check(data){
      const incoming=new Int32Array(q);
      for(let i=0;i<n;i++){
        let total=0;
        for(let j=0;j<9;j++){
          const f=data[9*i+j];assert(f>=0&&Number.isInteger(f),"nonnegative integers");
          total+=f;incoming[(R[i]+S[j])%q]+=f;
        }
        assert(total===num,"row sum");
      }
      for(const f of incoming)assert(f<=27,"capacity");
      return incoming;
    }
    const incoming=check(F);
    // Move one unit within a row: preserve row sum, force a saturated column to 28.
    let control;
    outer:for(let i=0;i<n;i++)for(let j=0;j<9;j++)if(F[9*i+j]>0)
      for(let k=0;k<9;k++)if(k!==j&&incoming[(R[i]+S[k])%q]===27){
        const bad=F.slice();bad[9*i+j]--;bad[9*i+k]++;
        let rejected=false;
        try{check(bad);}catch(e){rejected=e.message==="capacity";}
        assert(rejected,"negative control failed");
        control={source:R[i],from:S[j],to:S[k]};break outer;
      }
    assert(control,"no negative control");
    assert(A.length===27&&A.every(trueNorm),"actual source norms");
    const image=new Set(A.flatMap(a=>S.map(s=>a+s)));
    assert(image.size===num,"actual sharpness");
    const index=new Map(R.map((r,i)=>[r,i])),load=new Map([...image].map(t=>[t,0]));
    for(const a of A)for(let j=0;j<9;j++){
      const t=a+S[j];load.set(t,load.get(t)+F[9*index.get(a%q)+j]);
    }
    assert([...load.values()].every(v=>v===27),"actual target loads");
    report.push({q,rows:n,row_sum:num,column_cap:27,flow,actual_sources:27,
      actual_targets:image.size,negative_control:control});
  }
  const even=[0,1,2,4,5,8,9,10,13,16,17,18,20,25,26,29,
    32,34,36,37,40,41,45,49,50,52,53].map(n=>2*n);
  const odd=[1,5,9,13,17,25,29,37,41,45,49,53,61,65,73,81,85,89,
    97,101,109,113,117,121,125,137,145];
  transport(28224,68,[64,9,49],false,even,9933);
  transport(213444,83,[4,9,49,121],true,odd,33411);
  assert(new Set([...even,...odd].flatMap(a=>S.map(s=>a+s))).size===151,"mixed sharpness");
  const x=1425448, U=(x,H)=>{let n=0;for(let t=x+1;t<=x+H;t++)if(S.some(s=>trueNorm(t-s)))n++;return n;};
  assert(U(x,11)===0&&U(x,12)===1,"H11/H12");
  assert(U(1853900,15)===0&&U(1853899,1)===1&&U(1853915,1)===1,"zero window");
  assert(U(168,1)===0&&169===4**2+11**2+3**3+5,"original positive control");
  return {status:"ALL INTEGER PROOF CHECKS PASS",transport:report};
}

function actualControls() {
  const S=[2,4,6,8,10,14,26,28,34],X=1000000,M=2*X+32;
  const ok=(c,m)=>{if(!c)throw Error(m);};
  const b=new Uint8Array(M+1),P=new Int32Array(M+1);
  for(let a=0;a*a<=M;a++)for(let c=a;a*a+c*c<=M;c++)b[a*a+c*c]=1;
  for(let n=1;n<=M;n++)P[n]=P[n-1]+b[n];
  const B=(y,H)=>P[y+H]-P[y], U=(x,H)=>{
    let z=0;for(let n=x+1;n<=x+H;n++)if(S.some(s=>n>=s&&b[n-s]))z++;return z;
  };
  const H=12,marg=S.map(s=>{let c=0;for(let x=X;x<2*X;x++)if(B(x-s,H)===0)c++;return c;});
  const joint=[];
  for(let x=X;x<2*X;x++)if(S.every(s=>B(x-s,H)===0))joint.push(x);
  ok(marg.every(c=>c===32867),"marginal counts");
  ok(JSON.stringify(joint)==="[1853900,1853901,1853902,1853903]","joint starts");
  ok(4n*1000000n**8n>32867n**9n,"independence inequality");
  ok(joint.every(x=>U(x,H)===0),"direct complete-box zeros");
  let negative=0;for(let x=X;x<2*X;x++)if(S.every(s=>B(x-s,27)===0))negative++;
  ok(negative===0,"H27 negative event control");
  const A=[];for(let m=34;m<=410;m++)if(b[m])A.push(m);
  const image=new Set(A.flatMap(a=>S.map(s=>a+s))),targets=[];
  for(let n=36;n<=444;n++)if(S.some(s=>b[n-s]))targets.push(n);
  ok(A.length===134&&image.size===401&&targets.length===405,"native counts");
  const extra=targets.filter(n=>!image.has(n)),exceptions=[];
  for(let n=36;n<=444;n++)if(!targets.includes(n))exceptions.push(n);
  ok(JSON.stringify(extra)==="[37,440,441,442]","boundary repairs");
  ok(JSON.stringify(exceptions)==="[169,217,349,421]","native exceptions");
  return {status:"ACTUAL CONTROLS PASS",X,H,marginal_empty_counts:marg,joint_empty_starts:joint,
    H27_joint_count:negative,native:{x:35,H:409,inner_norms:134,inner_image:401,U:405,
    boundary_repairs:extra,exceptions}};
}

function nativeGate(N=10000) {
  const S=[2,4,6,8,10,14,26,28,34],b=new Uint8Array(N+1).fill(1),
    composite=new Uint8Array(N+1),u=new Uint8Array(N+1),C=new Int32Array(N+1),P=new Int32Array(N+1);
  const ok=(c,m)=>{if(!c)throw Error(m);};
  for(let p=2;p<=N;p++)if(!composite[p]){
    for(let m=2*p;m<=N;m+=p)composite[m]=1;
    if(p%4===3)for(let m=p;m<=N;m+=p){
      let n=m,v=0;while(n%p===0){n/=p;v++;}if(v%2)b[m]=0;
    }
  }
  for(let m=0;m<=N;m++)if(b[m])for(const s of S)if(m+s<=N)u[m+s]=1;
  for(let n=1;n<=N;n++){C[n]=C[n-1]+b[n];P[n]=P[n-1]+u[n];}
  function oracle(p,q){
    let maximum=-Infinity,arg=-1,minimum=Infinity,witness;
    for(let y=67;y<=N;y++){
      const x=y-33,value=q*P[x]-p*C[x-2];
      if(value>maximum){maximum=value;arg=x;}
      const slack=q*P[y]-p*C[y-34]-maximum;
      if(slack<minimum){minimum=slack;witness={x:arg,H:y-arg,
        B:C[y-34]-C[arg-2],U:P[y]-P[arg]};}
    }
    return {p,q,minimum_slack:minimum,witness};
  }
  const a=oracle(3,1),c=oracle(405,134);
  let empty=0,run=0;
  for(let m=33;m<=N-34;m++){if(!b[m])run++;else{empty+=run*(run+1)/2;run=0;}}
  empty+=run*(run+1)/2;
  const total=(N-66)*(N-65)/2;
  if(N===10000){
    ok(a.minimum_slack===3&&c.minimum_slack===0,"oracle minima");
    ok(c.witness.x===35&&c.witness.H===409&&c.witness.B===134&&c.witness.U===405,"best witness");
    ok(total===49347145&&total-empty===49325316,"domain counts");
  }
  return {status:"FINITE NATIVE GATE PASS",N,total_windows:total,positive_inner_windows:total-empty,
    tests:[a,c],scope:"Finite domain only; U >= 3 B_inner globally remains a candidate."};
}

console.log(JSON.stringify({proof:runP6(),controls:actualControls(),native:nativeGate()},null,2));

