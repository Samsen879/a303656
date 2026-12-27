// Here after raydata.cpp: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/rays.cpp -o .work/rays && timeout 3600 .work/rays .work/rays2b.bin 2000000000 16 > .work/rays2b.csv
// Residual run: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra -DRESIDUAL4 code/rays.cpp -o .work/rays4 && timeout 3500 .work/rays4 .work/res4.bin 4000000000 16 > .work/rays4.csv
#define RAYDATA_LIBRARY
#include "raydata.cpp"
// (Y5) and (K2). All intervals use integer endpoints.
constexpr int W=60,F=32,G=84;
constexpr u64 S=1ull<<W,B=1ull<<F;
#ifdef RESIDUAL4
constexpr u32 ND=1024,LIMIT=4000000000u,LOG=21;
constexpr u64 BUDGET=920;
#else
constexpr u32 ND=512,LIMIT=2000000000u,LOG=19;
constexpr u64 BUDGET=344;
#endif
const u64 NMAX=~u64(0);
u64 ray_root(u128 v){
    if(v<=(u128(1)<<120))return root_floor(v);
    check(LIMIT==4000000000u&&v<(u128(1)<<122));
    u64 r=root_floor(v>>2)*2;
    if(u128(r+1)*(r+1)<=v)++r;
    check(u128(r)*r<=v&&u128(r+1)*(r+1)>v);
    return r;
}
struct Br{u64 lo,hi;};
u64 small(u128 n){check(n<=NMAX);return u64(n);}
u128 mul(u128 x,u128 y){u128 r;check(!__builtin_mul_overflow(x,y,&r));return r;}
void inc(u128& a,u128 b){check(!__builtin_add_overflow(a,b,&a));}
void inc(u64& a,u64 b){check(!__builtin_add_overflow(a,b,&a));}
struct Weights{
    Br lin,quad;
    u64 num;
    void add(const Weights&t){
        inc(lin.lo,t.lin.lo);inc(lin.hi,t.lin.hi);inc(quad.lo,t.quad.lo);inc(quad.hi,t.quad.hi);inc(num,t.num);
    }
    void sub(const Weights&t){
        check(lin.lo>=t.lin.lo&&lin.hi>=t.lin.hi&&quad.lo>=t.quad.lo&&quad.hi>=t.quad.hi&&num>=t.num);
        lin.lo-=t.lin.lo;lin.hi-=t.lin.hi;quad.lo-=t.quad.lo;quad.hi-=t.quad.hi;num-=t.num;
    }
};
vector<uint16_t> firstp;
u32 pf(u32 d){
    check(d>1&&d/2<firstp.size());
    u32 p=firstp[d/2];return p?p:d;
}
struct Inflate{
    u32 z=0,v=1;
    void use(u32 p){if(p<=31){z+=2;v*=3;}else z++;}
    Br operator()(u64 x)const{
        return {small((u128(x)<<z)/v),small(((u128(x+1)<<z)+v-1)/v)};
    }
};
Inflate inflation(u32 r){
    Inflate t;
    while(r>1){
        u32 p=pf(r);t.use(p);
        do{r/=p;}while(r%p==0);
    }
    check(t.z<=16);
    return t;
}
struct Divs{
    u32 d[ND],beg[11],end[11],k,n;
    void fill(u32 x){
        d[0]=1;k=0;n=1;
        while(x>1){
            u32 p=pf(x),a=n,b=1;
            beg[k]=a;
            do{
                x/=p;b*=p;check(n+a<=ND);
                for(u32 i=0;i<a;i++)d[n++]=d[i]*b;
            }while(x%p==0);
            end[k++]=n;
        }
    }
};
struct Key{
    u32 a,b;
    u64 P,Q; // M^2
    bool operator<(const Key& y) const{
        if(a!=y.a)return a<y.a;
        if(b!=y.b)return b<y.b;
        if(P!=y.P)return P<y.P;
        return Q<y.Q;
    }
};
struct RowData{
    Key key;
    u32 H,m,n,r,x,A,T;
    u64 lin,quad;
    Inflate ir;
    Weights w;
    explicit RowData(Record z){
        auto [p,q,h,g]=z;
        check(q>1&&h&&g&&h<=LIMIT/2&&g<=LIMIT/2&&p%4==3&&(p-1)%(2*h)==0&&(p-1)%(2*g)==0);
        H=max(h,g);m=strip(h,q);n=strip(g,q);
        u32 base=gcd(h,g);
        x=strip(base,q);
        r=m/gcd(m,n)*n;
        ir=inflation(r);
        u64 J=u64(h)*g;
        if(h/m!=g/n){
            Divs dx,dy;dx.fill(m);dy.fill(n);
            J=u64(H)*H;
            for(u32 i=0;i<dx.n;i++)for(u32 j=0;j<dy.n;j++){
                u32 a=dx.d[i],b=dy.d[j],v=max(h/a,g/b);
                u128 t=u128(v)*v*a*b;
                if(t<J)J=u64(t);
            }
            check(J>u64(h)*g);
        }
        u64 z0=gcd(u64(H)*H,J);
        key={g/base,h/base,u64(H)*H/z0,J/z0};
        A=n/x;T=m/x;
        check(u64(A)*T*x==r);
        lin=S/H;quad=ray_root(u128(S)*S/J);
        check(quad>=lin&&lin>0);
        w={ir(lin),ir(quad),1};
    }
};
struct Sum{
    u64 pairs=0;
    u128 a=0,b=0,c=0,d=0;
    void charge(u128 L,u128 U,Br y,bool linear,int rep){
        check(L<=U&&y.lo<=y.hi);
        u128 lo=mul(L,y.lo)>>(2*W-G);
        u128 hi=((mul(U,y.hi)-1)>>(2*W-G))+1;
        check(lo<=hi&&hi<(u128(1)<<116));
        inc(linear?a:c,lo*rep);inc(linear?b:d,hi*rep);
    }
};
struct Tot{
    u64 groups=0,labels=0,peak=0,rays=0,checks=0,direct=0,layers=0;
    Sum part[4][2];
};
Tot res[6];
u64 roots[65536];
struct Rate{
    u32 a,b;
    int cat;
    bool first,second;
    Rate(Key i,Key j){
        u32 s=max(i.a,i.b),t=max(j.a,j.b),h=min(i.a,i.b),g=min(j.a,j.b);
        int left=(i.a<i.b)-(i.a>i.b),right=(j.a<j.b)-(j.a>j.b);
        bool same=left==right;
        first=same&&u128(i.P)*j.Q<=u128(j.P)*i.Q;
        second=same&&!first;
        cat=(!left&&!right)?0:(!left||!right)?1:(i.a==j.a&&i.b==j.b)?2:3;
        if(!same||!left){a=b=1;}
        else{
            if(u64(s)*g>u64(t)*h){s=t;h=g;}
            a=left>0?h:s;
            b=left>0?s:h;
        }
    }
};
void price(const RowData& x,const Rate& R,u32 u,u32 v,u32 d,const Weights& y,Tot& z,int rep){
    if(!y.num)return;
    const bool cross=d%3==0&&u%3&&v%3;
    auto& s=z.part[R.cat][cross];s.pairs+=y.num*rep;
    Inflate id=inflation(d);
    check(x.ir.z>=id.z&&x.ir.v%id.v==0);
    u32 k=x.ir.z-id.z,D=x.ir.v/id.v;
    // numerator = min(a u, b v) / min(a,b)
    u64 num=min(u64(u)*R.a,u64(v)*R.b),den=u64(min(R.a,R.b))*x.H;
    check(num&&num<=den);
    u64 lin=u64((u128(num)<<W)/den);
    s.charge((u128(lin)<<k)/D,((u128(lin+1)<<k)+D-1)/D,y.lin,true,rep);
    u64 uv=u64(u)*v;
    u64 f=uv<65536?roots[uv]:ray_root(u128(uv)<<(2*F));
    u64 x0=R.first?x.quad:x.lin;
    u128 denom=u64(D)<<F;
    u128 lo=(u128(f)*x0<<k)/denom;
    u128 hi=((u128(f+1)*(x0+1)<<k)+denom-1)/denom;
    s.charge(lo,hi,R.second?y.quad:y.lin,false,rep);
}
constexpr u32 SMALL=1<<16;
struct Slot{u32 d,tag;Weights w;};
Slot big[1<<LOG],tiny[SMALL];
u32 stamp=0,large=0;
Weights& slot(u32 d){
    Slot *s;
    if(d<SMALL)s=tiny+d;
    else{
        u32 i=(d*0x9e3779b9u)>>(32-LOG);
        while(big[i].tag==stamp&&big[i].d!=d)i=(i+1)&((1<<LOG)-1);
        s=big+i;
    }
    if(s->tag!=stamp){
        if(d>=SMALL)check(++large<(1<<LOG)*3/4);
        *s={d,stamp,{}};
    }
    return s->w;
}
void heavy(vector<RowData>&rows,size_t base,size_t stop,Tot& z){
    check(++stamp);large=0;z.rays++;
    auto &y=rows[base];
    Divs D;
    for(size_t i=base;i<stop;i++){
        D.fill(rows[i].x);
        for(u32 j=0;j<D.n;j++)slot(D.d[j]).add(rows[i].w);
    }
    // The hash table is used only on rows belonging to the second ray and its divisors.
    Weights arr[ND];
    for(size_t i=base;i<rows.size();i++){
        auto&x=rows[i];D.fill(x.r);
        int rep=i<stop?1:2;
        for(u32 j=0;j<D.n;j++){
            u32 d=D.d[j];
            if(d<SMALL)arr[j]=tiny[d].tag==stamp?tiny[d].w:Weights{};
            else{
                u32 k=(d*0x9e3779b9u)>>(32-LOG);
                while(big[k].tag==stamp&&big[k].d!=d)k=(k+1)&((1<<LOG)-1);
                arr[j]=big[k].tag==stamp?big[k].w:Weights{};
            }
        }
        for(u32 j=0;j<D.k;j++){
            u32 step=D.beg[j],span=D.end[j];
            for(u32 a=0;a<D.n;a+=span)
                for(u32 b=a;b<a+span-step;b++)arr[b].sub(arr[b+step]);
        }
        u64 total=0;z.layers+=D.n;
        Rate R(x.key,y.key);
        for(u32 j=0;j<D.n;j++)if(arr[j].num){
            u32 l=D.d[j];
            auto gd=[&](u32 m,u32 B0){u32 s=gcd(m,B0);return s*gcd(m/s,l);};
            u32 u=gd(x.m,y.T),v=gd(x.n,y.A),d=gd(x.r,y.T*y.A);
            total+=arr[j].num;
            price(x,R,u,v,d,arr[j],z,rep);
        }
        check(total==stop-base);
    }
}
struct Group{size_t len,pos;};
void process(vector<RowData>& v,u32 q,u32 cut){
    if(v.empty())return;
    auto&z=res[band(q)];
    z.groups++;z.labels+=v.size();z.peak=max<u64>(z.peak,v.size());
    z.checks+=v.size()*v.size();
    size_t k=0;
    if(v.size()>=cut){
        sort(v.begin(),v.end(),[](const RowData&x,const RowData&y){return x.key<y.key;});
        vector<Group> a;
        for(size_t i=0,j;i<v.size();i=j){
            for(j=i+1;j<v.size()&&!(v[i].key<v[j].key);j++){}
            a.push_back({j-i,i});
        }
        sort(a.begin(),a.end(),[](Group x,Group y){return x.len!=y.len?x.len>y.len:x.pos<y.pos;});
        vector<RowData> temp;temp.reserve(v.size());
        for(auto [n,i]:a)temp.insert(temp.end(),v.begin()+i,v.begin()+i+n);
        v.swap(temp);
        for(auto [n,i]:a){
            if(n<cut)break;
            heavy(v,k,k+n,z);k+=n;
        }
    }
    for(size_t i=k;i<v.size();i++){
        auto&x=v[i];z.direct+=i-k+1;
        for(size_t j=k;j<=i;j++){
            auto&y=v[j];
            price(x,Rate(x.key,y.key),gcd(x.m,y.m),gcd(x.n,y.n),gcd(x.r,y.r),y.w,z,i==j?1:2);
        }
    }
    v.clear();
}
int main(int argc,char**argv){
    check(argc==4);u32 hi=stoul(argv[2]),cut=stoul(argv[3]);check(hi<=LIMIT&&cut>0);
    rlimit lim{BUDGET<<20,BUDGET<<20};check(!setrlimit(RLIMIT_AS,&lim));
    auto start=chrono::steady_clock::now();
    auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    for(u64 n=0;n<65536;n++)roots[n]=ray_root(u128(n)<<(2*F));
    u32 cap=hi/10;
    firstp.resize(cap/2+1);
    for(u32 i=3;i<=cap/i;i+=2)if(!firstp[i/2])
        for(u32 j=i*i;j<=cap;j+=i*2)if(!firstp[j/2])firstp[j/2]=uint16_t(i);
    ifstream f(argv[1],ios::binary);check(bool(f));
    Record x;vector<RowData> v;
    u32 prev=0,q=0;int last=-1;
    while(f.read(reinterpret_cast<char*>(&x),sizeof(x))){
        check(x.q>q||(x.q==q&&x.p>prev));prev=x.p;
        if(x.q!=q){
            process(v,q,cut);q=x.q;
            if(band(q)!=last){last=band(q);cerr<<"begin "<<last<<" "<<sec()<<"\n";}
        }
        if(x.p<=hi)v.emplace_back(x);
    }
    check(f.eof()&&f.gcount()==0);process(v,q,cut);
    cout<<"grid,"<<W<<","<<F<<","<<G<<","<<hi<<","<<cut<<"\n";
    for(int i=0;i<6;i++){
        auto &z=res[i];
        cout<<"band,"<<i<<","<<z.labels<<","<<z.groups<<","<<z.peak<<","<<z.checks<<","<<z.rays<<","<<z.layers<<","<<z.direct<<"\n";
        u64 chk=0;
        for(int j=0;j<4;j++)for(int k=0;k<2;k++){
            Sum &t=z.part[j][k];chk+=t.pairs;
            cout<<"part,"<<i<<","<<j<<","<<k<<","<<t.pairs<<","<<decimal(t.a)<<","<<decimal(t.b)<<","<<decimal(t.c)<<","<<decimal(t.d)<<"\n";
        }
        check(chk==z.checks);
    }
    rusage ru{};getrusage(RUSAGE_SELF,&ru);
    cerr<<"wall "<<sec()<<" peak KiB "<<ru.ru_maxrss<<"\n";
}
