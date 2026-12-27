// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/staircap.cpp -o .work/staircap && .work/staircap 10000000 400000000 > .work/cap400.txt
#define ORDERS_LIBRARY
#include "exterior.cpp"
#include <unordered_map>
struct Entry {
    u32 q,r,H,L;
    bool operator<(const Entry& s) const {
        if(q!=s.q)return q<s.q;
        if((u64)H*s.L!=(u64)s.H*L)return (u64)H*s.L>(u64)s.H*L;
        if(r!=s.r)return r<s.r;
        return L<s.L;
    }
};
struct Div {u32 e;u64 bnum,in,iden;};
u128 mul(u128 a,u128 b){check(!b||a<=~u128(0)/b);return a*b;}
u128 plus_checked(u128 a,u128 b){check(a<=~u128(0)-b);return a+b;}
u64 to64(u128 a){check((a>>64)==0);return a;}
u128 quotient_grid(u128 a,u128 b,bool hi){check(b);return !a?0:hi?(a-1)/b+1:a/b;}
void factors(u32 r,vector<Div>& v) {
    v.clear();v.push_back({1,1,1,1});
    while(r!=1){
        u32 l=first(r),u=l<=31?4:2,t=l<=31?3:1,z=1;
        auto n=v.size();
        do {
            z*=l;
            r/=l;
            u64 b=z==l?(u64)t*l-u:(u64)t*(z-z/l);
            for(size_t j=0;j<n;j++){
                Div d=v[j];
                v.push_back({d.e*z,d.bnum*b,d.in*u,d.iden*t});
            }
        }while(r%l==0);
    }
}
int main(int argc,char **argv){
    if(argc!=3)throw invalid_argument("lo hi (open,closed]");
    u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    check(lo>=3&&lo<hi&&hi<=1100000000);
    rlimit mem{2900ull<<20,2900ull<<20};
    check(!setrlimit(RLIMIT_AS,&mem));
    auto start=chrono::steady_clock::now();
    auto seconds=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    composite.assign(hi/2+1,false);spf.assign(hi/4+1,0);
    for(u32 i=3;i<=hi/i;i+=2)if(!composite[i/2])for(u32 j=i*i;j<=hi;j+=2*i){
        composite[j/2]=true;
        if(j<=hi/2&&!spf[j/2])spf[j/2]=i;
    }
    vector<Entry> rows;
    rows.reserve(hi/30+10000);
    for(u32 p=7;p<=hi;p+=4)if(p>lo&&!composite[p/2]){
        u32 h=order(9,p),g=order(25,p),H=max(h,g),D=h/gcd(h,g)*g;
        check(D>1&&(p-1)%(2*D)==0&&D%H==0);
        u32 q=0;
        for(u32 n=D;n>1;n/=q)q=first(n);
        u32 r=strip(D,q);
        check(H>=D/r&&D/r==max(h/strip(h,q),g/strip(g,q)));
        rows.push_back({q,r,H,D/r});
    }
    sort(rows.begin(),rows.end());
    cout<<"input "<<lo<<" "<<hi<<" "<<rows.size()<<" 56 78 72\n";
    cerr<<"sieve and sort seconds "<<seconds()<<" rows "<<rows.size()<<endl;
    using Sum=array<u64,2>;
    vector<Div> ds;
    unordered_map<u32,Sum> buckets;
    u128 ans[6][2]{},old[6][2]{};
    u64 count[6]{},num[6]{},valid[6]{},rounds[6]{};
    u32 prev=0;
    for(const Entry& p:rows){
        u32 k=band(p.q),f=p.q<=31?4:1,t=p.q<=31?3:1;
        if(p.q!=prev){buckets.clear();prev=p.q;rounds[k]++;}
        count[k]++;
        factors(p.r,ds);
        const auto end=ds.back();
        check(end.e==p.r&&end.in<=(1u<<20)&&end.iden<=59049);
        Sum w;
        for(int i=0;i<2;i++)w[i]=to64(quotient_grid((u128)end.in<<56,end.iden*p.H,i));
        for(const Div& v:ds){
            ++num[k];
            check(v.bnum<=v.iden*v.e);
            u64 den=(u64)p.L*v.in,sub=(v.iden*v.e-v.bnum)*p.L;
            u64 a=v.iden*p.H;
            u64 val=a<=sub?0:min(p.L*v.bnum,a-sub);
            if(val)++valid[k];
            Sum& s=buckets[v.e];
            for(int i=0;i<2;i++){
                u128 z=quotient_grid(mul(w[i],(u128)2*s[i]+w[i]),1ull<<34,i);
                u128 zz=mul(z,f);
                old[k][i]=plus_checked(old[k][i],quotient_grid(mul(zz,v.bnum),v.in*t*64,i));
                if(val)ans[k][i]=plus_checked(ans[k][i],quotient_grid(mul(zz,val),den*t*64,i));
                s[i]=to64((u128)s[i]+w[i]);
            }
        }
    }
    for(int k=0;k<6;k++){
        cout<<"band "<<k<<" "<<count[k]<<" "<<rounds[k]<<" "<<num[k]<<" "<<valid[k];
        for(auto x:ans[k])cout<<" "<<decimal(x);
        for(auto x:old[k])cout<<" "<<decimal(x);
        cout<<"\n";
    }
    rusage u{};getrusage(RUSAGE_SELF,&u);
    cerr<<"time "<<seconds()<<" peak KiB "<<u.ru_maxrss<<endl;
}
