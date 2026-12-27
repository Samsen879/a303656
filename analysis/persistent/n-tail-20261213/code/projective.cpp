// Replay: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/projective.cpp -o .work/proj && .work/proj 10000000 20000000 > .work/proj20.txt
#define ORDERS_LIBRARY
#include "exterior.cpp"

struct Phase {
    u32 top,p,h,g,m,n,r,D,A,B;
    int head,tail;
    u64 w;
    bool operator<(const Phase& x)const {return top<x.top || (top==x.top && p<x.p);}
};
struct Amount {u128 flat=0,raw=0,pos=0,non=0;};
Amount acc[6][2][21][21];
u64 reduced[6][3],rows[6];

u32 logarithm(u32 p,u32 gen,u32 target,u32 e,u32 l){
    u32 z=power(gen,e/l,p);
    check(z>1 && power(z,l,p)==1);
    u32 u=0,residue=target;
    for(u32 d=1;d<e;d*=l){
        u32 t=power(residue,e/(l*d),p);
        u32 v=0;u64 c=1;
        while(c!=t && v<l){c=c*z%p;++v;}
        check(v<l);
        u+=v*d;
        residue=(u64)residue*power(gen,e-v*d,p)%p;
    }
    check(residue==1 && u<e && power(gen,u,p)==target);
    return u;
}
pair<u32,u32> angle(u32 p,u32 h,u32 g,u32 r,u32 D){
    u32 A=0,B=0,m=1;
    for(u32 t=r;t>1;){
        u32 ell=first(t),e=1;
        while(t%ell==0){e*=ell;t/=ell;}
        u32 x=power(9,D/e,p),y=power(25,D/e,p);
        u32 a=1,b=1;
        if(h%e==0)a=logarithm(p,x,y,e,ell);
        else {
            check(g%e==0);
            b=logarithm(p,y,x,e,ell);
        }
        u32 inv=power(m,e-e/ell-1,e);
        check((u64)m*inv%e==1);
        A+=m*((u64)(a+e-A%e)*inv%e);
        B+=m*((u64)(b+e-B%e)*inv%e);
        m*=e;
    }
    check(m==r && A<r && B<r && gcd(gcd(A,B),r)==1);
    check(power(9,(D/r)*A,p)==power(25,(D/r)*B,p));
    return {A,B};
}
u64 Nweight(u32 p,u32 h,u32 g) {
    const u64 hg=(u64)h*g, H=max(h,g);
    const u64 unit=1ull<<52;
    u64 w=ceil_div(unit,H);
    w=min(w,ceil_div(unit,p)+ceil_div((u128)unit*root_ceil(p),hg));
    if(hg>=27000000){
        u64 t=cbrt((long double)hg);
        while(t*t*t>hg)--t;
        while((t+1)*(t+1)*(t+1)<=hg)++t;
        check(300<=t && t<400000);
        w=min(w,ceil_div((u128)unit*41,20*t*t)+ceil_div((u128)unit*4,p));
    }
    u64 s=root_floor((u128)hg<<32);
    // ceil(2^48 sqrt((w/2^52)/(s/2^16)))
    u128 y=((u128)w<<60);
    return root_ceil((y-1)/s+1);
}

void collect(const Phase& x,const Phase& y,int k,int pair){
    const u32 d=gcd(x.r,y.r);
    u32 a=1;
    if(d!=1){
        u64 p=(u64)x.A*y.B,q=(u64)x.B*y.A;
        a=gcd((u32)((p>q?p-q:q-p)%d),d);
    }
    u32 u=gcd(x.m,y.m),v=gcd(x.n,y.n);
    u32 t=(u64)u/gcd(u,v)*v;
    const u64 den=(u64)x.D*y.D;
    auto [i,j]=counts(d);
    int e=x.head+y.head,f=x.tail+y.tail;
    Amount& c=acc[k][pair][e-i][f-j];
    c.flat+=ceil_div((u128)grid*d,den);
    u64 cap=ceil_div((u128)grid*a,den);
    c.raw+=cap;
    auto [ai,aj]=a==d?std::pair<int,int>(i,j):counts(a);
    auto [ti,tj]=t==d?std::pair<int,int>(i,j):counts(t);
    check(ai<=i && aj<=j && ti<=i && tj<=j);
    acc[k][pair][e-ai][f-aj].pos+=cap;
    acc[k][pair][e-ti][f-tj].non+=dyad((u64)u*v,x.w,y.w);
    if(pair)++reduced[k][a==d?0:(a==1?1:2)];
}
int main(int argc,char**argv){
    if(argc!=3 && argc!=4)throw invalid_argument("exclusive lower, inclusive upper[,dump]");
    u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    bool dump=argc==4;
    check(lo>=3 && lo<hi && hi<=400000000 && (!dump||hi<=200000));
    rlimit lim{2300ul<<20,2300ul<<20};
    check(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    auto time=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    for(u64 i=0;i<root_cache.size();i++)root_cache[i]=root_ceil((u128)i<<48);
    composite.assign(hi/2+1,false);spf.assign(hi/4+1,0);
    for(u32 i=3;i<=hi/i;i+=2) if(!composite[i/2]){
        for(u32 j=i*i;j<=hi;j+=2*i) {
            composite[j/2]=true;
            if(j<=hi/2 && !spf[j/2])spf[j/2]=i;
        }
    }
    vector<Phase> all;
    all.reserve((hi-lo)/20+1000);
    for(u32 p=7;p<=hi;p+=4)if(p>lo && !composite[p/2]){
        u32 h=order(9,p),g=order(25,p),D=(u64)h/gcd(h,g)*g;
        check(D>1 && (p-1)%(2*D)==0);
        u32 q=0;
        for(u32 t=D;t>1;t/=q) q=first(t);
        u32 m=strip(h,q),n=strip(g,q),r=strip(D,q);
        auto [A,B]=angle(p,h,g,r,D);
        auto [head,tail]=counts(r);
        auto w=Nweight(p,h,g);
        all.push_back({q,p,h,g,m,n,r,D,A,B,head,tail,w});
        if(dump)cout<<"row "<<p<<" "<<h<<" "<<g<<" "<<q<<" "<<A<<" "<<B<<" "<<w<<"\n";
    }
    sort(all.begin(),all.end());
    u64 pairs=0;
    for(size_t i=0,j;i<all.size();i=j){
        j=i+1;
        while(j<all.size() && all[j].top==all[i].top)++j;
        pairs+=(j-i)*(j-i-1)/2;
    }
    cerr<<"generated "<<all.size()<<" rows, "<<pairs<<" pairs, "<<time()<<"s"<<endl;
    cout<<"input "<<lo<<" "<<hi<<" "<<all.size()<<" "<<pairs<<" "<<grid<<"\n";
    for(size_t i=0,j;i<all.size();i=j){
        j=i+1;
        int z=band(all[i].top);
        while(j<all.size() && all[j].top==all[i].top)++j;
        rows[z]+=j-i;
        for(size_t x=i;x<j;x++){
            collect(all[x],all[x],z,0);
            for(size_t y=i;y<x;y++)collect(all[x],all[y],z,1);
        }
    }
    for(int k=0;k<6;k++){
        cout<<"bucket "<<k<<" "<<rows[k]<<" "<<reduced[k][0]<<" "<<reduced[k][1]<<" "<<reduced[k][2]<<"\n";
        for(int s=0;s<=1;s++)for(int i=0;i<=20;i++)for(int j=0;j<=20;j++){
            auto v=acc[k][s][i][j];
            if(v.flat||v.raw||v.pos||v.non){
                cout<<"cell "<<k<<" "<<s<<" "<<i<<" "<<j<<" "<<decimal(v.flat)<<" "<<decimal(v.raw)<<" "<<decimal(v.pos)<<" "<<decimal(v.non)<<"\n";
            }
        }
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"done "<<time()<<"s "<<ru.ru_maxrss<<" KiB"<<endl;
}
