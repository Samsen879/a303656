// Here: bash code/ordweighted.sh 8 (included by ordcap.cpp only with ORDWEIGHT)
struct PriceScale{
    int N,u;
    vector<int> js;
    V g,coeff,delta,off,tail;
    static vector<int> limits(int n){
        if(n==32)return {0,3,6,10,12,18,24,32};
        check(n==2048);
        vector<int> a={0,18,52,54,60,72,76,80,84,86,88,90,92,94,95,96,97,98,99,100,
                       101,102,103,104,106,108,110,112,116,120,124,128,132,136,140,
                       142,144,146,147,148,149,150,151,152,153,154,155,156,157,158,
                       159,160,162,164,168,170,172,173,176,184,192,208,224,240,256};
        return a;
    }
    static Z radical(int n,int m){
        Z a,y;
        mpz_setbit(a.get_mpz_t(),272*n+m);
        if(!mpz_root(y.get_mpz_t(),a.get_mpz_t(),n))++y;
        return y;
    }
    void setup(int m,int n,const vector<int>& j){
        u=m;N=n;js=j;
        for(auto v:{&g,&delta,&off,&tail})v->resize(N+1);
#if defined(ORDANGLE) || defined(ORDSMALL)
        constexpr int denom=32;
#else
        constexpr int denom=64;
#endif
        g[0]=S;Z q=radical(denom*u,1);
        for(int i=1;i<=N;i++)g[i]=hi(g[i-1]*q);
        for(int k:js)coeff.push_back(radical(denom/2,-k));
        check(g.back()<=S*(Z(1)<<(2048/denom+1))&&is_sorted(g.begin(),g.end()));
    }
    void update(int b,const V& x,const Z& w,const V& W,V& result){
        // Hold the common prefix sums exactly, then subtract two identical prefixes.
        delta[0]=0;
        for(int i=1;i<=N;i++)delta[i]=delta[i-1]+(g[i]-g[i-1])*x[i];
        for(int i=0;i<=js.back()*u;i++)off[i]=g[i]*x[i]-delta[i];
        auto eval=[&](int i,int k,Z& total){
            if(W[i]==0)return;
            int h=min(N,i+b);
            check(0<=k&&k<=N-h);
            Z v=g[h]*(off[k]+delta[N-h]);
            check(v>=0);
            mpz_cdiv_q_2exp(v.get_mpz_t(),v.get_mpz_t(),544);
            v*=v;
            mpz_addmul(total.get_mpz_t(),v.get_mpz_t(),W[i].get_mpz_t());
        };
        for(int i=N;i>=0;i--){
            if(i==N)tail[i]=0;else tail[i]=tail[i+1];
            eval(i,0,tail[i]);
        }
        for(size_t t=0;t<js.size();t++){
            int k=max(0,js[t]*u-b);Z v=tail[k];
            for(int i=0;i<k;i++)eval(i,k-i,v);
            v*=w;
            v*=coeff[t];
            mpz_cdiv_q_2exp(v.get_mpz_t(),v.get_mpz_t(),4*272);
            result[t]+=v;
        }
    }
};
