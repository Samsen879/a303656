// Here: bash code/shortreal.sh 0 4
#define AXISCREDIT_USE_FACTORS
#include "primefield.cpp"
constexpr Word lim=1u<<24,unit=1u<<16;
vector<unsigned> tab;
void setup(){
    init();
    tab.resize(lim/2);
    for(Word p:primes){
        if(p*p>=lim)break;
        for(Word i=p*p;i<lim;i+=2*p)if(!tab[i/2])tab[i/2]=p;
    }
    tab[0]=scale;
    for(Word i=3;i<lim;i+=2){
        Word p=tab[i/2];if(!p)p=i;
        Word k=i/p;
        Word w=tab[k/2];
        if(k%p)w=p>31?2*w:4*(w/3);
        chk(w>0&&w<(1u<<26));
        tab[i/2]=w;
    }
}
Word weight(Word d,Word q){
    // d odd, q largest prime divisor.
    chk(q>=3&&d%q==0);
    do{d/=q;}while(d%q==0);
    Word w=q<=31?4:2,t=q<=31?3:1;
    if(d>=lim){
        for(Word p:primes){
            if(p*p>d){chk(false);break;}
            if(d%p)continue;
            do{d/=p;}while(d%p==0);
            if(p<=31){w*=4;t*=3;}else w*=2;
            if(d<lim)break;
        }
    }
    chk(d<lim&&tab[d/2]%t==0);
    w=w*(tab[d/2]/t);
    chk(w<(1u<<26));
    return min(2*w,max(w,Word(2u<<20)));
}
struct Pair{Word low,high;};
Pair H[39][32][16];
struct Sum{
    Word n=0,nb=0,np=0,nc=0;
    Big raw=0,rc=0,lo=0,hi=0,axis=0;
    void add(const Entry&e,int j){
        Word m=e.p/2,a=min(e.a,e.b),b=max(e.a,e.b);
        Word c=gcd(a,b);
        chk(c<(1u<<23));
        Word P=a*b;
        bool B=b>=256 || 10000*b*b*b*b>m;
        bool K=P>=(1u<<19) || 10000*P*P>m;
        chk(!K||B);
        Word v=weight(m/c,e.q);
        Word da=(B?b:0),dc=c*c,t=da+dc;
        unsigned rad=(m>>(j-6))-32;
        chk(rad<32);
        auto [x,y]=H[j][rad][K||c>=16?0:c];
        Word f=K?a:c;
        Word s=min(x*f,t*unit),u=min(y*f,t*unit);
        chk(s<=u);
        n++;nb+=B;np+=K;nc+=c>1;
        raw+=Big(da)*v;rc+=Big(dc)*v;
        lo+=Big(s)*v;hi+=Big(u)*v;
        if(K)axis+=Big(u)*v;
    }
    void dump(int j)const{
        if(!n)return;
        cout<<j;
        for(Word x:{n,nb,np,nc})cout<<","<<x;
        for(Big x:{raw,rc,lo,hi,axis})cout<<","<<digits(x);
        cout<<"\n";
    }
};
int main(int argc,char**argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256&&hi-lo<=32);
    auto start=chrono::steady_clock::now();
    setup();
    for(int j=23;j<39;j++)for(auto&v:H[j])for(auto&[x,y]:v){
        cin>>x>>y;chk(cin.good()&&x<=y&&y<(1u<<21));
    }
    Sum z[39],sm;Word ctr[packed::count]{};
    for(int i=lo;i<hi;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                int j=63-__builtin_clzll(e.p);
                chk(j>=23&&j<39);
                z[j].add(e,j);ctr[s]++;
                if(e.q<=31)sm.add(e,j);
            }
        }
        cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<39;j++)z[j].dump(j);
    sm.dump(0);
    struct rusage r{};getrusage(RUSAGE_SELF,&r);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
      <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" peak KiB "<<r.ru_maxrss<<endl;
}
