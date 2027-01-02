// Replay: g++ -std=c++17 -O3 code/q31wide.cpp -o .work/q31wide && .work/q31wide
#define TEST_Q31
#include "q31range.cpp"
static U naive(U p,U a,U h){
    U s=1;
    for(;h;h>>=1){
        if(h&1)s=B(s)*a%p;
        a=B(a)*a%p;
    }
    return s;
}
template<int a> static void trial(const Mod& m,U h,U& narrow){
    const U r=U(B(a)*m.one%m.m);
    narrow+=(r!=(a*m.one)%m.m);
    const U s=naive(m.m,a,h);
    check(m.power<a>(h)==B(s)*m.one%m.m);
    check(m.pass<a>(h)==(s==1||s==m.m-1));
    check(std::gcd(m.diff<a>(h),m.m)==std::gcd(s>0?s-1:1,m.m));
}
int main(){
    U leak[4]={},seed=1327,n=0;
    auto next=[&](){return seed=seed*6364136223846793005ULL+1;};
    for(int j=19;j<=60;++j){
        U base=U(1)<<j;
        for(int k=0;k<2048;++k){
            U p=(base+((next()>>2)&(base-1)))|3;
            U h=1+((next()>>3)&((base>>1)-1));
            if(k==0)p=2*base-1,h=1;
            Mod m(p);
            trial<3>(m,h,leak[0]);
            trial<5>(m,h,leak[1]);
            trial<9>(m,h,leak[2]);
            trial<25>(m,h,leak[3]);
            ++n;
        }
    }
    check(!leak[0]&&!leak[1]&&!leak[2]&&leak[3]);
    std::cout<<"pairs "<<n<<" checks "<<4*n<<" old 25 discrepancies "<<leak[3]<<"\nPASS\n";
}
