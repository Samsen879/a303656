// Here: bash code/ordmoment.sh 0 32
#define AXISCREDIT_USE_FACTORS
#include "primefield.cpp"
using u64=uint64_t;
constexpr int N=80*128;
struct Bucket{
    u64 n=0, big=0, both=0;
    void add(bool b,bool c){n++;big+=b;both+=c;}
};
Bucket tab[39][2][N];
unsigned ix(u64 n){
    if(n<256)return n;
    int t=56-__builtin_clzll(n);
    return (t<<7)+(n>>t);
}
int main(int argc,char**argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256);
    auto start=chrono::steady_clock::now();
    Word ctr[packed::count]{};
    int cut[39]{};
    for(int j=23;j<=38;j++){
        int k;cin>>k>>cut[j];
        chk(cin.good()&&k==j);
    }
    for(int i=lo;i<hi;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                const Entry e=f.next();
                const int j=63-__builtin_clzll(e.p);
                chk(j>=23&&j<39);
                const u64 A=e.a,B=e.b,C=gcd(A,B),P=A*B;
                chk(A&&B&&P&&Big(A)*B==P);
                bool h=P>u64(cut[j]);
                bool g=P>1000000 || P*P*10000>(e.p>>1);
                tab[j][0][ix(C)].add(h,g);
                tab[j][1][ix(P)].add(h,g);
                ctr[s]++;
            }
        }
        if((i+1)%4==0||i==hi-1)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<=38;j++)for(int h=0;h<2;h++)for(int i=0;i<N;i++){
        auto q=tab[j][h][i];
        if(q.n)cout<<j<<","<<h<<","<<i<<","<<q.n<<","<<q.big<<","<<q.both<<"\n";
    }
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
