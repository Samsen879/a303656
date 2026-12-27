// Replay here: python3 -I -B -S code/haar_energy.py
#define ORDERS_LIBRARY
#include "../../n-tail-20261213/code/exterior.cpp"
using namespace std;
struct Record{
    u32 q,r,H;
    bool operator<(const Record& y)const{
        return q<y.q || (q==y.q && r<y.r);
    }
};
constexpr u64 units=1ull<<56;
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
    vector<Record> labels;
    labels.reserve(hi/30+3000);
    u32 big=0;
    for(u32 p=7;p<=hi;p+=4) if(!composite[p/2]){
        const u32 h=order(9,p),g=order(25,p);
        const u64 D=u64(h)/gcd(h,g)*g;
        check(min(h,g)>=3 && (p-1)%(2*D)==0);
        u32 n=(u32)D,q=0;
        while(n>1){q=first(n);n=strip(n,q);}
        u32 r=strip((u32)D,q);
        check(r<100000000);
        labels.push_back({q,r,max(h,g)});
        big=max(big,r);
    }
    sort(labels.begin(),labels.end());
    vector<u64> sums(big+1);
    vector<pair<u32,u32>> divs,touched;
    u128 total[6]={};
    u64 buckets=0,terms=0;
    for(size_t i=0;i<labels.size();){
        u32 q=labels[i].q;
        ++buckets;
        touched.clear();
        while(i<labels.size() && labels[i].q==q){
            u32 r=labels[i].r;
            u64 x=0;
            while(i<labels.size() && labels[i].q==q && labels[i].r==r){
                x+=ceil_div(units,labels[i].H);
                check(x<units);
                ++i;
            }
            divs.clear();
            divs.emplace_back(1,1);
            u32 z=r;
            while(z>1){
                u32 f=first(z),a=1,k=divs.size();
                while(z%f==0){
                    z/=f;
                    a*=f;
                    for(u32 j=0;j<k;++j){
                        auto [d,phi]=divs[j];
                        divs.emplace_back(d*a,phi*(a-a/f));
                    }
                }
            }
            for(auto [d,phi]:divs){
                if(!sums[d])touched.emplace_back(d,phi);
                sums[d]+=x;
                check(sums[d]<units);
            }
        }
        u128 tmp=0;
        for(auto [d,phi]:touched){
            auto a=sums[d];
            u128 sq=u128(a)*a;
            check(sq<=u128(units)*units/phi);
            tmp+=sq*phi;
            ++terms;
            check(tmp<u128(units)*units);
            sums[d]=0;
        }
        auto &b=total[band(q)];
        b+=tmp;
        check(b<u128(units)*units);
        if(hi<=10000)cout<<"q "<<q<<" "<<decimal(tmp)<<"\n";
    }
    cout<<"head "<<hi<<" "<<labels.size()<<" "<<buckets<<" "<<big<<" "<<terms<<"\n";
    for(int i=0;i<6;++i)cout<<"sum "<<i<<" "<<decimal(total[i])<<"\n";
}
