// Here, after raydata.cpp: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/rays_profile.cpp -o .work/rays_profile && .work/rays_profile .work/rays2b.bin
#define RAYDATA_LIBRARY
#include "raydata.cpp"
using Key=pair<u32,u32>;
struct Profile{
    u64 rays=0,mult=0,layers=0,direct=0,hvy=0,sparse=0;
};
Profile stats[11];
vector<uint16_t> firstp;
u32 countd(u32 v){
    u32 b=1;
    while(v>1){
        u32 p=firstp.at(v/2);
        if(!p)return b*2;
        int e=1;
        do{v/=p;e++;}while(v%p==0);
        b*=e;
    }
    return b;
}
u64 all=0,pairs=0,maxgrp=0,maxd=0,groups=0;
void record(const vector<Record>&R){
    if(R.empty())return;
    all+=R.size();groups++;
    pairs+=(u64)R.size()*(R.size()+1)/2;
    maxgrp=max<u64>(maxgrp,R.size());
    if(R.size()<4){for(auto&t:stats)t.direct+=R.size()*(R.size()+1)/2;return;}
    vector<pair<Key,u32>> v;v.reserve(R.size());
    u64 mx=0,base=0;
    for(auto&x:R){
        u32 n=gcd(x.h,x.g),r=strip(x.h/n*x.g,x.q),k=countd(r);
        v.push_back({{x.g/n,x.h/n},k});
        base+=k;mx=max<u64>(mx,k);
    }
    maxd=max(maxd,mx);sort(v.begin(),v.end());
    vector<pair<int,u32>> cls;
    for(size_t i=0;i<v.size();){
        size_t j=i;u32 s=0;
        while(j<v.size()&&v[j].first==v[i].first){s+=v[j].second;j++;}
        cls.push_back({int(j-i),s});i=j;
    }
    sort(cls.rbegin(),cls.rend());
    for(int i=0;i<11;i++){
        auto& t=stats[i];u64 n=R.size(),d=base;
        for(auto [z,k]:cls){
            if(z<(4<<i))break;
            t.rays++;t.mult+=n;t.layers+=d;t.hvy+=z;
            n-=z;d-=k;
        }
        t.direct+=n*(n+1)/2;
        t.sparse=max(t.sparse,n);
    }
}
int main(int argc,char**argv){
    check(argc==2);
    rlimit lim{400ull<<20,400ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    firstp.resize(100000001);
    for(u32 i=3;i<=200000000/i;i+=2)if(!firstp[i/2])
        for(u32 j=i*i;j<=200000000;j+=i*2)if(!firstp[j/2])firstp[j/2]=uint16_t(i);
    ifstream f(argv[1],ios::binary);check(bool(f));
    Record x;vector<Record> R;
    while(f.read(reinterpret_cast<char*>(&x),sizeof(x))){
        if(!R.empty()&&x.q!=R[0].q){check(x.q>R[0].q);record(R);R.clear();}
        R.push_back(x);
    }
    check(f.eof()&&f.gcount()==0);record(R);
    cout<<"labels "<<all<<" groups "<<groups<<" max "<<maxgrp<<" triangles "<<pairs<<" max-divisors "<<maxd<<"\n";
    cout<<"cut shapes lookups divisors direct heavy max-resid\n";
    for(int i=0;i<11;i++){
        auto&t=stats[i];
        cout<<(4<<i)<<" "<<t.rays<<" "<<t.mult<<" "<<t.layers<<" "<<t.direct<<" "<<t.hvy<<" "<<t.sparse<<"\n";
    }
}
