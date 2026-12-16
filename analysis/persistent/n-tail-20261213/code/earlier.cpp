// Here: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/earlier.cpp -o .work/earlier && timeout 1800 .work/earlier 400000000 2000000000 > .work/earlier2b.txt
#define ORDERS_LIBRARY
#include "exterior.cpp"
// X1: direction and price as in AXIS II. Test an earlier candidate by ONE base only.
// Use scalar masks with one exponent n, with exponent n*t/P+(t), or no test at all.
using Br=array<u64,2>;
constexpr u64 G=1ull<<48,T=1ull<<44;
u64 fit(u128 a){check(a<=~u64(0));return u64(a);}
u128 prod(u128 a,u128 b){check(!b||a<=(~u128(0))/b);return a*b;}
u64 divout(u128 a,u128 b,int h){check(b>0);return fit(!a?0:h?(a-1)/b+1:a/b);}
void add(Br& a,Br b){for(int h=0;h<2;h++)a[h]=fit((u128)a[h]+b[h]);}
u64 rate(u32 q){return q<=31?4:5;}
constexpr u32 CUTOFF=65536;
u32 idx(u32 q){return q<CUTOFF?q:CUTOFF+(q>>10);}
vector<Br> cols;
vector<u32> ps;
u32 Y;
void prepare(u32 limit){
    for(u32 i=3;i<65536;i+=2){
        bool good=true;
        for(u32 l:ps){if(l>i/l)break;if(i%l==0){good=false;break;}}
        if(good)ps.push_back(i);
    }
    cols.resize(idx(limit)+1);
    vector<bool> composite(limit/2+1);
    for(u32 l:ps){
        if(l>limit/l)break;
        for(u32 d=l*l;d<=limit;d+=2*l)composite[d/2]=true;
    }
    Br v={G,G};
    for(u32 i=3;i<=limit;i+=2)if(!composite[i/2]){
        auto& a=cols.at(idx(i));
        if(!a[0])a[0]=v[0];
        a[1]=v[1];
        u64 z=rate(i);
        for(int h=0;h<2;h++)v[h]+=divout((u128)v[h]*z,(i-1)*(z-1),h);
        check(v[0]<=v[1]&&v[1]<(1ull<<60));
    }
}
struct Stat{
    u64 count=0,axes=0,tests=0,x1=0,x2=0,extra=0,peak=0;
    u128 fees[4][2]{};
};
Stat stats[6];
struct Factors{
    u32 f[11]{},k=0; // factors of (p-1)/2
    void insert(u32 l){check(k<10&&(!k||f[k-1]<l));f[k++]=l;}
    void calc(u32 p);
    void axis(u32 p,u32 q,u32 n,u32 other,u32 r,u32 K,bool half,u32 base);
};
struct Inflation{
    u64 a=1,b=1;
    void use(u32 l){a*=rate(l);b*=rate(l)-1;}
    Br encode()const{return {divout((u128)T*a,b,0),divout((u128)T*a,b,1)};}
};
void Factors::axis(u32 p,u32 q,u32 n,u32 other,u32 r,u32 K,bool half,u32 base){
    auto& st=stats[band(q)];
    st.axes++;
    const u32 m=strip(n,q),L=n/m,j=(p-1)/(2*n);
    check(j%2&&n%q==0&&r%m==0&&K>0&&K<=other);
    st.peak=max<u64>(st.peak,j);
    Br coeff=cols.at(idx(q));
    Inflation I;
    for(u32 i=0;i<k;i++){
        u32 l=f[i];
        if(r%l==0&&m%l!=0)I.use(l);
        if(m%l)continue;
        u32 h=m,u=1,e=0;u64 z=rate(l);
        do{h/=l;u*=l;e++;}while(h%l==0);
        for(int t=0;t<2;t++)
            coeff[t]=divout((u128)coeff[t]*z*((e+1ull)*(l-1)+1),(u128)u*((z-1)*(l-1)+z),t);
    }
    if(half)I.b*=2;
    u128 z=(u128)T*T*K;
    u64 a=root_floor(z/other);
    Br w={divout((u128)a*I.a,I.b,0),divout((u128)(a+((u128)a*a*other<z))*I.a,I.b,1)};
    // fees: diagonal part, exact single-base test, largest prime test, lower diagnostic without test.
    array<u128,2> count[4]{};
    const u32 start=((Y-1)/(2*n)+1)|1u;
    for(u32 t=start;t<j;t+=2){
        u32 mod=2*n*t+1;
        check(mod>Y&&mod<p);
        st.tests++;
        count[3][0]+=T;count[3][1]+=T;
        bool exact=power(base,n,mod)==1;
        u32 top=1,s=t;
        if(!exact){
            for(u32 l:ps){
                if(l>s/l)break;
                if(s%l==0){do{s/=l;}while(s%l==0);top=l;}
            }
            if(s>1)top=s;
            check(t%top==0&&t/top<=t);
            if(top==t||power(base,n*(t/top),mod)!=1)continue;
            st.extra++;
        }
        Inflation B;
        s=t;
        for(u32 l:ps){
            if(l>s/l||l>=q)break;
            if(s%l)continue;
            do{s/=l;}while(s%l==0);
            if(n%l)B.use(l);
        }
        // Remaining s is either prime or has no prime < q.
        if(s>1&&s<q&&n%s)B.use(s);
        auto b=B.encode();
        if(exact)st.x1++;
        st.x2++;
        for(int h=0;h<2;h++){if(exact)count[1][h]+=b[h];count[2][h]+=b[h];}
    }
    const u64 v=rate(q);
    const u128 den=(u128)2*(v-1)*(q-1)*L<<22;
    for(int t=0;t<2;t++)for(int u=0;u<4;u++){
        u128 num=prod(w[t],w[t]+(u128)2*count[u][t]);
        u128 B=divout(num,1ull<<52,t);
        u64 value=divout(prod(prod(B,coeff[t]),v*v),den,t);
        st.fees[u][t]+=value;
    }
}
void Factors::calc(u32 p){
    u32 h=(p-1)/2,g=h,t=h,q=0;
    for(u32 i=0;i<k;i++){
        u32 l=f[i];
        check(t%l==0);
        do{t/=l;}while(t%l==0);
    }
    if(t>1)insert(t);
    for(u32 i=0;i<k;i++){
        u32 l=f[i];
        while(h%l==0&&power(9,h/l,p)==1)h/=l;
        while(g%l==0&&power(25,g/l,p)==1)g/=l;
        if(h%l==0||g%l==0)q=l;
    }
    check(q>=3&&power(9,h,p)==1&&power(25,g,p)==1);
    stats[band(q)].count++;
    u32 d=gcd(h,g),D=h/d*g,r=strip(D,q);
    check((p-1)%(2*D)==0);
    u32 K=max<u64>(d,min<u64>(min(h,g),(u64)h*g/p+root_ceil(p)));
    const bool half=h%q==0&&g%q==0;
    if(h%q==0)axis(p,q,h,g,r,K,half,9);
    if(g%q==0)axis(p,q,g,h,r,K,half,25);
}
int main(int argc,char**argv){
    if(argc!=3)throw invalid_argument("Y hi");
    Y=stoul(argv[1]);u32 hi=stoul(argv[2]);
    check(Y%4==0&&Y>=4&&Y<hi&&hi%4==0&&hi<=2000000000&&Y>hi/Y);
    rlimit lim{128ull<<20,128ull<<20};check(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    prepare(hi/2);
    cerr<<"Cq "<<sec()<<"\n";
    for(u32 u=Y/4;u<hi/4;){
        u32 v=min(u+(1u<<18),hi/4);
        vector<uint8_t> comp(v-u);
        vector<Factors> a(v-u);
        for(u32 l:ps){
            if(l*l>=4*v)break;
            u32 d=l%4==1?(3*l-3)/4:(l-3)/4;
            for(u32 t=u+(d+l-u%l)%l;t<v;t+=l)comp[t-u]=1;
            for(u32 t=u+((l-1)/2+l-u%l)%l;t<v;t+=l)if(!comp[t-u])a[t-u].insert(l);
        }
        for(u32 t=u;t<v;t++)if(!comp[t-u])a[t-u].calc(4*t+3);
        u=v;
        if((u-Y/4)%(1u<<25)==0)cerr<<u*4<<" "<<sec()<<"\n";
    }
    cout<<"panel "<<Y<<" "<<hi<<" 44 48 36 62\n";
    for(int a=0;a<6;a++){
        auto& s=stats[a];
        cout<<"band "<<a<<" "<<s.count<<" "<<s.axes<<" "<<s.tests<<" "<<s.x1<<" "<<s.x2<<" "<<s.extra<<" "<<s.peak;
        for(auto& ar:s.fees)for(auto t:ar)cout<<" "<<decimal(t);
        cout<<"\n";
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);cerr<<"total "<<sec()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
