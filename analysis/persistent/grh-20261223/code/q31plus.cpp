// Replay: bash code/q31plus.sh build && bash code/q31plus.sh 60 63 45 46 3 31 0
#define TEST_Q31
#include "q31range.cpp"
// Carry-safe reduction when m has up to 64 bits.
struct Full: Mod {
    explicit Full(U n):Mod(n){}
    U mul(U x,U y)const{
        B t=B(x)*y;
        B z=B(U(t)*a)*m;
        B r=(t>>64)+(z>>64)+(U(t)!=0);
        return U(r>=m?r-m:r);
    }
    template<int base> U power(U d)const{
        U b=U((B(base)*one)%m),y=b;
        for(int j=62-__builtin_clzll(d);j>=0;--j){
            y=mul(y,y);
            if((d>>j)&1){
                if constexpr(base==3){
                    B z=B(y)*3;
                    if(z>=B(2)*m)z-=B(2)*m;
                    if(z>=m)z-=m;
                    y=U(z);
                }else y=mul(y,b);
            }
        }
        return y;
    }
    template<int base> bool pass(U d)const{
        U r=power<base>(d);
        return r==one||r==m-one;
    }
    template<int base> U diff(U d)const{
        U z=power<base>(d);
        return z>=one?z-one:one-z;
    }
    template<int base> U reduce(U n,int p)const{
        while(n%p==0&&diff<base>(n/p)==0)n/=p;
        return n;
    }
};
static U fee(U d,U h,U g){
    if(d<(U(1)<<60))return gamma16(d,h,g);
    U n=std::gcd(h,g),k=d/n;
    if(B(16)*k<=n||std::max(h,g)==d)return 16;
    B t=(B(41*41*41)*k+n-1)/n;
    U l=0,r=U(1)<<27;
    check(B(r)*r*r>=t);
    while(r-l>1){
        U m=(l+r)>>1;
        if(B(m)*m*m<t)l=m;else r=m;
    }
    check(r>=16);
    return std::min(r,16*(d/std::max(h,g)));
}
struct Plus {
    U R,T,X,Y;
    int dlo,dhi,ql,qh,output;
    int primes[10]{};
    std::vector<Sieve> sieve;
    std::array<std::uint8_t,32768> mark{};
    Stats rows[64][10]{};
    Plus(int lo,int hi,int i,int k,int a,int b,int show):
        dlo(i),dhi(k),ql(a),qh(b),output(show){
        check(18<=lo&&lo<hi&&hi<=63);
        check(i>=3*lo/4&&i<k&&k<=hi&&0<=show&&show<=1&&3<=a&&a<=b&&b<=31);
        R=U(1)<<lo;T=U(1)<<hi;X=U(1)<<i;Y=U(1)<<k;
        for(int p=3;p<=2039;p+=2){
            bool ok=true;
            for(int q=3;q*q<=p;q+=2)if(p%q==0)ok=false;
            if(ok)sieve.emplace_back(p);
        }
        std::cout<<"plus "<<lo<<' '<<hi<<' '<<i<<' '<<k<<' '<<a<<' '<<b<<' '<<S<<'\n';
    }
    void range(U d,int num,int which){
        U lower=0,upper=std::min(U(65536),(T-1)/d+1);
        while(upper-lower>1){
            U c=(lower+upper)>>1;
            if(c*c*c<=d)lower=c;else upper=c;
        }
        int l=(((R-1)/d)+1)/2,h=(lower+1)/2;
        if(l>=h)return;
        check(0<=l&&h<=32768);
        U den3=1;
        for(int a=0;a<num;++a)den3*=3;
        B top=(B(5)<<(S+2*num)),bot=B(d)*den3*16;
        Stats& r=rows[63-__builtin_clzll(d)][which];
        ++r.orders;r.raw+=h-l;
        std::fill(mark.begin()+l,mark.begin()+h,0);
        int bound=std::min(2039,(h-l)/3+13);
        for(const auto& col:sieve){
            int p=col.p;if(p>bound)break;
            int v=col.start[d%p];if(v<0)continue;
            if(v<l)v+=((l-v+p-1)/p)*p;
            for(;v<h;v+=p)mark[v]=1;
        }
        U count=0;
        for(int j=l;j<h;++j)if(!mark[j]){
            ++r.tested;
            U c=2*j+1,P=2*d*c+1;
            Full m(P);
            if(!m.pass<3>(d))continue;
            ++r.base3;
            if(!m.pass<5>(d))continue;
            ++r.base5;
            bool ok=true;
            for(int a=0;a<num&&ok;++a){
                U e=d/primes[a];
                ok=std::gcd(P,std::gcd(m.diff<9>(e),m.diff<25>(e)))==1;
            }
            if(!ok)continue;
            check(d>c&&c*c*c<=d&&d*c>=R&&d*c<T);
            U H=d,G=d;
            for(int a=0;a<num;++a){
                H=m.reduce<9>(H,primes[a]);
                G=m.reduce<25>(G,primes[a]);
            }
            check(std::lcm(H,G)==d);
            ++count;++r.hits;r.psum+=P;
            U w=fee(d,H,G);
            r.heavy+=w>16;
            r.cap=std::max(r.cap,c);r.top=std::max(r.top,w);
            check(w<=(U(1)<<27));
            r.cost+=(top*w+bot-1)/bot;
            r.plain+=(top*16+bot-1)/bot;
            if(output)std::cout<<"hit "<<P<<' '<<d<<' '<<c<<' '<<H<<' '<<G<<' '<<w<<'\n';
        }
        r.distinct+=count>0;
    }
    void walk(U d,int start,int s){
        for(int i=start;i<10&&ps[i]<=qh;++i){
            U t=ps[i],n=d;
            primes[s]=t;
            while(n<=(Y-1)/t){
                n*=t;
                if(n>=X&&ps[i]>=ql)range(n,s+1,i);
                if(i<9)walk(n,i+1,s+1);
            }
        }
    }
    void run(){
        walk(1,0,0);
        for(int i=dlo;i<dhi;++i)
            for(int j=0;j<10;++j)
                if(ql<=ps[j]&&ps[j]<=qh)rows[i][j].print(i,j);
        std::cerr<<"q31plus cpu "<<double(clock())/CLOCKS_PER_SEC<<'\n';
    }
};
template<int g> static void trial(const Full& m,U h){
    U a=g,s=1;
    for(U k=h;k;k>>=1){
        if(k&1)s=B(s)*a%m.m;
        a=B(a)*a%m.m;
    }
    check(m.power<g>(h)==(B(s)<<64)%m.m);
    check(m.pass<g>(h)==(s==1||s==m.m-1));
    check(std::gcd(m.diff<g>(h),m.m)==std::gcd(s>0?s-1:1,m.m));
}
static void audit(){
    U seed=7127,n=0,carries=0;
    auto next=[&](){return seed=seed*6364136223846793005ULL+1;};
    for(int j=61;j<=63;++j){
        U base=U(1)<<j;
        for(int k=0;k<65536;++k){
            U p=(base+(next()&(base-1)))|3,h=1+((next()>>1)&((base>>1)-1));
            if(k==0)p=base+(base-1),h=1;
            Full m(p);
            trial<3>(m,h);trial<5>(m,h);trial<9>(m,h);trial<25>(m,h);
            U a=next()%p,b=next()%p;
            B t=B(a)*b,z=B(U(t)*m.a)*p;
            carries+=t+z<t;
            check((B(m.mul(a,b))<<64)%p==t%p);
            ++n;
        }
    }
    check(carries>0);
    std::cout<<"pairs "<<n<<" powers "<<4*n<<" high carries "<<carries<<"\nPASS\n";
}
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="audit"){audit();return 0;}
    check(argc==8);
    Plus(std::stoi(argv[1]),std::stoi(argv[2]),std::stoi(argv[3]),std::stoi(argv[4]),
         std::stoi(argv[5]),std::stoi(argv[6]),std::stoi(argv[7])).run();
}
