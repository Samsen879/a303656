// Here: bash code/nearview.sh 4096
#define main connected_diagcheck
#include "diagcheck.cpp"
#undef main
static string decimal128(B x){
    string w;do{w+=char('0'+x%10);x/=10;}while(x);reverse(w.begin(),w.end());return w;
}
static U topPart(U d,U q){
    U u=1;
    while(d%q==0){d/=q;u*=q;}
    return u;
}
static bool largeT(U d,U r,U h,U g,U s){
    if(r%s)return false;
    U e=r/s,t=d/e/max(h/gcd(h,e),g/gcd(g,e));
    chk(t==1||t==s);return t==s;
}
static U pack(const Entry &e){
    U m=e.p>>1,c=gcd(e.a,e.b),d=m/c,Q=topPart(d,e.q),r=d/Q;
    chk(d>300001&&d<(1ull<<42)&&Q>1&&m%e.a==0&&m%e.b==0);
    U h=m/e.a,g=m/e.b,l=grade(d,h,g);
    chk(l>=16&&l<(1u<<20));
    return (d<<22)+(l<<2)+largeT(d,r,h,g,3)+2*largeT(d,r,h,g,5);
}
static U grade16(U x){return (x>>2)&((1u<<20)-1);}
static vector<U> little;
struct Node {
    U d=0,q=1,Q=1,l=1,s=1;
    explicit Node(U D):d(D){
        U m=d;
        auto increase=[&](U p){
            q=p;Q=1;
            do{m/=p;Q*=p;}while(m%p==0);
            if(p<=31){l*=4;s*=3;}else l*=2;
        };
        for(auto p:little){
            if(p*p>m)break;
            if(m%p==0)increase(p);
        }
        if(m>1)increase(m);
        if(q>31){chk(!(l&1));l/=2;}
        chk(q<=997&&d%q==0&&Q>1&&l<=(1u<<24)&&s<=(1u<<16));
    }
    U lower(U power)const{
        B num=(B(1)<<68)*l,den=B(d)*s*power;
        chk(power<=Q&&den>0);
        return fit(num/den);
    }
};
struct Price {
    U cells=0,pairs=0,repeats=0,peak=0,raised=0;
    B original=0,sub=0,errors=0,suberr=0;
    void take(const vector<U>&rows,U i,U a,U j,U b,U ratio,U base){
        U z=1+(ratio!=1);
        U weight=0,rise=0;
        for(U x=i;x<a;x++)for(U y=j;y<b;y++){
            U u=grade16(rows[x]),v=grade16(rows[y]);
            U flag=ratio==1?0:(ratio==3?1:2);
            U t=(flag&rows[y])?ratio:1;
            U c=min(u*t,v);
            add(weight,c);add(rise,c>min(u,v));
        }
        U amt=z*(a-i)*(b-j);
        add(cells,z);add(pairs,amt);add(repeats,z*((a-i)*(b-j)>1));
        add(raised,z*rise);peak=max(peak,(a-i)*(b-j));
        chk(weight>=16*(a-i)*(b-j));
        original+=B(base)*weight*z;sub+=B(base)*16*z;
        errors+=B(weight)*z;suberr+=16*z;
        chk(original<(B(1)<<110)&&errors<(B(1)<<85));
    }
    void save(int s,int m,U n){
        cout<<s<<" "<<m<<" "<<n<<" "<<cells<<" "<<pairs<<" "<<repeats<<" "<<peak<<" "<<raised
            <<" "<<decimal128(original)<<" "<<decimal128(errors)<<" "<<decimal128(sub)<<" "<<decimal128(suberr)<<"\n";
    }
};
static void run(int s,int end){
    vector<U> data;
    data.reserve(120000000);
    for(int block=1024;block<end;block++){
        Reader f(path(".work/lo",block));
        chk(f.head.lo==border(block)&&f.head.hi==border(block+1));
        f.start(s);
        while(f.left){chk(data.size()<120000000);data.push_back(pack(f.next()));}
    }
    sort(data.begin(),data.end());
    Price t[5];
    auto n=data.size();
    auto read=[&](U i){return data[i]>>22;};
    U heads[6]{};
    for(U i=0,a;i<n;i=a){
        U d=read(i);
        a=i+1;while(a<n&&read(a)==d)a++;
        chk(a-i<=4096);
        Node v(d);
        U base=v.lower(v.Q);
        t[0].take(data,i,a,i,a,1,base);
        if(d<(1u<<24))continue;
        t[1].take(data,i,a,i,a,1,base);
        if(d>=(1ull<<40))t[2].take(data,i,a,i,a,1,base);
        for(U r:{3,5}){
            if(d<(1ull<<24)*r*r*r*r*r*r||v.q<r)continue;
            U j=heads[r];
            while(j<n&&read(j)<d*r)j++;
            heads[r]=j;
            if(j==n||read(j)!=d*r)continue;
            U b=j+1;while(b<n&&read(b)==d*r)b++;
            Node high(d*r);
            chk(high.q==v.q&&b-j<=4096);
            t[r==3?3:4].take(data,i,a,j,b,r,high.lower(v.Q));
        }
    }
    for(int u=0;u<5;u++)t[u].save(s,u,n);
    rusage r{};chk(!getrusage(RUSAGE_SELF,&r));
    cerr<<s<<" count "<<n<<" cpu "<<clock()/double(CLOCKS_PER_SEC)<<" peak "<<r.ru_maxrss<<endl;
}
int main(int argc,char**argv){
    chk(argc==2);int end=stoi(argv[1]);
    chk(end==3072||end==4096);
    for(U p=3;p<=997;p+=2){
        bool ok=true;
        for(U q:little)if(p%q==0){ok=false;break;}
        if(ok)little.push_back(p);
    }
    for(int s=0;s<8;s++)run(s,end);
}
