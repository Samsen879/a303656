// Here: TMPDIR="$PWD/.work" g++ -std=c++17 -O3 -Wall -Wextra code/stress_sum.cpp -o .work/stress_sum && .work/stress_sum 400000000 20000000000 10000 > .work/coarse20.txt
// Rigorous lower bound for (G16), diagonal and positive off-diagonal divisor terms d<=1023.
#define STRESS_LIBRARY
#include "stress.cpp"
#include <string>
string decimal128(u128 n){
    string z;
    do {z+=char('0'+n%10);n/=10;}while(n);
    reverse(z.begin(),z.end());return z;
}
u128 times128(u128 a,u128 b){check(!b||a<=~u128(0)/b);return a*b;}
void add128(u128& a,u128 b){check(a<=~u128(0)-b);a+=b;}
u64 narrow(u128 a){check(!(a>>64));return a;}
const u64 unit=1ull<<60;
constexpr u32 cut=1023;
u32 allowance(u32 q){
    return q==3?685:q<=7?342:q<=13?158:q<=31?101:q<=97?70:q<=251?43:q<=997?27:21;
}
struct Sum {
    u128 cross=0;
    u64 total=0;
};
struct Bucket {
    u64 count=0,proper=0;
    u128 diag=0,rawdiag=0,pairs=0;
};
struct Lower {
    vector<array<Sum,1+cut/2>> rows;
    vector<Bucket> bins;
    vector<u32> divisors;
    Lower(u32 B):rows(1+B/2),bins(1+B/2){}
    void include(const Candidate& t,u64 p){
        u64 h=order(t,9,p),g=order(t,25,p),H=max(h,g);
        u64 D=lcm(h,g),r=D;
        check(D>1 && (p-1)%(2*D)==0 && D%H==0);
        u32 q=0;u64 num=1,den=1;
        divisors.clear();divisors.push_back(1);
        for(u32 k=t.count;k>0;k--){
            u32 l=t.primes[k-1];
            if(r%l)continue;
            if(!q){
                q=l;
                do{r/=l;}while(r%l==0);
            }else{
                num*=l<=31?4:2;
                den*=l<=31?3:1;
                if(l>cut)continue;
                u32 n=divisors.size();
                for(u64 a=l;a<=cut&&r%a==0;a*=l){
                    for(u32 i=0;i<n;i++){
                        u32 v=a*divisors[i];
                        if(v<=cut)divisors.push_back(v);
                    }
                }
            }
        }
        check(q&&num<=(1ull<<24)&&den<=531441&&r<=D&&D/H<=1000000);
        u64 f=q<=31?4:1,tt=q<=31?3:1;
        auto& b=bins[q/2];
        b.count++;
        if(H<D)b.proper++;
        u64 w=narrow(((u128)(1000*(D/H)-allowance(q))*num<<60)/((u128)D*1000*den));
        // First drop 28 of 120 bits, then 28 more after multiplication. Unit 2^-64.
        u128 z=(u128)w*w>>28;
        add128(b.diag,times128(z,(u128)f*den*r)/((u128)tt*num<<28));
        // Original, unrelaxed (9) diagonal, rounded up in the same units.
        u128 top=(u128)num*f<<64,bot=(u128)H*(D/r)*den*tt;
        add128(b.rawdiag,(top-1)/bot+1);
        for(u32 d:divisors){
            auto& entry=rows[q/2][d/2];
            check(entry.total<=~u64(0)-w);
            add128(entry.cross,times128((u128)2*w,entry.total));
            entry.total+=w;
        }
    }
    void finish(u64 count,u64 n){
        cout<<"input "<<count<<" "<<n<<" 60 92 64 "<<cut<<"\n";
        for(u32 i=1;i<bins.size();i++)if(bins[i].count){
            u32 q=i*2+1;
            auto& b=bins[i];
            for(u32 j=0;j<=cut/2;j++){
                auto& v=rows[i][j];
                if(!v.cross)continue;
                u64 num=q<=31?4:1,den=q<=31?3:1;
                u32 e=2*j+1;
                for(u32 l=3;l<=e;l+=2)if(e%l==0){
                    u32 a=1;
                    do{a*=l;e/=l;}while(e%l==0);
                    u32 s=l<=31?4:2,t=l<=31?3:1;
                    num*=a==l?t*l-s:t*(a-a/l);
                    den*=s;
                }
                add128(b.pairs,times128(v.cross>>28,num)/(den<<28));
            }
            cout<<"row "<<q<<" "<<b.count<<" "<<b.proper<<" "<<decimal128(b.diag)<<" "<<decimal128(b.pairs)<<" "<<decimal128(b.rawdiag)<<"\n";
        }
    }
};
int main(int argc,char**argv){
    if(argc!=4)throw invalid_argument("lo hi smooth_base");
    u64 lo=stoull(argv[1]),hi=stoull(argv[2]);u32 B=stoul(argv[3]);
    check(B>=100&&B<=10000);
    Lower acc(B);
    visit(lo,hi,B,acc);
}
