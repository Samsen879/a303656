// Here: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/smooth_panel.cpp -o .work/smooth_panel && python3 -I -B -S code/smooth_panel.py run .work/smooth_panel .work/res4.bin >.work/smooth4.csv
#define RAYDATA_LIBRARY
#include "raydata.cpp"

struct Factors{
    u32 f[11]{},n=0;
    void add(u32 t){
        check(n<10&&(!n||f[n-1]<t));f[n++]=t;
    }
    Record order_row(u32 p,u32& prime,u32& full){
        u32 h=(p-1)/2,g=h,m=h,q=0;
        full=1;
        for(u32 i=0;i<n;i++){
            u32 l=f[i],v=1;
            check(m%l==0);
            while(m%l==0){m/=l;v*=l;}
            full=max(full,v);
        }
        if(m>1){add(m);full=max(full,m);}
        prime=f[n-1];
        for(u32 i=0;i<n;i++){
            u32 l=f[i];
            while(h%l==0&&power(9,h/l,p)==1)h/=l;
            while(g%l==0&&power(25,g/l,p)==1)g/=l;
            if(h%l==0||g%l==0)q=l;
        }
        check(q>=3&&power(9,h,p)==1&&power(25,g,p)==1);
        return Record{p,q,h,g};
    }
};

bool residual(Record x){
    auto [p,q,h,g]=x;
    u32 D=h/gcd(h,g)*g;
    if(p<=2000000000||D<=300001||9*u128(q)*q>=2*u128(p))return false;
    u32 m=D,k=0;
    while(m%q==0){m/=q;k++;}
    check(k&&k<=20);
    u32 L=D/m;
    u64 a=0,b=1;
    if(k==1){if(q>=21082){a=3;b=8;}}
    else{
        u32 j=31-__builtin_clz(k);
        a=q>=21082?2:1;
        b=(q>=21082?125:(q<=31?2000:1000))*(1u<<j)*j*(j+1);
    }
    for(u64 z=4,i=1;z*b<=u64(L)*a;z*=4,i++){
        u128 top=u128(4)*L*(q-1)*693*i*(u64(L)*a-z*b);
        u128 bot=u128(2)*q*1000*b;
        if(top>=bot*p)return false;
    }
    return true;
}

struct Stats{
    u64 all=0,small=0,smooth=0,large=0,short0=0,high0=0,rem=0,rs=0,hr=0;
    u128 ss=0,sr=0;
    void add(Record r,u32 prime,u32 full,u32 bound,u32 lo,u32 hi,u32 X,bool left){
        auto [p,q,h,g]=r;
        u32 H=max(h,g),D=h/gcd(h,g)*g;
        check((p-1)/2%D==0);
        all++; small+=prime<=bound;
        large+=u64(q)*q>u64(2)*X&&h%q==0&&g%q==0;
        u64 bit=31-__builtin_clz(p);
        u128 v=(u128(bit)*bit<<64)/D;
        if(full<=bound){
            smooth++;short0+=H<=lo;high0+=H>hi;
            ss+=v;
        }
        if(left){
            rem++;rs+=full<=bound;hr+=H>hi;
            sr+=v;
        }
    }
    void print(u32 d){
        cout<<d<<","<<all<<","<<small<<","<<smooth<<","<<large<<","<<short0<<","<<high0<<","<<rem<<","<<rs<<","<<hr<<","<<decimal(ss)<<","<<decimal(sr)<<"\n";
    }
};

int main(int argc,char**argv){
    check(argc==7);u32 X=stoul(argv[1]),hi=stoul(argv[2]),bound=stoul(argv[3]),lo=stoul(argv[4]),high=stoul(argv[5]);
    check(X>=1000&&X%4==0&&X<hi&&hi%4==0&&hi<=u64(2)*X&&hi<=4000000000u);
    bool write_file=string(argv[6])!="-";
    rlimit lim{950ull<<20,950ull<<20};check(setrlimit(RLIMIT_AS,&lim)==0);
    auto start=chrono::steady_clock::now();
    auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    const array<u32,8> mod={1,3,5,7,9,15,21,105};
    array<Stats,8> S;
    vector<u32> primes;
    for(u32 i=3;i<=hi/i;i+=2){
        bool ok=true;
        for(u32 t:primes){if(t>i/t)break;if(i%t==0){ok=false;break;}}
        if(ok)primes.push_back(i);
    }
    vector<Record> rows;
    if(write_file)rows.reserve(min((hi-X)/4,54000000u));
    for(u32 u=X/4;u<hi/4;){
        u32 v=min(u+(1u<<17),hi/4);
        vector<uint8_t> bad(v-u);
        vector<Factors> table(v-u);
        for(u32 l:primes){
            if(l*l>=4*v)break;
            u32 a=l%4==1?(3*l-3)/4:(l-3)/4;
            for(u32 t=u+(a+l-u%l)%l;t<v;t+=l)bad[t-u]=1;
            for(u32 t=u+((l-1)/2+l-u%l)%l;t<v;t+=l)if(!bad[t-u])table[t-u].add(l);
        }
        for(u32 t=u;t<v;t++)if(!bad[t-u]){
            u32 prime,full,p=4*t+3;
            Record r=table[t-u].order_row(p,prime,full);
            bool left=residual(r);
            for(size_t k=0;k<mod.size();k++)if((p-1)%mod[k]==0)S[k].add(r,prime,full,bound,lo,high,X,left);
            if(left&&write_file){check(rows.size()<rows.capacity());rows.push_back(r);}
        }
        u=v;
    }
    cout<<"window,"<<X<<","<<hi<<","<<bound<<","<<lo<<","<<high<<"\n";
    for(size_t k=0;k<mod.size();k++)S[k].print(mod[k]);
    if(write_file){
        sort(rows.begin(),rows.end(),[](Record a,Record b){return a.q==b.q?a.p<b.p:a.q<b.q;});
        ofstream out(argv[6],ios::binary);check(bool(out));
        out.write(reinterpret_cast<const char*>(rows.data()),rows.size()*sizeof(Record));out.close();check(bool(out));
        check(rows.size()==S[0].rem);
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"window "<<X<<" "<<hi<<" wall "<<sec()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
