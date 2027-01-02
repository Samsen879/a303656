// Here: bash code/ordview.sh 128 256
#define TRIM_VIEW
#include "censusmerge.cpp"
#include "rowextra.hpp"
static int level(U p){return 63-__builtin_clzll(p);}
static int bucket(U q){return (q>=101)+(q>=1001)+(q>=10001)+(q>=100001)+(q>=1000001);}
static int shape(const Entry&e){
    int j=level(e.p);chk(j>=38&&j<=43);
    int t=critical::big(gcd(e.a,e.b),j)+2*(B(e.a)*e.b>critical::floors[j-38]);
    chk(t>=1&&t<=3);return t;
}
static U gamma16(const Entry&e){
    U d=D(e),c=gcd(e.a,e.b),k=(e.a/c)*(e.b/c);
    chk(d>300001&&k&&d%k==0&&d*c==e.p/2);
    U g=RowExtra::gamma(d,k,(e.p/2)/min(e.a,e.b));
    chk(g>=16&&g<(1ull<<26));
    return g;
}
struct Tot {
    U n=0,m=0,g=0,peak=0,p=0,k=0,repeat=0,wins=0;
    B all=0,over=0,extra=0,unitmax=0;
    static void add(B&sum,B x){chk(sum+x>=sum);sum+=x;}
    void pay(U d,U q,U w,U hits,U t,U ar,U id,U count){
        if(!hits)return;
        // floor(2^64 a_D); compact(d)=Z I(d).
        B num=(B(5)*w)<<64,den=B(Z)*d*(1+(q>31)),a=num/den;
        chk(a>0&&a<(B(1)<<64)&&w<=2048*Z&&t>=16*hits&&hits<=count&&count<(1ull<<33));
        n+=hits;m++;repeat+=hits>1;g+=ar;k+=t;wins+=id;
        chk(k>=t&&n<(1ull<<33)&&m<=n&&wins<=m);
        add(all,a*hits);add(over,a*(hits-1));add(extra,a*(t-16*hits));
        if(a*(t-16)>unitmax){unitmax=a*(t-16);peak=d;p=q;}
    }
    void save(int i,int l){
        cout<<i<<" "<<l<<" "<<n<<" "<<m<<" "<<repeat<<" "<<wins<<" "<<g<<" "<<k
            <<" "<<wide(all)<<" "<<wide(over)<<" "<<wide(extra)
            <<" "<<wide(unitmax)<<" "<<peak<<" "<<p<<"\n";
    }
};
int main(int argc,char**argv){
    chk(argc>=6);bool sample=string(argv[1])=="sample";chk(sample||string(argv[1])=="run");
    ofstream note(argv[2]);chk(note.good());
    vector<Entry> notes;
    U last=0,tally=0,top=0;
    auto start=chrono::steady_clock::now();
    for(int i=3;i<argc;i+=3){
        chk(i+2<argc);
        U a=stoull(argv[i]),b=stoull(argv[i+1]);
        if(last)chk(last==a);
        Source s;s.open(argv[i+2],level(a)+31,notes,sample,cerr);
        chk(s.first==a&&s.last==b);
        last=b;tally+=s.xtra;
    }
    chk(notes.size()==tally&&tally<(1ull<<28));
    sort(notes.begin(),notes.end(),[](const Entry&x,const Entry&y){
        return make_pair(D(x),x.p)<make_pair(D(y),y.p);
    });
    Tot sums[4][7];
    for(size_t i=0,b=0;i<notes.size();i=b){
        U d=D(notes[i]),q=notes[i].q;
        while(b<notes.size()&&D(notes[b])==d)b++;
        U w=compact(d),prev=0;
        U hits[4]{},ar[4]{},mass[4]{},lo[4]{},cross[4]{};
        for(size_t l=i;l<b;l++){
            auto&e=notes[l];chk(q==e.q&&e.p>prev);prev=e.p;
            int s=shape(e);U g=gamma16(e);
            chk(g>=16);
            bool take[]={bool(s&1),bool(s&2),s==3,true};
            for(int h=0;h<4;h++)if(take[h]){
                hits[h]++;ar[h]+=g>16;mass[h]+=g;
                if(!lo[h])lo[h]=level(e.p);
                cross[h]|=lo[h]!=U(level(e.p));
            }
            if(b-i>1||g>16||(s&2)){
                note<<d<<" "<<q<<" "<<e.p<<" "<<e.a<<" "<<e.b<<" "<<s<<" "<<g<<" "<<w<<"\n";
                top++;
            }
        }
        for(int h=0;h<4;h++)for(int l:{bucket(q),6})
            sums[h][l].pay(d,q,w,hits[h],mass[h],ar[h],cross[h],tally);
    }
    for(int h=0;h<4;h++)for(int l=0;l<=6;l++)sums[h][l].save(h,l);
    note.close();chk(note.good()&&cout.good());
    rusage m{};getrusage(RUSAGE_SELF,&m);
    cerr<<"labels "<<tally<<" support "<<top<<" wall "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()
        <<" cpu "<<double(clock())/CLOCKS_PER_SEC<<" rss "<<m.ru_maxrss<<endl;
}
