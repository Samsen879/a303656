// Here: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/anchor.cpp -o .work/anchor && .work/anchor 400000000 2000000000 > .work/anchor2b.txt
#define ORDERS_LIBRARY
#include "exterior.cpp"
struct Rec {
    u32 q,n,H,x,k;
    // low 2 bits are axis, next two bytes extra inflation powers, then a half-weight bit
    bool operator<(const Rec& t)const{return q<t.q || (q==t.q&&n<t.n);}
};
constexpr u64 G=1ull<<48,A=1ull<<44;
u64 zeta(u32 q){return q<=31?4:5;}
u64 fit(u128 x){check(x<=~u64(0));return x;}
u128 times(u128 x,u128 y){check(!y||x<=(~u128(0))/y);return x*y;}
using Bracket=array<u64,2>;
u64 round_pair(u128 a,u128 b,bool hi){
    check(b);
    return fit(!a?0:hi?(a-1)/b+1:a/b);
}
void add(Bracket& a,const Bracket& b){for(int i=0;i<2;i++)a[i]=fit((u128)a[i]+b[i]);}
Bracket weight(Rec p){
    u128 n=(u128)A*A*p.k;
    u64 v=root_floor(n/p.H);
    u64 num=1,den=(p.x>>18)?2:1;
    for(u32 j=0;j<(p.x>>2)%256;j++){num*=4;den*=3;}
    for(u32 j=0;j<(p.x>>10)%256;j++){num*=5;den*=4;}
    Bracket a;
    for(int i=0;i<2;i++)a[i]=round_pair((u128)(v+(i&&(u128)v*v*p.H<n))*num,den,i);
    return a;
}
Bracket coef(Bracket a,u32 m){
    while(m>1){
        u32 l=first(m),v=1,e=0;
        do{m/=l;v*=l;e++;}while(m%l==0);
        u64 z=zeta(l);
        for(int i=0;i<2;i++)a[i]=round_pair((u128)a[i]*z*((e+1ull)*(l-1)+1),(u128)v*((z-1)*(l-1)+z),i);
    }
    return a;
}
int main(int argc,char**argv) {
    bool dual=argc==4&&string(argv[3])=="dual";
    if(argc!=3&&!dual)throw invalid_argument("lo hi [dual]");
    u32 lo=stoul(argv[1]),hi=stoul(argv[2]);
    check(lo>=3&&lo<hi&&hi<=2000000000u);
    rlimit lim{5600ull<<20,5600ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    auto st=chrono::steady_clock::now();
    auto elapsed=[&](){return chrono::duration<double>(chrono::steady_clock::now()-st).count();};
    composite.assign(hi/2+1,false);spf.assign(hi/4+1,0);
    for(u32 i=3;i<=hi/i;i+=2)if(!composite[i/2])for(u32 j=i*i;j<=hi;j+=2*i){
        composite[j/2]=true;
        if(j<=hi/2&&!spf[j/2])spf[j/2]=i;
    }
    vector<Rec> data;
    data.reserve(hi/(dual?22:28)+10000);
    u64 primes=0,second=0;
    for(u32 p=7;p<=hi;p+=4)if(p>lo&&!composite[p/2]){
        u32 h=order(9,p),g=order(25,p),H=max(h,g),D=h/gcd(h,g)*g,q=0;
        check(D>1&&(p-1)%(2*D)==0);
        for(u32 t=D;t>1;t/=q)q=first(t);
        u32 r=strip(D,q),L=D/r;
        primes++;
        auto addrow=[&](u32 n,u32 numerator,u32 den,u32 mask,bool half){
            u32 m=strip(n,q);
            check(n%q==0&&r%m==0&&numerator>0&&numerator<=den);
            auto [l,t]=counts(r);auto [l0,t0]=counts(m);
            check(mask>0&&mask<4&&l>=l0&&t>=t0&&l+t<=10);
            u32 flag=mask+(u32(l-l0)<<2)+(u32(t-t0)<<10)+(u32(half)<<18);
            data.push_back({q,n,den,flag,numerator});
        };
        if(!dual){
            u32 n=h%L==0&&(g%L!=0||h>=g)?h:g;
            check(n%L==0);
            addrow(n,n,H,(n==h)+(n==g)*2,h==g);
        }else{
            u64 k=max((u64)gcd(h,g),min((u64)min(h,g),(u64)h*g/p+root_ceil(p)));
            check(k<=min(h,g));
            if(h==g)addrow(h,k,g,3,true);
            else{
                bool half=h%q==0&&g%q==0;
                if(half)second++;
                if(h%q==0)addrow(h,k,g,1,half);
                if(g%q==0)addrow(g,k,h,2,half);
            }
        }
    }
    sort(data.begin(),data.end());
    cerr<<"sorted "<<data.size()<<" in "<<elapsed()<<endl;
    check(data.size()==primes+second);
    if(dual)cout<<"dual "<<primes<<" "<<second<<"\n";
    cout<<"input "<<lo<<" "<<hi<<" "<<data.size()<<" 44 48 54 62\n";
    u32 u=3,prev=0;
    Bracket C{G,G},tot[6]{};
    u64 n[6]{},dups[6]{},rounds[6]{},groups[6]{},maxsize[6]{},split[6]{};
    for(size_t i=0,j=0;i<data.size();i=j){
        u32 q=data[i].q,t=data[i].n,m=strip(t,q),L=t/m,k=band(q);
        if(q!=prev){rounds[k]++;prev=q;}
        for(;u<q;u+=2)if(!composite[u/2]){
            u64 z=zeta(u);
            for(int h=0;h<2;h++)C[h]+=round_pair((u128)C[h]*z,(z-1)*(u-1),h);
            check(C[0]<=C[1]&&C[1]<(1ull<<60));
        }
        auto factor=coef(C,m);
        Bracket a[2]{};
        for(;j<data.size()&&data[j].n==t;j++){
            Rec p=data[j];
            check(p.q==q);
            auto w=weight(p);
            if(p.x&1)add(a[0],w);
            if(p.x&2)add(a[1],w);
            if(p.x%4==3)split[k]++;
        }
        n[k]+=j-i;
        groups[k]++;
        if(j-i>1)dups[k]++;
        maxsize[k]=max(maxsize[k],(u64)(j-i));
        Bracket b;
        u64 z=zeta(q);
        for(int h=0;h<2;h++){
            u128 w=(u128)a[0][h]*a[0][h],v=(u128)a[1][h]*a[1][h];
            check(w<=~u128(0)-v);
            auto s=round_pair(w+v,1ull<<34,h);
            b[h]=round_pair(times((u128)s*factor[h],z*z),(u128)2*(z-1)*(q-1)*L<<40,h);
        }
        add(tot[k],b);
    }
    for(int k=0;k<6;k++)cout<<"band "<<k<<" "<<n[k]<<" "<<rounds[k]<<" "<<groups[k]<<" "<<dups[k]<<" "<<maxsize[k]<<" "<<split[k]<<" "<<tot[k][0]<<" "<<tot[k][1]<<"\n";
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"total "<<elapsed()<<" peak KiB "<<ru.ru_maxrss<<endl;
}
