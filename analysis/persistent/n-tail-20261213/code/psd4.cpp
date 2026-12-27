// Here after SMOOTH 5.4: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 -Wall -Wextra code/psd4.cpp -o .work/psd4 && timeout 2100 .work/psd4 .work/full4.bin >.work/psd4.csv
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <sys/resource.h>
#include <vector>
using namespace std;
using I=uint32_t;using U=uint64_t;using T=__uint128_t;
void test(bool v){if(!v)throw logic_error("failed check");}
constexpr I W=56;
constexpr U unit=U(1)<<W;
struct Point{I p,q,h,g;};
struct Value{U x=0,y=0,n=0;};
void add(U&n,U a){test(!__builtin_add_overflow(n,a,&n));}
void put(T&n,T a){test(!__builtin_add_overflow(n,a,&n));}
string decimal(T n){
    string s;
    do{s.push_back('0'+n%10);n/=10;}while(n);
    reverse(s.begin(),s.end());return s;
}
bool comp(I a,I k,I X){
    U t=1;
    while(k--){t*=a;if(t>X)return false;}
    return true;
}
struct Item{I d,z;U num;};
struct Entry{I d,z;U num;I c;U lo,hi;};
struct Pair{T lo=0,hi=0;};
struct Band{
    Pair block[3][3];
    U count[3]{},n=0,ng=0,terms=0,layers=0;
};
Band gross[2];
vector<Entry> data4;
vector<I> primes;
void emit(Point p,Band&tab){
    I D=lcm(p.h,p.g),r=D;
    test(p.p>3&&p.p%4==3&&p.q>=3&&D%p.q==0);
    do{r/=p.q;}while(r%p.q==0);
    I X=1u<<(31-__builtin_clz(p.p));
    I H=max(p.h,p.g),J=(p.p-1)/2/H;
    I c=comp(J,8,X)?0:comp(J,5,X)?1:2;
    tab.count[c]++;tab.n++;
    test(r<=400000000);
    Item a[1024]={{1,0,1}};
    I n=1,v=1,z=0;
    auto factor=[&](I l){
        I d=l<=31?4:2,shift=l<=31?2:1;
        v*=d-1;z+=shift;
        I step=n,u=1;
        do{
            r/=l;
            U h=(u==1)?U(l)*(d-1)-d:U(u)*(l-1)*(d-1);
            u*=l;test(n+step<=1024);
            for(I j=0;j<step;j++)a[n++]={a[j].d*u,a[j].z+shift,a[j].num*h};
        }while(r%l==0);
    };
    for(I t:primes){
        if(t*t>r)break;
        if(r%t==0)factor(t);
    }
    if(r>1)factor(r);
    test(r==1&&z<=16);
    T denom=U(H)*v,nu=T(unit)<<z;
    test(nu/denom<U(-1));
    U lo=nu/denom,hi=(nu+denom-1)/denom;
    tab.layers+=n;
    for(I j=0;j<n;j++){
        test(a[j].z<=16&&a[j].num<(U(1)<<45));
        data4.push_back({a[j].d,a[j].z,a[j].num,c,lo,hi});
    }
}
void closegroup(I q,U ct){
    if(!ct)return;
    auto&t=gross[q>31];
    t.ng++;t.terms+=ct*ct;
    sort(data4.begin(),data4.end(),[](const Entry&x,const Entry&y){return x.d<y.d;});
    for(size_t i=0,j;i<data4.size();i=j){
        auto h=data4[i];Value w[3]{};
        for(j=i;j<data4.size()&&data4[j].d==h.d;j++){
            auto k=data4[j];test(k.num==h.num&&k.z==h.z);
            auto& a=w[k.c];add(a.x,k.lo);add(a.y,k.hi);a.n++;
        }
        for(int c=0;c<3;c++)for(int e=c;e<3;e++){
            if(!w[c].n||!w[e].n)continue;
            T x,y;
            test(!__builtin_mul_overflow(T(w[c].x)*w[e].x,h.num,&x));
            test(!__builtin_mul_overflow(T(w[c].y)*w[e].y,h.num,&y));
            auto& b=t.block[c][e];
            put(b.lo,x>>h.z);put(b.hi,((y-1)>>h.z)+1);
        }
    }
    data4.clear();
}
int main(int argc,char**argv){
    test(argc==2);
    rlimit lim{700ull<<20,700ull<<20};test(setrlimit(RLIMIT_AS,&lim)==0);
    for(I i=3;i<=20000;i+=2){
        bool ok=true;
        for(I p:primes){if(p*p>i)break;if(i%p==0){ok=false;break;}}
        if(ok)primes.push_back(i);
    }
    auto start=chrono::steady_clock::now();
    auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-start).count();};
    ifstream f(argv[1],ios::binary);test(bool(f));
    Point p;I q=0,prev=0;U ct=0,tot=0;
    while(f.read(reinterpret_cast<char*>(&p),16)){
        test(p.q>q||(p.q==q&&p.p>prev));
        if(p.q!=q){closegroup(q,ct);ct=0;q=p.q;}
        prev=p.p;ct++;tot++;
        emit(p,gross[q>31]);
        if(tot%10000000==0)cerr<<tot<<" "<<sec()<<"\n";
    }
    test(f.eof()&&!f.gcount());closegroup(q,ct);
    cout<<"grid,"<<W<<"\n";
    for(int s=0;s<2;s++){
        Band &b=gross[s];
        test(b.n==b.count[0]+b.count[1]+b.count[2]);
        cout<<"labels,"<<s<<","<<b.n<<","<<b.ng<<","<<b.terms<<","<<b.layers;
        for(U n:b.count)cout<<","<<n;
        cout<<"\n";
        for(int c=0;c<3;c++)for(int e=c;e<3;e++){
            auto& z=b.block[c][e];
            cout<<"cost,"<<s<<","<<c<<","<<e<<","<<decimal(z.lo)<<","<<decimal(z.hi)<<"\n";
        }
    }
    rusage u{};getrusage(RUSAGE_SELF,&u);cerr<<"time "<<sec()<<" KiB "<<u.ru_maxrss<<"\n";
}
