// Here: bash code/axiscredit.sh 0 4
#define AXISCREDIT_USE_FACTORS
#include "primefield.cpp"
struct Band {Word lo,mid,hi,u,v;};
Band bands[39];
// Two times J(D), in units of 3^-10
Word capwt(Word w){
    return min(2*w,max(w,Word(2u<<20)));
}
struct Pay{
    Word n=0,U=0,V=0,H=0,uv=0,ub=0,vc=0,s=0,t=0,large=0;
    Big a=0,c=0,ma=0,mc=0,ra=0,rc=0;
    void add(const Entry& e,int j){
        n++;
        auto [lo,mid,hi,u,v]=bands[j];
        Word m=e.p>>1,x=min(e.a,e.b),y=max(e.a,e.b);
        if(y<=lo&&x<=u)return;
        Word h=gcd(x,y);
        if(y<=lo&&h<=u)return;
        Factors f(m,e.q);
        bool one=false,two=false;
        Big wa=0,wc=0;
        auto include=[&](Word d){
            if(d<=mid)one=true;
            else if(d<=hi){
                Big cost=Big(d)*capwt(f.wt);
                a+=cost;wa=max(wa,cost);
            }
        };
        f.walk(y,1,lo,0,include);
        if(x>lo)f.walk(x,1,lo,0,[&](Word d){if(y%d)include(d);});
        if(h>u){
            chk(h<(1ull<<23));
            f.walk(h,1,u,0,[&](Word d){
                if(d<=v)two=true;
                else{
                    Big cost=Big(d)*d*capwt(f.weight(m/d));
                    c+=cost;wc=max(wc,cost);
                }
            });
        }
        U+=one;V+=two;uv+=one&&two;ub+=one&&y>mid;vc+=two&&h>v;
        H+=y>=(Word(1)<<20) || y*y>=(Word(1)<<j);
        large+=(y>hi);
        ma+=wa;mc+=wc;
        if(y>mid&&y<=hi){s++;ra+=Big(y)*capwt(f.weight(m/h));}
        if(h>v){t++;rc+=Big(h)*h*capwt(f.weight(m/h));}
    }
    void dump(int j){
        if(!n)return;
        cout<<j;
        for(auto x:{n,U,V,H,uv,ub,vc,s,t,large})cout<<","<<x;
        for(auto x:{a,c,ma,mc,ra,rc})cout<<","<<digits(x);
        cout<<"\n";
    }
};
int main(int argc,char**argv){
    chk(argc==3);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);chk(0<=lo&&lo<hi&&hi<=256);
    init();
    for(int j=23;j<39;j++){
        int row;auto& b=bands[j];
        cin>>row>>b.lo>>b.mid>>b.hi>>b.u>>b.v;
        chk(cin.good()&&row==j&&b.v<b.lo&&b.u<=b.v&&b.lo<b.mid&&b.mid<b.hi);
    }
    auto start=chrono::steady_clock::now();
    Pay w[39],sm;
    Word ctr[packed::count]{};
    for(int i=lo;i<hi;i++){
        Reader f(path(".work/p",i));
        chk(f.head.lo==border(i)&&f.head.hi==border(i+1));
        for(int s=0;s<packed::count;s++){
            f.start(s);
            while(f.left){
                Entry e=f.next();
                int j=63-__builtin_clzll(e.p);
                chk(j>=23&&j<39);
                w[j].add(e,j);ctr[s]++;
                if(e.q<=31)sm.add(e,j);
            }
        }
        if((i+1)%4==0||i==hi-1)cerr<<"after "<<i+1<<" CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    cout<<"counts";for(auto x:ctr)cout<<","<<x;cout<<"\n";
    for(int j=23;j<39;j++)w[j].dump(j);
    sm.dump(0);
    struct rusage z{};getrusage(RUSAGE_SELF,&z);
    cerr<<"wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" KiB "<<z.ru_maxrss<<endl;
}
