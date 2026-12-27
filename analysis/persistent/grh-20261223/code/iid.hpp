// Here: bash code/iid.sh 52 4 400
// Called by twomarks.cpp under -DIID. Two independent uniform exponents.
int policy;
U maxJ=0, opcount=0, pairs=0;
V work;
void jump(const V& x,V& out,const Group& g,U mx){
    check(mx<LIM);
    int p=g.lo,q=g.hi,b=g.b;
    check(p>13);
    int K=1;B z=p;
    while(B(2*(K+2))*mx>z*512){z*=p;K++;check(K<24);}
    maxJ=max(maxJ,U(K));
    fill(out.begin(),out.end(),512);
    work.resize(A);
    B pow=1;
    for(int k=1;k<=K;k++,pow*=p){
        int dm=floorlog(k+1);
        U num=(2<<dm)-(k+1),den=k+1;
        B div=pow*q*den*den;
        auto cf=[&](U f){return U((B(q-1)*T*f+div-1)/div);};
        U a=cf(num),c=cf(den-num);
        // Each summand has two independent shifts. First shift the columns
        // and round upward. Then shift this sum along the rows.
        int move[25];
        for(int j=0;j<=k;j++)move[j]=min(N,b*j);
        for(int m=0;m<=M;m++){
            int from=min(M,m+dm),to=min(from+1,M);
            // Reuse the previous column sum whenever both lower indices saturate.
            if(m==0||m-1+dm<M){
                for(int i=0;i<L;i++){
                    const U*s=x.data()+A*from+L*i,*t=x.data()+A*to+L*i;
                    U*v=work.data()+L*i;
                    for(int l=0;l<L;l++){
                        U y=0,r=0;
                        for(int j=0;j<=k;j++){
                            int id=min(N,l+move[j]);y+=s[id];if(c)r+=t[id];
                        }
                        v[l]=U((B(a)*y+B(c)*r+T-1)>>C);
                    }
                }
            }
            U* v=out.data()+m*A;
            for(int j=0;j<=k;j++){
                int dx=move[j];
                for(int i=0;i<L;i++){
                    const U* row=work.data()+L*min(N,i+dx);
                    U* at=v+L*i;
                    for(int t=0;t<L;t++)at[t]+=row[t];
                }
            }
        }
    }
    opcount++;
}
struct Fee{U y,x;};
struct Charges{
    int p,b,k,hue;
    vector<int> bins;
    vector<Fee> table;
    Charges(const Group& g,int label):p(g.lo),b(g.b),k(max(1,(N+b-1)/b)),hue(label),bins(L),table(k*k*(M+1)){
        F w=wgt(p),z=sigma(p),lam=z/(1+w*z),c=lam*w;
        vector<F> a(k);
        F amp=frac(p,p-1);
        if(p>97){a[0]=1;for(int i=1;i<k;i++)a[i]=a[i-1]/p;}
        for(int i=0;i<L;i++)bins[i]=max(0,(N-i+b-1)/b-1);
        for(int m=0;m<=M;m++){
            U tau=U(1)<<m;
            F x=w*tau/p;
            F t=p>97?frac(policy,1000):F(1);
            if(p>97&&x>2)t=2*t/x;
            if(m==M)t=0;
            F rho=t*(2-t);
            F Q0=F(1)-frac(rate(p),1000)*(hue==2);
            F Q1=F(1)-frac(rate(p),1000)*(hue>=1);
            F f1=2,f2=1;
            if(m<M){
                if(x<=1){f1=x;f2=0;}
                else{f1=2-1/x;f2=1-1/x;}
            }
            F highA=x*amp*amp/4,highB=amp/2;
            F gap=t*c*min(highA,highB);
            for(int i=0;i<k;i++)for(int j=0;j<k;j++){
                bool l=a[i]==1,r=a[j]==1;
                F paid=0;
                if(l&&r)paid=(Q0+Q1)*f1/2;
                else if(l||r)paid=(l?Q0:Q1)*f2;
                // g.lo maximizes the two bounds for the contribution of higher powers.
                if(x<=1&&m<M)paid+=x*(amp*amp*a[i]*a[j]-int(l&&r));
                else paid+=amp*(a[i]+a[j])-int(l)-int(r);
                F mix=(l!=r)?F(1):F(a[i]+a[j]-2*a[i]*a[j]);
                paid+=mix*gap;
                F cost=p*lam*rho*(1-a[i])*(1-a[j])/tau;
                check(paid>=0&&paid<3&&cost>=0);
                U pen=lower(cost,S/(one*one));check(pen<=S);
                table[(m*k+i)*k+j]={upper(paid,S),pen};
            }
        }
    }
};
// Independent initial choices grouped by their discretized coordinates.
// Each pair is interpolated with the product of its two corner weights.
B iid_initial(const vector<pair<int,int>>& val,int m,int a,int b){
    struct Bin{int i;U low,high;};
    vector<Bin> y;
    for(auto [u,r]:val){
        if(y.empty()||y.back().i!=u)y.push_back({u,0,0});
        auto& e=y.back();e.low+=1000-r;e.high+=r;
    }
    pairs+=U(y.size())*y.size();
    B sums[2]={};
    for(int s=0;s<2;s++){
        if((s==0?a:b)==0)continue;
        for(auto row:y){
            U* e0=answer[0].data()+(m+s)*A+L*row.i;
            U* e1=answer[1].data()+(m+s)*A+L*row.i;
            U* e2=answer[2].data()+(m+s)*A+L*row.i;
            B sum0=0,sum1=0;
            for(auto col:y){
                int j=col.i;
                sum0+=B(col.low)*e0[j]+B(2*col.high)*e1[j];
                sum1+=B(col.high)*e2[j];
            }
            sums[s]+=sum0*row.low+sum1*row.high;
        }
    }
    return sums[0]*a+sums[1]*b;
}
