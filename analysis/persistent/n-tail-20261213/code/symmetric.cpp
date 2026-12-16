// Here: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/symmetric.cpp -lgmpxx -lgmp -o .work/symmetric && timeout 600 .work/symmetric .work/rays2b.bin 400000000 2000000000 > .work/symmetric.txt
#define MOMENT4_LIBRARY
#include "moment4.cpp"

struct Bin{
    u64 counts=0,groups=0,repeated=0,largest=0,unit=0,dense=0,high=0,bump=0,rawbump=0;
    Interval costs[3]{};
} symbins[6];
constexpr u64 one=1ull<<40;
Interval radical(u128 n,u128 d){
    if(n<=d)return {one,one};
    mpz_class a=as_big(n)<<80,b=as_big(d),x=a/b,t=sqrt(x);
    auto z=as_word(t);
    return {z,z+(t*t*b<a)};
}
struct Input{u32 D,u;};
struct Sym:Computation{
    u32 P=0;
    u32 split(u32 a){
        u32 g[11]{},m=0;
        for(u32 i=0;i<=count&&a>1;i++){
            u32 l=i<count?factors[i].l:q;
            if(a%l==0){
                u32 v=1;do{a/=l;v*=l;}while(a%l==0);
                g[m++]=v;
            }
        }
        check(a==1);
        if(m<=1)return 1;
        u32 best=1;
        for(u32 k=0;k<(1u<<(m-1));k++){
            u32 x=1,y=1;
            for(u32 j=0;j<m;j++)if(k>>j&1)x*=g[j];else y*=g[j];
            best=max(best,min(x,y));
        }
        return best;
    }
    u32 cap(u64 n){
        u64 c=cube_up(n);
        u64 z=n<27000000?3*c:41*c/20;
        if(10ull*P<=21*c*c)z=max(z,n/P+root_ceil(P));
        check(z&&z<=2000000000);
        return z;
    }
    void start(u32 top,u32 modulus){
        q=top;D=modulus;
        r=strip(D,q);k=band(q);P=max(Y,2*D+1);coeff=cq;
        u32 a=r;
        for(u32 l:primes){
            if(l>a/l)break;
            if(a%l)continue;
            u32 i=0;do{i++;a/=l;}while(a%l==0);
            check(l<q);use(l,i);
        }
        if(a>1){check(a<q);use(a,1);}
    }
    void walk(u32 i,u32 d,u64 w){
        if(i<count){
            auto [l,e]=factors[i];
            for(u32 j=0;j<e;j++){walk(i+1,d,w*(l-1));d*=l;}
            walk(i+1,d,w*l);
            return;
        }
        sumweights+=w;
        u32 v=gcd(u,d),b=u/v,a=D/d,t=split(a/b);
        u32 x=b*t,y=a/t;
        check(x<=y&&gcd(x,y)==b&&lcm(x,y)==a);
        u32 kd=min(x,cap(u64(a)*b));
        u64 z=min(u64(K)*K,u64(K)*kd);
        z=min(z,K+u64(x-1)*(y-1)-(b-1));
        check(u128(z)*v<=u64(D)*u);
        an=add128(an,times128(u128(w)*v,z));
    }
    void member(u32 div,Interval& main,Interval& raw){
        u=div;u32 s=D/u,B=split(s);
        Bin& out=symbins[k];out.counts++;
        bool dense=Y>=400000000&&D>300001&&u>=u64(s)*s;
        out.unit+=B==1;out.dense+=dense;out.high+=dense&&B!=1;
        Interval mr{one,one},ar=mr;
        if(B>1){
            K=min(u*B,cap(u64(D)*u));
            if(u64(K)*B>u){
                out.rawbump++;
                ar=radical(u64(K)*B,u);
                if(!dense){
                    an=0;sumweights=0;walk(0,1,1);
                    ad=times128(totalweight,u64(u)*u);
                    check(sumweights==totalweight);
                    check(as_big(an)*u<=as_big(ad)*K*B);
                    if(an>ad){
                        out.bump++;
                        mr=radical(an,ad);
                    }
                }
            }
        }
        for(int t=0;t<2;t++){
            main[t]=add128(main[t],mr[t]);raw[t]=add128(raw[t],ar[t]);
        }
    }
    void bill(u64 num,Interval main,Interval raw){
        Bin& b=symbins[k];
        b.groups++;b.repeated+=num>1;b.largest=max(b.largest,num);
        u128 denom=u128(bd[k])*(q-1)*D;
        for(int t=0;t<2;t++){
            u128 base=times128(coeff[t],bn[k]);
            u128 flat=out(times128(times128(base,num*num),1ull<<16),denom,t);
            b.costs[0][t]=add128(b.costs[0][t],flat);
            auto price=[&](u128 x){
                if(x==one*num)return flat;
                mpz_class m=as_big(x),a=as_big(base)*m*m,d=as_big(denom)<<64;
                if(t)a+=d-1;
                return as_word(a/d);
            };
            u128 ch=price(main[t]),z=price(raw[t]);
            check(flat<=ch&&ch<=z);
            b.costs[1][t]=add128(b.costs[1][t],ch);
            b.costs[2][t]=add128(b.costs[2][t],z);
        }
    }
};
int main(int argc,char**argv){
    static_assert(sizeof(unsigned long)==8);check(argc==4);
    Y=stoul(argv[2]);hi=stoul(argv[3]);
    check(4<=Y&&Y<hi&&hi<=2000000000&&Y%4==0&&hi%4==0);
    rlimit lim{400ull<<20,400ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    auto t0=chrono::steady_clock::now();
    ifstream f(argv[1],ios::binary);check(bool(f));
    start_sieve();
    Record v{};u32 oldq=0,oldp=0;
    vector<Input> panel;
    auto done=[&](){
        if(panel.empty())return;
        advance(oldq);
        sort(panel.begin(),panel.end(),[](Input a,Input b){return a.D<b.D;});
        for(size_t i=0;i<panel.size();){
            size_t j=i;
            Sym a{};a.start(oldq,panel[i].D);
            Interval main{},raw{};
            do{a.member(panel[i].u,main,raw);i++;}while(i<panel.size()&&panel[i].D==a.D);
            a.bill(i-j,main,raw);
        }
        panel.clear();
    };
    while(f.read((char*)&v,sizeof v)){
        if(v.p<=Y||v.p>hi)continue;
        check(v.q>oldq||(v.q==oldq&&v.p>oldp));
        if(v.q!=oldq)done();
        oldq=v.q;oldp=v.p;
        check(v.p%4==3&&!sieve_odd[v.p/2]&&v.q>=3&&v.q%2);
        check(v.h&&v.g&&v.p/2%v.h==0&&v.p/2%v.g==0);
        u32 D=lcm(v.h,v.g);
        check(v.p/2%D==0&&D%v.q==0);
        panel.push_back({D,gcd(v.h,v.g)});
    }
    check(f.eof()&&!f.gcount());done();
    cout<<"symmetric "<<Y<<" "<<hi<<" 48 40 64\n";
    for(int k=0;k<6;k++){
        Bin& b=symbins[k];
        cout<<"band "<<k<<" "<<b.counts<<" "<<b.groups<<" "<<b.repeated<<" "<<b.largest<<" "
            <<b.unit<<" "<<b.dense<<" "<<b.high<<" "<<b.bump<<" "<<b.rawbump;
        for(auto c:b.costs)cout<<" "<<decimal(c[0])<<" "<<decimal(c[1]);
        cout<<"\n";
    }
    struct rusage s{};check(!getrusage(RUSAGE_SELF,&s));
    cerr<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<" seconds "<<s.ru_maxrss<<" KiB\n";
}
