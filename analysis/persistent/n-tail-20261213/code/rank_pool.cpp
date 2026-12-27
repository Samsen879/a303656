// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/rank_pool.cpp -o .work/rank_pool && timeout 1300 .work/rank_pool 400000000 400000000 20000000000 10000 0 > .work/rpool20.txt
#define MOMENT_FLOOR_LIBRARY
#include "moment_floor.cpp"
#include <tuple>
#include <map>

struct Pool: Scan{
    struct Cell{u64 n=0;u128 mass=0;};
    using Key=tuple<u32,u64,u64,int>; // top or band, local rank, win rank, ratio code
    map<Key,Cell> hist;
    bool byq;
    u64 kept=0;
    Pool(u64 a,u64 b,u64 c,u32 d,int e):Scan(a,b,c,d),byq(e){check(e==0||e==1);}
    int ratio(u128 n,u128 w){
        // 2^f*(8+j)/8 <= n/w < 2^f*(9+j)/8.
        check(n>0&&w>0);
        int f=0;
        while(n<w){n=prod128(n,2);--f;}
        while(n>=prod128(w,2)){w*=2;++f;}
        int j=int(prod128(n,8)/w)-8;
        check(0<=j&&j<8&&-120<=f&&f<=120);
        return 8*f+j;
    }
    void include(const Candidate& t,u64 p){
        u64 D=p/2,q=0;
        for(int i=0;i<t.count;++i){
            const u64 l=t.primes[i];
            while(D%l==0&&power(9,D/l,p)==1&&power(25,D/l,p)==1)D/=l;
            if(D%l==0)q=l;
        }
        check(q>=3&&q<=Q&&D>1&&p/2%D==0&&cq[q]);
        u64 r=D;
        do{r/=q;}while(r%q==0);
        const u64 L=D/r;
        u128 c=cq[q],I=1,Id=1;
        for(int i=0;i<t.count&&r>1;i++){
            const u64 l=t.primes[i];
            if(r%l)continue;
            check(l<q);
            u32 e=0;
            do{e++;r/=l;}while(r%l==0);
            const u64 s=rate(l);
            I=prod128(I,s);Id=prod128(Id,s-1);
            c=prod128(c,s*((e+1)*(l-1)+1))/((s-1)*(l-1)+s);
        }
        check(r==1);
        u64 m=p/2/D,first=(y/2/D+1)|1;
        check(m%2==1&&first<=m);
        const u64 a=q<=31?4:25,b=q<=31?3:16;
        u128 w=prod128(c,a<<10)/(u128(b)*(q-1)*D);
        u128 z=prod128(I*a,u128(1)<<76)/(b*Id);
        z=prod128(z,u128(1)<<36)/(u128(D)*L);
        u128 n=u128(isqrt128(z))<<4;
        if(!n||!w)return;
        int code=ratio(n,w);
        auto& cell=hist[Key(byq?(u32)q:idx(q),m,m-first+1,code)];
        cell.n++;cell.mass=add128(cell.mass,w);
        kept++;
    }
    void finish(u64 count,u64 n){
        cout<<"rank_pool "<<y<<" "<<lo<<" "<<hi<<" "<<Q<<" "<<byq<<" "<<count<<" "<<n<<" "<<kept<<" 50 60 76 56 8\n";
        for(auto& [k,v]:hist){
            auto [q,m,l,j]=k;
            cout<<q<<" "<<m<<" "<<l<<" "<<j<<" "<<v.n<<" "<<str128(v.mass)<<"\n";
        }
        cerr<<"rows "<<hist.size()<<endl;
    }
};
int main(int argc,char**argv){
    if(argc!=6)throw invalid_argument("Y lo hi smooth byq");
    Pool p(stoull(argv[1]),stoull(argv[2]),stoull(argv[3]),stoul(argv[4]),stoi(argv[5]));
    visit(p.lo,p.hi,p.Q,p);
}
