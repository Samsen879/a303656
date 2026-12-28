// Replay: bash code/holdprice.sh 128 129 sample
// Extra data for the single-prime term, independent of the screening in holdout.cpp.
#pragma once
struct Charge {
    U rows=0,branch=0;
    B lo=0,hi=0;
    void update(bool over,B x,B y){
        chk(x<=y);branch+=over;rows++;lo+=x;hi+=y;
    }
};
struct Account {
    Charge sums[4];
    void pay(U D,U n,U q,bool box,bool rare,bool active,bool left){
        chk(D%q==0&&D<(1ull<<42)&&n>0&&q>=3);
        U r=D;
        do{r/=q;}while(r%q==0);
        // kappa(q)*I(r), integer numerator and denominator
        U a=q<=31?4:1,b=q<=31?3:1;
        auto use=[&](U l){
            chk(l<q);
            if(l<=31){a*=4;b*=3;}else a*=2;
        };
        for(U i=3;i*i<=r;i+=2)if(r%i==0){
            use(i);do{r/=i;}while(r%i==0);
        }
        if(r>1)use(r);
        chk(a<=(1ull<<22)&&b<=59049);
        // v/1280 bounds D*max(1/D,2.1/(Dn)^(2/3)) from above.
        constexpr U Q=1280,T=2688;
        B L=B(T)*T*T*D;
        U v=Q;bool over=L>B(Q)*Q*Q*n*n;
        if(over){
            B e=(L-1)/(B(n)*n);
            U x=0;
            for(U bit=1<<25;bit;bit>>=1){
                U z=x+bit;
                if(B(z)*z*z<=e)x=z;
            }
            v=x+1;
            chk(v>Q&&B(v)*v*v>e);
        }
        chk(v<=1ull<<26);
        B num=B(5)*a<<64,den=B(D)*b*Q;
        B lo=(v-over)*num/den,hi=(v*num+den-1)/den;
        bool flags[4]={box,rare,active,left};
        for(int i=0;i<4;i++)if(flags[i])sums[i].update(over,lo,hi);
    }
};
inline void export_fee(ostream& out,const Account& bill,int j){
    for(int i=0;i<4;i++){
        auto& c=bill.sums[i];
        out<<j<<' '<<i<<' '<<c.rows<<' '<<c.branch<<' '<<wide(c.lo)<<' '<<wide(c.hi)<<'\n';
    }
}
