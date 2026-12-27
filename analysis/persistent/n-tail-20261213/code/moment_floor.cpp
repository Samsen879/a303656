// Here: TMPDIR="$PWD/.work" g++ -O3 -Wall -Wextra -std=c++17 code/moment_floor.cpp -o .work/moment_floor && timeout 1800 .work/moment_floor 400000000 2000000000 20000000000 10000 > .work/mf20.txt
#define STRESS_LIBRARY
#include "stress.cpp"
// Lower certificate for (L8). At p use only the exact joint order, A>=1, M>=u.
// Test earlier primes without requiring any order, without Miller-Rabin assertions.
struct Bnd{
    u64 count=0,ap=0,tests=0,max_index=0;
    u128 total[3]{};
};
string str128(u128 x){string s;do{s+=char('0'+x%10);x/=10;}while(x);reverse(s.begin(),s.end());return s;}
u128 prod128(u128 a,u128 b){check(!b||a<=~u128(0)/b);return a*b;}
u128 add128(u128 a,u128 b){check(a+b>=a);return a+b;}
u32 rate(u64 l){return l<=31?4:5;}
u32 idx(u64 q){return q==3?0:q<=31?1:q<=97?2:q<=997?3:q<=9973?4:5;}
constexpr u64 num[6]={512,64,75,175,125,425},den[6]={3,3,16,64,64,256};
u64 isqrt128(u128 n){
    check(n<=(u128(1)<<124));
    u64 x=sqrtl(n);
    while(u128(x)*x>n)--x;
    while(u128(x+1)*(x+1)<=n)++x;
    return x;
}
struct Scan{
    u64 y,lo,hi;
    u32 Q;
    Bnd groups[6]{};
    vector<u64> cq;
    vector<u32> ps;
    Scan(u64 a,u64 b,u64 c,u32 d):y(a),lo(b),hi(c),Q(d),cq(Q+1){
        check(1000<=y&&y<=lo&&lo<hi&&y%4==0&&lo%4==0&&hi%4==0);
        check(hi<=2000000000000ull&&Q>=100&&Q<=65000);
        u32 t=max(Q,(u32)sqrtl(hi)+2);
        check(u64(t)*t>hi);
        vector<bool> m(t+1);
        u128 z=u128(1)<<50;
        for(u32 i=3;i<=t;i+=2)if(!m[i]){
            ps.push_back(i);
            if(i<=t/i)for(u32 j=i*i;j<=t;j+=2*i)m[j]=true;
            if(i>Q)continue;
            check(z<(u128(1)<<62));
            cq[i]=u64(z);
            z+=z*rate(i)/((i-1)*(rate(i)-1));
        }
    }
    bool prime(u64 x){
        // p'>y is 3 mod 4. Fermat rejects composites only. Passing it
        // never suffices, trial division always continues to sqrt(x).
        check(x>y&&x<=hi&&x%4==3);
        for(u32 l:ps){
            if(u64(l)*l>x)return true;
            if(x%l==0)return false;
            if(l==101&&power(2,x-1,x)!=1)return false;
        }
        return true;
    }
    void include(const Candidate& t,u64 p){
        u64 D=p/2,q=0;
        for(int i=0;i<t.count;++i){
            const u64 l=t.primes[i];check(l<=Q&&cq[l]);
            while(D%l==0&&power(9,D/l,p)==1&&power(25,D/l,p)==1)D/=l;
            if(D%l==0)q=l;
        }
        check(q>=3&&D>1&&p/2%D==0);
        u64 L=D,w=D;
        do{w/=q;}while(w%q==0);
        L/=w;
        int k=idx(q);Bnd& b=groups[k];b.count++;
        u128 c=cq[q],I=1,Id=1;
        for(int i=0;i<t.count&&w>1;i++){
            const u64 l=t.primes[i];
            if(w%l)continue;
            check(l<q);
            u32 e=0;
            do{e++;w/=l;}while(w%l==0);
            const u64 s=rate(l);
            I*=s;Id*=s-1;
            c=prod128(c,s*((e+1)*(l-1)+1))/((s-1)*(l-1)+s);
        }
        check(w==1);
        u64 m=p/2/D,first=(y/2/D+1)|1;
        check(m%2==1&&first<=m);
        u64 rank=1;
        for(u64 i=first;i<m;i+=2){
            u64 v=2*D*i+1;
            check(v<p);
            b.tests++;
            if(prime(v)){rank+=2;b.ap++;}
        }
        check(rank<=m-first+1);
        b.max_index=max(b.max_index,m);
        // 2^68 then 2^104 under the radical, reduced to 2^52 by sqrt.
        u128 r2=prod128(116*num[k]*I,u128(1)<<68)/(125*den[k]*Id);
        r2=prod128(r2,u128(1)<<36)/(u128(D)*L);
        const u128 atom=u128(isqrt128(r2))<<10;
        const u64 ranks[]={m,m-first+1,rank};
        u128 z=prod128(c,(9*num[k])<<12),f=u128(8*den[k])*(q-1)*D;
        for(u32 i=0;i<3;i++){
            auto main=prod128(z,ranks[i])/f;
            b.total[i]=add128(b.total[i],min(atom,main));
        }
    }
    void finish(u64 count,u64 n){
        cout<<"moment_floor "<<y<<" "<<lo<<" "<<hi<<" "<<Q<<" "<<count<<" "<<n<<" 50 68 52 62\n";
        u64 all=0;
        for(u32 k=0;k<6;k++){
            const auto& b=groups[k];
            all+=b.count;
            cout<<"band "<<k<<" "<<b.count<<" "<<b.tests<<" "<<b.ap<<" "<<b.max_index;
            for(auto z:b.total)cout<<" "<<str128(z);
            cout<<"\n";
        }
        check(n==all);
    }
};
#ifndef MOMENT_FLOOR_LIBRARY
int main(int argc,char**argv){
    if(argc!=5)throw invalid_argument("Y lo hi smooth");
    Scan s(stoull(argv[1]),stoull(argv[2]),stoull(argv[3]),stoul(argv[4]));
    visit(s.lo,s.hi,s.Q,s);
}
#endif
