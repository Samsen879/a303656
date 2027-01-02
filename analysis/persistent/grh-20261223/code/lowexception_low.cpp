// Replay here: bash code/lowexception_low.sh 41 241 40 46
// Search M=t*n with t the largest prime and n supported on primes up to 241.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint64_t;
using Wide=__uint128_t;
using Clock=chrono::steady_clock;
static void check(bool b){if(!b)throw logic_error("cross-top arithmetic");}
static bool prime_small(int x){
    if(x<2)return false;
    for(int t=2;t*t<=x;t++)if(x%t==0)return false;
    return true;
}
struct Mod{
    I n,neg,one;
    explicit Mod(I P):n(P),one((I(0)-P)%P){
        I v=1;for(int k=0;k<6;k++)v*=2-n*v;neg=0-v;
    }
    inline I mul(I a,I b)const{
        Wide w=Wide(a)*b;
        I c=(w+Wide(I(w)*neg)*n)>>64;
        return c<n?c:c-n;
    }
    inline I triple(I x)const{
        x*=3;
        if(x>=n)x-=n;
        return x>=n?x-n:x;
    }
    inline I power(I a,I j)const{
        I v=(one*a)%n,y=v;
        for(int s=62-__builtin_clzll(j);s>=0;s--){
            y=mul(y,y);if((j>>s)&1)y=mul(y,v);
        }
        return y;
    }
};
struct Search{
    int a,b,lo,hi,nw;
    I Y,X,limit;
    vector<int> small,t;
    int stack[64]{},k=0;
    static constexpr int blocks[]={15015,7429,899,1517,2021,3127,4087,5183,6557,8633};
    // Each block is a product of consecutive odd primes, through 97.
    static constexpr int nn=sizeof(blocks)/sizeof(blocks[0]);
    vector<I> sieve[nn];
    I npos=0,ncand=0,npass=0,npow=0,npr=0,ntrue=0,ntest=0;
    Search(int A,int B,int L,int H):a(A),b(B),lo(L),hi(H){
        check(a>=41&&a<=b&&b<=100000&&lo>=12&&lo<hi&&hi<=52);
        Y=I(1)<<hi;X=I(1)<<lo;
        for(int p=3;p<=241;p+=2)if(prime_small(p))small.push_back(p);
        for(int p=a;p<=b;p++)if(prime_small(p))t.push_back(p);
        check(!t.empty());nw=(int(t.size())+63)/64;
        int p=3;
        for(int i=0;i<nn;i++){
            int product=1;
            while(product<blocks[i]){
                while(!prime_small(p))p++;
                product*=p;p++;
            }
            check(product==blocks[i]);
            int r=blocks[i];
            sieve[i].assign(size_t(nw)*r,0);
            vector<unsigned char> flag(r);
            for(int j=0;j<r;j++)flag[j]=gcd(2*j+1,r)==1;
            for(int j=0;j<r;j++){
                I *row=sieve[i].data()+size_t(nw)*j;
                for(int z=0;z<int(t.size());z++)
                    row[z/64]|=I(flag[j*t[z]%r])<<(z%64);
            }
        }
        check(p==98);
    }
    // Positive gives a full-order witness. A return of -1 denotes primality by trial division.
    int lucas(const Mod& md,int top)const{
        I m=md.n-1;
        for(int w=2;w<=128;w++){
            I x=md.power(w,m/2);
            if(md.mul(x,x)!=md.one)return 0;
            if(x==md.one||md.power(w,m/top)==md.one)continue;
            bool ok=true;
            for(int i=0;i<k;i++)if(md.power(w,m/stack[i])==md.one){ok=false;break;}
            if(ok)return w;
        }
        for(I d=3;d*d<=md.n;d+=2)if(md.n%d==0)return 0;
        return -1;
    }
    I order(const Mod& md,I base,I n)const{
        for(int i=0;i<k;i++){
            I t0=stack[i];
            while(n%t0==0&&md.power(base,n/t0)==md.one)n/=t0;
        }
        return n;
    }
    void secondary(I n,int p,const Mod& md){
        if(md.power(25,n)!=md.one)return;
        npass++;
        int w=lucas(md,p);if(!w)return;
        npr++;
        I h=order(md,9,n),g=order(md,25,n);
        I D=h/gcd(h,g)*g;int q=1;
        check(n%D==0);
        for(int i=0;i<k;i++)if(D%stack[i]==0){q=stack[i];break;}
        if(q<37||q>=p)return;
        ntrue++;
        cout<<"point "<<md.n<<" "<<p<<" "<<stack[0]<<" "<<q<<" "<<h<<" "<<g<<" "<<w<<"\n";
    }
    void accept(I n,int p){
        npow++;
        Mod md(2*n*p+1);
        if(md.power(9,n)==md.one)secondary(n,p,md);
    }
    // Four moduli and the same exponent n. Test (3^n)^2 for each.
    void four(I n,const int *p){
        npow+=4;
        const Mod m[4]={Mod(2*n*p[0]+1),Mod(2*n*p[1]+1),Mod(2*n*p[2]+1),Mod(2*n*p[3]+1)};
        I w[4];
        for(int i=0;i<4;i++)w[i]=m[i].triple(m[i].one);
        for(int j=62-__builtin_clzll(n);j>=0;j--){
            for(int i=0;i<4;i++)w[i]=m[i].mul(w[i],w[i]);
            if((n>>j)&1)for(int i=0;i<4;i++)w[i]=m[i].triple(w[i]);
        }
        for(int i=0;i<4;i++)if(m[i].mul(w[i],w[i])==m[i].one)secondary(n,p[i],m[i]);
    }
    void scan(I n,int z0){
        npos++;
        int left=z0;
        if(n*t[left]<=X)
            left=int(upper_bound(t.begin()+left,t.end(),X/n)-t.begin());
        int end=int(t.size());
        if(n*t.back()>Y)
            end=int(upper_bound(t.begin(),t.end(),Y/n)-t.begin());
        if(left>=end)return;
        ncand+=end-left;ntest++;
        const I *B[nn];
        for(int i=0;i<nn;i++)B[i]=sieve[i].data()+size_t(nw)*(n%blocks[i]);
        int lastword=(end-1)/64,nb=0,group[4];
        for(int z=left/64;z<=lastword;z++){
            I m=B[0][z];
            for(int i=1;i<nn;i++)m&=B[i][z];
            if(z==left/64)m&=~I(0)<<(left%64);
            if(z==lastword)m&=~I(0)>>(63-(end-1)%64);
            while(m){
                int bit=__builtin_ctzll(m);m&=m-1;
                if(a<=241)accept(n,t[64*z+bit]);
                else {
                    group[nb++]=t[64*z+bit];
                    if(nb==4){four(n,group);nb=0;}
                }
            }
        }
        for(int j=0;j<nb;j++)accept(n,group[j]);
    }
    void descend(I n,int idx,int first){
        scan(n,first);
        for(int i=0;i<=idx;i++){
            int p=small[i];I v=n*p;if(v>limit)break;
            bool add=p!=stack[k-1];
            if(add)stack[k++]=p;
            descend(v,i,first);
            if(add)k--;
        }
    }
    void run(){
        cout<<"range "<<a<<" "<<b<<" "<<lo<<" "<<hi<<"\n";
        for(int i=0;i<int(small.size());i++){
            int s=small[i];if(s<37||s>t.back())continue;
            int first=int(lower_bound(t.begin(),t.end(),s)-t.begin());
            limit=Y/t[first];
            if(I(s)>limit)continue;
            stack[0]=s;k=1;descend(s,i,first);
        }
        cout<<"end "<<npos<<" "<<ntest<<" "<<ncand<<" "<<npow<<" "<<npass<<" "<<npr<<" "<<ntrue<<"\n";
    }
};
int main(int argc,char** argv){
    check(argc==5);auto st=Clock::now();
    Search test(stoi(argv[1]),stoi(argv[2]),stoi(argv[3]),stoi(argv[4]));test.run();
    rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<argv[1]<<" "<<argv[2]<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(Clock::now()-st).count()<<" RSS "<<r.ru_maxrss<<"\n";
}
