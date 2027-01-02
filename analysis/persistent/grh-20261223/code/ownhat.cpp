// Here: bash code/ownhat.sh 226 6 0 18 1 30 54 76
#define main linegrid_baseline
#define SLOPE_GRID
#include "linegrid.cpp"
#undef main
// The score attached to a bucket never includes q or the common column.
int main(){
    static_assert(numeric_limits<double>::is_iec559);
    assert(fesetround(FE_UPWARD)==0);
    volatile double d=1,e=0x1p-100;
    assert(d+e>1 && -(-d+e)<1);
    int count;
    assert(scanf("%d%d%d%d%d%d%d%d%d",&J,&m,&Y,&g,&bits,&which,&unit,&T,&count)==9);
    assert(count>=1 && count<=16);
    vector<int> low(count),id(T+1);
    for(auto &v:low)assert(scanf("%d",&v)==1);
    assert(low[0]==0&&low.back()<=T);
    for(int i=1;i<count;i++)assert(low[i]>low[i-1]);
    for(int i=0;i<=T;i++)id[i]=upper_bound(low.begin(),low.end(),i)-low.begin()-1;
    N=J*g;R=T+1;
    int rows=(14-Y)*4+1;
    Vec A((N+1)*R),B(N+1);
    vector<Vec> W(count);
    for(auto& v:W)v=init();
    A[0]=B[0]=1;
    auto advance_all=[&](int k,int t,Family f){
        Vec h;
        transfer(A,h,k,f.A,t,1);add(A,h);
        for(auto& v:W){transfer(v,h,k,f.W,t,-1);add(v,h);}
        transfer(B,h,k,f.B,t,0);add(B,h);
    };
    int k;
    while(true){
        assert(scanf("%d",&k)==1);if(!k)break;
        advance_all(k,0,readfamily());
    }
    vector<Birth> large(80*g+2);
    vector<Top> qp(80*g+1);
    for(int i=18*g;i<=80*g+1;i++){
        int t;assert(scanf("%d%d",&k,&t)==2&&i==k);
        large[i]={t,readfamily(),readfamily()};
        if(i<=80*g){
            assert(scanf("%d",&t)==1);
            Top a{t,readfamily(),num(),Vec(rows)};
            for(auto&v:a.fee)v=num();
            qp[i]=a;
        }
    }
#ifdef OWN_MANY
    assert(J==256 && g==8 && 5<=Y && Y<=9 && rows>=6);
    array<Scalar,4> lift;
    for(auto& a:lift)a=num();
#endif
    assert(scanf("%d",&k)==EOF);
    printf("J m y g level parity unit count %d %d %d %d %d %d %d %d\n",J,m,Y,g,bits,which,unit,rows);
    for(int i=18*g;i<=48*g+1;i++){
        auto b=large[i];
        advance_all(i+1,b.t,b.f);advance_all(i+1,0,b.h);
        if(i==18*g)continue;
        k=i-1;auto& f=qp[k];Vec extra,D;
        transfer(A,extra,k+1,f.f.A,0,1);
        transfer(B,D,k+1,f.f.B,0,0);add(D,B);tail(D,1);
        vector<Vec> U(count,Vec(A.size()));
        for(int l=0;l<=N;l++)for(int t=0;t<=T;t++){
            int x=id[t];
            U[x][l*R+t]=extra[l*R+t];
        }
        for(int l=0;l<=N;l++)for(int t=0;t<=T;t++){
            int x=id[t];
            U[x][l*R+min(T,t+f.t)]+=A[l*R+t];
        }
        for(auto& v:U)tail(v,R);
        printf("%d",k);
#ifdef OWN_MANY
        for(int a=0;a<4;a++)for(int j=0;j<6;j++){
            int z=(226+10*a-1-Y)*g-j*(g/4)-k-1;
            assert(0<z && z<N);
            Scalar ysum=0;
            for(int n=0;n<count;n++)ysum+=one(U[n],D,W[n],z);
            double val=asdouble(f.base*f.fee[j]*lift[a]*ysum);
            printf(" %a",val);
        }
#else
        for(int j=0;j<rows;j++){
            int z=(J-1-Y)*g-j*(g/4)-k-1;
            Scalar ysum=0;
            for(int n=0;n<count;n++)ysum+=one(U[n],D,W[n],z);
            double val=asdouble(f.base*f.fee[j]*ysum);
            printf(" %a",val);
        }
#endif
        printf("\n");
        if(k%(8*g)==0)fprintf(stderr,"k %d CPU %.4f\n",k,double(clock())/CLOCKS_PER_SEC);
    }
    assert(fegetround()==FE_UPWARD);
    return 0;
}
