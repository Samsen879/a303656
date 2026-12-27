// Replay in wall-20261223: python3 -I -B -S code/haar_load.py
#define ORDERS_LIBRARY
#include "../../n-tail-20261213/code/exterior.cpp"
using namespace std;

int main(int argc,char **argv) {
    check(argc==2);
    const u64 hi=stoul(argv[1]);
    check(100<=hi && hi<=1000000000);
    rlimit lim={4300ul<<20,4300ul<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    composite.assign(hi/2+1,false);
    spf.assign(hi/4+1,0);
    for(u64 i=3;i<=hi/i;i+=2) if(!composite[i/2]){
        for(u64 j=i*i;j<=hi;j+=2*i) {
            composite[j/2]=true;
            if(j<=hi/2 && !spf[j/2]) spf[j/2]=i;
        }
    }
    // For positive H, -log(1-1/H) <= (2H-1)/(2H(H-1)) when H>1.
    const u64 scale=1ull<<44;
    vector<u64> load(hi/4+1,0);
    u64 count=0;
    for(u32 p=7;p<=hi;p+=4) if(!composite[p/2]){
        const u32 h=order(9,p),g=order(25,p);
        const u64 D=u64(h)/gcd(h,g)*g,H=max(h,g);
        check(min(h,g)>=3 && (p-1)%(2*D)==0);
        u32 n=(u32)D,q=0;
        while(n>1){
            q=first(n);
            n=strip(n,q);
        }
        u64 a=ceil_div(u128(scale)*(2*H-1),2*H*(H-1));
        check(q>=3 && load[q/2]+a<2*scale);
        load[q/2]+=a;
        ++count;
    }
    u128 squares=0,large=0;
    u64 peak=0,tail=0,ntop=0;
    for(u64 q=3;q<=hi/2;q+=2){
        const u64 a=load[q/2];
        if(!a)continue;
        ++ntop;
        squares+=u128(a)*a;
        peak=max(peak,a);
        if(q<=31 || hi<=10000)cout<<"top "<<q<<" "<<a<<"\n";
        if(q>31){large+=u128(a)*a;tail=max(tail,a);}
    }
    cout<<"prefix "<<hi<<" "<<count<<" "<<ntop<<" "<<peak<<" "<<tail<<" "
        <<decimal(squares)<<" "<<decimal(large)<<"\n";
}
