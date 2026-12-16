// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/moment4.cpp -lgmpxx -lgmp -o .work/moment4 && timeout 600 .work/moment4 .work/rays2b.bin 400000000 2000000000 > .work/moment42b.txt
#define RAYDATA_LIBRARY
#include "raydata.cpp"
#include <gmpxx.h>
// Rounded outwards, all final fees at 2^64. Scalar weights at 2^48,
// and the radical discount at 2^50. No estimate relies on a float.
using Interval=array<u128,2>;
constexpr u64 GRID=1ull<<48;
constexpr u32 bn[6]={512,64,75,175,125,425}; // b_q kappa_q
constexpr u32 bd[6]={3,3,16,64,64,256};
u128 add128(u128 a,u128 b){check(a+b>=a);return a+b;}
u128 times128(u128 a,u128 b){check(!b||a<=~u128(0)/b);return a*b;}
u128 out(u128 a,u128 d,int t){check(d);return !a?0:t?(a-1)/d+1:a/d;}
mpz_class as_big(u128 a){return (mpz_class((unsigned long)(a>>64))<<64)+(unsigned long)a;}
u128 as_word(const mpz_class& z){
    check(z>=0&&mpz_sizeinbase(z.get_mpz_t(),2)<=128);
    mpz_class hi=z>>64;
    return (u128(hi.get_ui())<<64)+z.get_ui();
}
u64 cube_up(u64 v){
    u64 t=cbrtl(v);check(t<=1000001);
    while(t*t*t<v)++t;
    while(t&&(t-1)*(t-1)*(t-1)>=v)--t;
    return t;
}
u32 K_bound(u32 x,u32 y,u32 p){
    const u64 v=u64(x)*y;
    u64 z=min(x,y);
    z=min(z,v/p+root_ceil(p));
    if(v>=27000000){
        u128 num=(u128)41*cube_up(v)*p+80*(u128)v;
        z=min(z,u64(num/(20ull*p)));
    }
    check(z>0&&z<=min(x,y));
    return z;
}
struct Tally{
    u64 count=0,other=0,old=0,need=0,large=0,with_prev=0,prev=0,calls=0;
    u64 clip[3]{};
    Interval bills[3]{},unclipped[3]{};
};
Tally summary[6];
vector<bool> sieve_odd;
vector<u32> primes;
u32 Y,hi,pos=3;
Interval cq{GRID,GRID};
u32 rate(u32 l){return l<=31?4:5;}
void start_sieve(){
    sieve_odd.resize(hi/2+1);
    for(u32 l=3;l<=hi/l;l+=2){
        if(sieve_odd[l/2])continue;
        primes.push_back(l);
        for(u32 t=l*l;t<=hi;t+=2*l)sieve_odd[t/2]=true;
    }
}
void advance(u32 q){
    check(pos<=q&&!sieve_odd[q/2]);
    for(;pos<q;pos+=2){
        if(sieve_odd[pos/2])continue;
        const u32 s=rate(pos);
        for(int t=0;t<2;t++)cq[t]+=out(cq[t]*s,u64(s-1)*(pos-1),t);
        check(cq[0]<=cq[1]&&cq[1]<(u128(1)<<60));
    }
}
struct Factor{u32 l,e;};
struct Computation {
    u32 p,q,h,g,D,H,r,L,u,K,k;
    Interval coeff;
    Factor factors[10];
    u32 count=0;
    u64 totalweight=1,In=1,Id=1;
    u128 an=0,ad=0,sumweights=0;
    void use(u32 l,u32 e){
        check(count<10);
        factors[count++]={l,e};
        u64 s=rate(l),w=(e+1ull)*(l-1)+1;
        for(int t=0;t<2;t++)
            coeff[t]=out(times128(coeff[t],s*w),(s-1)*(l-1)+s,t);
        check(w<=~u64(0)/totalweight);
        totalweight*=w;In*=s;Id*=s-1;
    }
    void visit(u32 i,u32 d,u64 w){
        if(i<count){
            auto [l,e]=factors[i];
            for(u32 j=0;j<e;j++){visit(i+1,d,w*(l-1));d*=l;}
            visit(i+1,d,w*l);
            return;
        }
        summary[k].calls++;
        sumweights+=w;
        u32 v=gcd(u,d),x=h/gcd(h,d),y=g/gcd(g,d);
        check(gcd(x,y)==u/v&&lcm(x,y)==D/d);
        u64 a=min(u64(K)*K,u64(K)*K_bound(x,y,p));
        a=min(a,K+u64(x-1)*(y-1)-(u/v-1));
        a=min(a,p+(u64(K)*K)/(u64(d)*v));
        check(u128(v)*a<=u64(D)*u);
        an=add128(an,(u128)w*(u64(v)*a));
    }
    void init(Record R){
        p=R.p;q=R.q;h=R.h;g=R.g;
        check(p<=hi&&p>Y&&p%4==3&&!sieve_odd[p/2]);
        check(q>=3&&q%2&&h&&g&&p/2%h==0&&p/2%g==0);
        D=lcm(h,g);H=max(h,g);u=gcd(h,g);r=strip(D,q);L=D/r;k=band(q);
        check(p/2%D==0&&D%q==0);
        K=K_bound(h,g,p);
        advance(q);
        coeff=cq;
        u32 z=r;
        for(u32 l:primes){
            if(l>z/l)break;
            if(z%l)continue;
            u32 e=0;do{z/=l;e++;}while(z%l==0);
            check(l<q);use(l,e);
        }
        if(z>1){check(z<q);use(z,1);}
        Tally& t=summary[k];
        t.count++;t.other+=H<D;
        if(u64(D)*K<=u64(H)*u){an=ad=1;return;}
        t.old++;
        visit(0,1,1);
        check(sumweights==totalweight);
        ad=times128(totalweight,u64(u)*u);
        if(an>ad){
            t.need++;
            t.large+=an>4*ad;
        }else an=ad=1;
    }
    // The individual bound always retains a zero-target line.
    u128 atom(int t)const{
        const u32 U=max(K,u);
        u128 top=times128(u128(116)*bn[k]*In*U,u128(1)<<60);
        u128 den=u128(125)*bd[k]*Id*u;
        u128 x=out(top,den,t);
        x=out(times128(x,1ull<<40),u64(D)*L,t);
        return u128(t?root_ceil(x):root_floor(x))<<14;
    }
    // Quadratic core times the sharp quartic price 9/8.
    u128 mainprice(int t,u32 rank)const{
        const u64 num=u64(9)*bn[k]*rank;
        const u128 den=u128(8)*bd[k]*(q-1)*D;
        if(an==ad)return out(times128(times128(coeff[t],num),1ull<<16),den,t);
        mpz_class b=as_big(coeff[t])*num*as_big(an)*as_big(an)<<16;
        mpz_class d=as_big(den)*as_big(ad)*as_big(ad);
        if(t)b+=d-1;
        return as_word(b/d);
    }
    void bill(){
        Tally& t=summary[k];
        u32 m=p/2/D,first=(Y/2/D+1)|1u;
        u32 a=0;
        for(u32 i=first;i<m;i+=2){
            u32 v=2*D*i+1;check(v>Y&&v<p&&v%4==3);
            if(!sieve_odd[v/2])a++;
        }
        check(m%2&&first<=m&&2*a<=m-first);
        t.prev+=a;t.with_prev+=a>0;
        u32 rank[3]{m,1+m-first,1+2*a};
        Interval indiv{atom(0),atom(1)};
        check(indiv[0]<=indiv[1]);
        for(int l=0;l<3;l++){
            Interval val{};
            for(int j=0;j<2;j++){
                val[j]=mainprice(j,rank[l]);
                t.unclipped[l][j]=add128(t.unclipped[l][j],val[j]);
                t.bills[l][j]=add128(t.bills[l][j],min(val[j],indiv[j]));
            }
            check(val[0]<=val[1]);
            if(val[0]>indiv[1])t.clip[l]++;
        }
    }
};
#ifndef MOMENT4_LIBRARY
int main(int argc,char**argv){
    static_assert(sizeof(unsigned long)==8);
    if(argc!=4)throw invalid_argument("sorted_binary lo hi");
    rlimit lim{300ull<<20,300ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    Y=stoul(argv[2]);hi=stoul(argv[3]);check(4<=Y&&Y<hi&&hi<=2000000000&&Y%4==0&&hi%4==0);
    auto start=chrono::steady_clock::now();
    ifstream f(argv[1],ios::binary);check(bool(f));
    start_sieve();
    Record v{};u32 oldq=0,oldp=0;
    while(f.read((char*)&v,sizeof v)){
        if(v.p<=Y||v.p>hi)continue;
        check(v.q>oldq||(v.q==oldq&&v.p>oldp));
        oldq=v.q;oldp=v.p;
        Computation z;z.init(v);z.bill();
    }
    check(f.eof()&&!f.gcount());
    cout<<"moment4 "<<Y<<" "<<hi<<" 48 60 50 64\n";
    for(int k=0;k<6;k++){
        const Tally& t=summary[k];
        cout<<"band "<<k<<" "<<t.count<<" "<<t.other<<" "<<t.old<<" "<<t.need<<" "<<t.large
            <<" "<<t.with_prev<<" "<<t.prev<<" "<<t.calls;
        for(auto n:t.clip)cout<<" "<<n;
        for(auto a:t.bills)cout<<" "<<decimal(a[0])<<" "<<decimal(a[1]);
        for(auto a:t.unclipped)cout<<" "<<decimal(a[0])<<" "<<decimal(a[1]);
        cout<<"\n";
    }
    struct rusage s{};check(!getrusage(RUSAGE_SELF,&s));
    cerr<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" seconds "<<s.ru_maxrss<<" KiB\n";
}
#endif
