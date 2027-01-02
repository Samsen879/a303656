// Here: bash code/weightbands.sh 4096 1
// (1609), sorted by the divisor u of both low parts and by multiplicity.
#define BRIDGE_43
#define BRIDGE_FUSED
#define BRIDGE_FRAMES
#define BRIDGE_LOW 8
#define BRIDGE_SHARED_ONLY
#define BRIDGE_WEIGHT_BANDS
#include "cost39.cpp"
#include <cmath>
#include <fstream>
constexpr I bins[]={1,3,5,7,11,13,17,31,97,241,397,599,743,997};
constexpr int K=size(bins);
struct Point{
    B a,b;
    U d,j,w,x,y;
    I n,h,l,scale;
    U signedSum[4]{};
    U ratio=65535;
};
inline void add128(B& v,B x){chk(!__builtin_add_overflow(v,x,&v));}
static B taugrid[10][42];
static U pow3[11];
static void readcaps(){
    ifstream in("code/receipts/cellgrid.txt");int x,y;U h,l;
    for(int j=1;j<=9;j++)for(int i=0;i<42;i++){
        chk(bool(in>>x>>y>>h>>l)&&x==j&&y==i&&h<=1);
        taugrid[j][i]=(B(h)<<64)+l;
    }
    chk(!(in>>x));
    pow3[0]=1;for(int k=1;k<=10;k++)pow3[k]=pow3[k-1]*3;
}
struct Exc {
    U lo=0,hi=0;
    Big sum,base,large,small;
    void count(U j,U l,U h,U t,U v){
        chk(l<=h&&t<v);
        sum.term(j,h,h);base.term(j,l,l);
        if(h>t){++hi;put(large,j,B(h)*h-B(t)*t);}
        if(l>v){++lo;put(small,j,B(l)*l-B(v)*v);}
    }
    static void put(Big&z,U j,B b){
        z.part(0,B(U(b))*j);z.part(1,(b>>64)*j);
    }
    void print(ostream& out)const{
        out<<' '<<lo<<' '<<hi<<' '<<base.str()<<' '<<sum.str()<<' '<<small.str()<<' '<<large.str();
    }
};
static ofstream signfile;
static U ceilroot(B);
struct SignedWeight{
    U ratio=65535,amount=0;
    int flag=0;
    void fill(U M,U C,B P,U D,U num,U den,U t,bool divides){
        if(P>M||B(P)*P*400>M)return;
        chk(C<325&&t==16);
        U x=571,b=1000;
        if(B(P)*P*10000<=M){x=515;b=divides?515:718;}
        else if(B(P)*P*900<=M){x=548;b=849;}
        // R = ceil(2^40 b/sqrt(C)), by integer comparison
        U R=ceilroot(((B(b*b)<<80)+C-1)/C);
        chk(R>1ull<<44&&R<=1ull<<50);
        ratio=min<U>(65535,fit((B(x)<<56)/(C*R)));
        chk(ratio>=2000);
        B s=B(1000)*den*D;
        amount=fit(((B(R)<<(24+num))+s-1)/s);
        U p=2*M+1;
        int mask=int(p%12==7)|2*int(p%5==2||p%5==3);
        flag=1;
        for(int i=1;i<=3;i++)if(__builtin_parity(unsigned(i&mask))==0)flag|=1<<i;
    }
};
struct Bracket{
    Big low,high,exlow,exhigh;
    U possible=0;
    void addprice(U j,U l,U h,U cutoff,U t,U v){
        chk(l<=h&&t<v);
        B x=B(l)*min(l,cutoff),y=B(h)*h;
        Exc::put(low,j,x);Exc::put(high,j,y);
        if(x>B(v)*v)Exc::put(exlow,j,x-B(v)*v);
        if(y>B(t)*t)Exc::put(exhigh,j,y-B(t)*t);
        possible+=h>cutoff;
    }
    void show(ostream&out)const{
        out<<' '<<possible<<' '<<low.str()<<' '<<high.str()<<' '<<exlow.str()<<' '<<exhigh.str();
    }
};
struct Excess {
    Bracket z[4];
    U n=0,h=0,t=0,e=0;
    Exc all,axis,one;
    void collect(U q,I i,const Point& p){
        U j=63-__builtin_clzll(q),a=p.scale%256,b=p.scale/256;
        chk(j>=1&&j<=9&&a<=20&&b<=10&&p.d*q<(1ull<<42));
        U d=p.d*q*pow3[b];
        B g=taugrid[j][i]<<a;
        U low=fit(g/d),up=fit((g+(1ull<<a))/d+1);
        chk(low<up&&up-low<=2&&p.x>=p.h&&p.w>=p.y&&p.y>=p.x&&p.y>=p.n);
        U err=p.n+1+(p.y>>39);
        ++n;h+=p.h>0;t+=p.n;e+=p.h;
        all.count(p.j,p.w-p.n,p.w,low,up);
        axis.count(p.j,p.y>err?p.y-err:0,p.y,low,up);
        one.count(p.j,p.x-p.h,p.x,low,up);
        U cutoff=fit((B(p.ratio)<<(48+a))/(p.d*pow3[b]));
        for(int c=0;c<4;c++){
            U h=p.signedSum[c],e=p.n+1+(h>>39);
            chk(h>=p.n&&h<=p.y);
            z[c].addprice(p.j,h>e?h-e:0,h,cutoff,low,up);
        }
    }
    void show(ostream& out,U q,int i)const{
        if(!n)return;
        signfile<<q<<' '<<i<<' '<<n;
        for(int k:{0,2,1,3})z[k].show(signfile);
        signfile<<'\n';
        out<<q<<' '<<i<<' '<<n<<' '<<h<<' '<<t<<' '<<e;
        all.print(out);axis.print(out);one.print(out);
        out<<'\n';
    }
};
static ofstream excessfile;
static U ceilroot(B x){
    U w=U(sqrtl((long double)x));
    chk(w>0&&w<(1ull<<61));
    while(B(w)*w<x)++w;
    while(B(w-1)*(w-1)>=x)--w;
    chk(B(w-1)*(w-1)<x&&x<=B(w)*w);
    return w;
}
struct Score{
    Big all,diag,one,sub;
    U kept=0,units=0,hits=0,extra=0,pairs=0,unitpairs=0;
    void collect(const Point& v){
        auto prod=[](Big& z,U j,B p){
            z.part(0,B(U(p))*j);z.part(1,(p>>64)*j);
        };
        all.term(v.j,v.w,v.w);one.term(v.j,v.x,v.x);
        prod(diag,v.j,v.a);prod(sub,v.j,v.b);
        ++kept;units+=v.h>0;
        add(hits,v.n);add(extra,v.h);
        add(pairs,U(v.n)*(v.n-1));if(v.h)add(unitpairs,U(v.h)*(v.h-1));
    }
    void show(char key,int i,int y)const{
        if(kept)cout<<key<<','<<i<<','<<y<<','<<kept<<','<<units<<','<<hits<<','<<extra<<','
              <<pairs<<','<<unitpairs<<','<<all.str()<<','<<diag.str()<<','<<one.str()<<','<<sub.str()<<'\n';
    }
};
struct Mesh {
    Score support[42][K],count[42][32];
    void take(const Point& v){
        chk(v.n&&v.n>=(v.h)&&v.w>=v.x&&v.d&&v.l>=1&&v.l<=997);
        I i=63-__builtin_clzll(v.d);
        auto t=lower_bound(begin(bins),end(bins),v.l)-bins;
        chk(i<42&&t<K);
        support[i][t].collect(v);
        count[i][31-__builtin_clz(v.n)].collect(v);
    }
    void show()const{
        for(int i=0;i<42;i++){
            for(int t=0;t<K;t++)support[i][t].show('p',i,bins[t]);
            for(int t=0;t<32;t++)count[i][t].show('n',i,t);
        }
    }
} mesh;
struct Map{
    int bits;
    vector<I> slots;
    vector<Point> values;
    Work core;
    U top=0,labels=0,ones=0,visits=0,unitvisits=0,peak=0;
    explicit Map(int b):bits(b),slots(SMALL+(1u<<bits)),core(10){
        values.reserve(min(16000000u,(1u<<bits)*7/8));
    }
    inline Point& get(const Div&v){
        I a=v.d<SMALL?I(v.d):SMALL+I((v.d*0x9e3779b97f4a7c15ULL)>>(64-bits));
        while(I k=slots[a]){
            auto& z=values[k-1];if(z.d==v.d){chk(z.j==v.j&&z.l==v.last&&z.scale==v.scale);return z;}
            chk(a>=SMALL);if(++a==slots.size())a=SMALL;
        }
        chk(values.size()<16000000&&values.size()<(1u<<bits)*7/8&&v.j&&v.j<=v.d*J&&v.last<top);
        values.push_back({0,0,v.d,v.j,0,0,0,0,0,v.last,v.scale});
        slots[a]=I(values.size());
        return values.back();
    }
    void finish(){
        if(!top)return;
        Excess out[42];
        for(const auto&v:values){
            mesh.take(v);
            I i=63-__builtin_clzll(v.d);
            out[i].collect(top,i,v);
        }
        for(int i=0;i<42;i++)out[i].show(excessfile,top,i);
        peak=max<U>(peak,values.size());
        cerr<<"q "<<top<<" unique "<<values.size()<<" CPU "<<clock()/double(CLOCKS_PER_SEC)<<endl;
        top=0;values.clear();fill(slots.begin(),slots.end(),0);
    }
    void see(const Entry&e){
        if(top!=e.q){chk(top<e.q);finish();top=e.q;}
        chk(e.p%4==3&&e.a&&e.b&&e.p/2%e.a==0&&e.p/2%e.b==0&&e.q<1001);
        U M=e.p/2,C=gcd(e.a,e.b),D=M/C,H=M/min(e.a,e.b);
        U k=(e.a/C)*(e.b/C);chk(k&&D>300001&&D%k==0&&D%H==0&&D%e.q==0);
        U r=D;
        do{r/=e.q;}while(r%e.q==0);
        core.divisors(r,1);
        U t=gamma16(D,k,H);chk(16<=t&&t<=16*(D/H));
        U den=16*core.den*D;
        U w=fit(((S<<core.num)*t+den-1)/den);
        U x=C==1?fit(((S<<core.num)*16+den-1)/den):0;
        chk(w&&w>=x&&((C==1)==bool(x))&&labels<(1u<<29));
        ++labels;ones+=C==1;visits+=core.n;if(x)unitvisits+=core.n;
        B a=B(w)*w,b=B(x)*x;
        U h=M/e.a,g=M/e.b;
        chk(t<(1ull<<25)&&core.num<=20);
        SignedWeight sw;
        sw.fill(M,C,B(e.a)*e.b,D,core.num,core.den,t,gcd(h,g)%e.q==0);
        chk(!sw.flag||(sw.amount>0&&sw.amount<=w));
        for(int j=0;j<core.n;j++){
            auto& z=get(core.ds[j]);
            U y=w;
            if(t>16){
                U u=z.d,v=max(h/gcd(h,u),g/gcd(g,u));
                chk((D/u)%v==0);
                U k=16*((D/u)/v);
                if(k<t){
                    U R=ceilroot(B(t)*k<<70);
                    y=fit(((B(R)<<(29+core.num))+den-1)/den);
                    chk(x<=y&&y<=w);
                }
            }
            for(int c=0;c<4;c++)add(z.signedSum[c],(sw.flag>>c)&1?sw.amount:y);
            z.ratio=min(z.ratio,sw.ratio);
            add(z.w,w);add(z.x,x);add(z.y,y);add128(z.a,a);add128(z.b,b);
            ++z.n;z.h+=bool(x);
        }
    }
};
int main(int argc,char**argv){
    chk(argc==6);
    int n=stoi(argv[1]),s=stoi(argv[2]);
    int part=stoi(argv[3]),parts=stoi(argv[4]);
    chk((n==3072||n==4096)&&0<=s&&s<8&&0<=part&&part<parts&&parts<=16);
    readcaps();excessfile.open(argv[5]);chk(bool(excessfile));
    signfile.open(string(argv[5])+".sign");chk(bool(signfile));
    rlimit lim{3840ull<<20,3840ull<<20};chk(!setrlimit(RLIMIT_AS,&lim));
    const auto start=chrono::steady_clock::now();
    Blocks blocks(n,".work/lo",1024);init();
    Map m(s<=1?19:s==2?23:s<=3?24:25);
    U rows=blocks.range(s,s+1,[&](int j,const Entry&e){
        chk(j==s);
        if((e.q/2)%parts==U(part))m.see(e);
    });
    m.finish();U full=m.labels;chk(full<=rows);
    excessfile<<"end "<<n<<' '<<s<<' '<<part<<' '<<parts<<' '<<rows<<' '<<full<<'\n';
    excessfile.close();chk(bool(excessfile));
    signfile<<"end "<<n<<' '<<s<<' '<<part<<' '<<parts<<' '<<rows<<' '<<full<<'\n';
    signfile.close();chk(bool(signfile));
    cout<<"bands,"<<n<<','<<s<<','<<full<<','<<m.ones<<','<<m.visits<<','<<m.unitvisits<<','<<m.peak<<'\n';
    mesh.show();
    rusage r{};chk(!getrusage(RUSAGE_SELF,&r));
    cerr<<"CPU "<<clock()/double(CLOCKS_PER_SEC)<<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<" peak KiB "<<r.ru_maxrss<<'\n';
}
