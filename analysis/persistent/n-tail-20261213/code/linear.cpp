// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/linear.cpp -o .work/linear && .work/linear 10000000 400000000 59 93987 10443
#define COMPRESS_LIBRARY
#include "compress.cpp"
// One-direction linear prices from the head for a finite list of (q,h,g).
int main(int argc,char**argv){
    if(argc<6||argc%3)throw invalid_argument("lo hi [q h g] ...");
    u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    check(hi<=400000000&&lo>=3&&lo<hi);
    rlimit lim{256UL<<20,256UL<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    sieve(lo,hi);
    cout<<"panel "<<lo<<" "<<hi<<" "<<panel.size()<<"\n";
    for(int k=3;k<argc;k+=3){
        const u32 q=stoul(argv[k]),h=stoul(argv[k+1]),g=stoul(argv[k+2]);
        check(q>=3&&q<=1000000&&h>0&&g>0&&h<=1000000&&g<=1000000&&(h%q==0||g%q==0));
        const u32 H=max(h,g),m=strip(h,q),n=strip(g,q);
        check(lcm(u64(m),u64(n))<=1000000);
        const u32 r=lcm(m,n);
        auto primes_of=[](u32 a){
            int x=0,y=0;
            for(u32 l=3;l<=a/l;l+=2)if(a%l==0){
                (l<=31?x:y)++;a=strip(a,l);
            }
            if(a>1)(a<=31?x:y)++;
            return pair<int,int>{x,y};
        };
        auto [i,j]=primes_of(r);
        u128 lower[21][21]{},size[21][21]{};
        auto [left,right]=equal_range(panel.begin(),panel.end(),Order{q,h,g});
        for(auto it=left;it!=right;it++){
            auto y=*it;
            const u32 a=strip(y.h,q),b=strip(y.g,q),s=lcm(a,b);
            u32 u=gcd(a,m),v=gcd(b,n);
            auto [x,z]=omega2(s);
            auto [e,f]=primes_of(gcd(r,s));
            const u64 den=max(u64(H)*max(y.h/u,y.g/v),u64(max(y.h,y.g))*max(h/u,g/v));
            check(den>0&&i+x>=e&&j+z>=f&&i+j+x+z-e-f<=20);
            size[i+x-e][j+z-f]++;
            lower[i+x-e][j+z-f]+=grid/den;
        }
        cout<<"target "<<q<<" "<<h<<" "<<g<<" "<<(right-left)<<"\n";
        for(int a=0;a<=20;a++)for(int b=0;a+b<=20;b++)if(size[a][b])
            cout<<"weight "<<a<<" "<<b<<" "<<decimal(size[a][b])<<" "<<decimal(lower[a][b])<<"\n";
    }
}
