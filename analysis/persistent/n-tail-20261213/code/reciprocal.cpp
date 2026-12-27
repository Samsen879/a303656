// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/reciprocal.cpp -o .work/reciprocal && timeout 300 .work/reciprocal .work/res4.bin 16344 26682910 >.work/reciprocal.txt
#define RAYDATA_LIBRARY
#include "raydata.cpp"
void update(u128& x,u128 a){check(!__builtin_add_overflow(x,a,&x));}

struct Count{
    u128 energy=0,weight=0,eq=0,loss=0,tot=0;
    u64 mlo=~0ull,mhi=0,count=0;
    void add(u64 phi,u64 k,u64 scale){
        u64 m=scale*k/phi;
        u128 rows=u128(phi)*m*(m+1)/2;
        count++;mlo=min(mlo,m);mhi=max(mhi,m);
        update(tot,k);update(energy,(u128(k)*k<<64)/phi);
        update(eq,rows);update(weight,m*k);
        u128 t;check(!__builtin_mul_overflow(rows,110+36*m,&t));
        update(loss,t);
    }
    void print(int j,u64 s){
        cout<<j<<" "<<s<<" "<<count<<" "<<mlo<<" "<<mhi<<" "<<decimal(tot)<<" "<<decimal(energy)
            <<" "<<decimal(weight)<<" "<<decimal(eq)<<" "<<decimal(loss)<<"\n";
    }
};
constexpr u32 ns=14;
Count tab[4][ns];
u64 scale(u32 i){return 7500000000ull+500000000ull*i;}
int main(int argc,char**argv){
    check(argc==4);u32 b=stoul(argv[2]),T=stoul(argv[3]);
    vector<u32> primes;
    for(u32 l=3;l<=44722;l+=2){
        bool ok=true;
        for(u32 f:primes){if(f>l/f)break;if(l%f==0){ok=false;break;}}
        if(ok)primes.push_back(l);
    }
    ifstream file(argv[1],ios::binary);check(bool(file));
    Record z;
    while(file.read(reinterpret_cast<char*>(&z),sizeof(z))){
        auto [p,q,h,g]=z;
        u32 D=lcm(h,g),M=(p-1)/2,k=31-__builtin_clz(p);
        check(p>2000000000&&p<=4000000000u&&p%4==3&&D>300001&&M%D==0&&D%q==0);
        u32 phi=D,full=1;
        for(u32 l:primes){
            if(l>M/l)break;
            if(M%l)continue;
            if(D%l==0)phi=phi/l*(l-1);
            u32 t=1;while(M%l==0){M/=l;t*=l;}
            full=max(full,t);
        }
        if(M>1&&D%M==0)phi=phi/M*(M-1);
        full=max(full,M);
        check(phi>=10000&&phi<=D);
        u32 last=(full<=b)?(max(h,g)>T?3:2):1;
        for(u32 i=0;i<ns;i++){
            tab[0][i].add(D,k,scale(i));
            for(u32 j=1;j<=last;j++)tab[j][i].add(phi,k,scale(i));
        }
    }
    check(file.eof()&&!file.gcount());
    for(int j=0;j<=3;j++)for(u32 i=0;i<ns;i++)tab[j][i].print(j,scale(i));
}
