// Here: bash code/oldshift.sh 4999
// Reuse the exact old-pair and binary-choice price. The columns after
// unshifted bounds are worst row totals once their k largest entries have gone.
#define main pastfixed_program
#include "pastfixed.cpp"
#undef main
using namespace oldfixed;
namespace shifted {
constexpr int K=6;
struct Sum {
    I total=0;
    array<I,K> best{};
    void add(I x){
        check(x>=0);
        total+=x;
        if(x<=best.back())return;
        for(int i=0;i<K;i++)if(x>best[i])swap(x,best[i]);
    }
};
I value(const Price& t){
    I x=0,y=t.ref;
    for(int i=0;i<int(t.star0.size());i++){
        x+=max(t.star0[i],t.star1[i]);y+=max(I(0),t.pos[i]+t.change[i]);
    }
    check(max(t.ref,t.all)<=min(x,y)&&min(x,y)<=t.edge);
    return min(x,y);
}
void write_group(const vector<P>& v){
    int n=int(v.size());check(n&&n<=1000);
    Price all(n),off(n);
    vector<array<Sum,2>> z(n);
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
        Data d(v[i],v[j]);
        bool r=v[i].on[2],s=v[j].on[2];
        Edge e=d.cost(v[i],v[j],2);
        if(i==j){
            all.one(r,i,e);
            z[i][0].add(r?e.a:e.d);z[i][1].add(e.d);
        }else{
            all.two(r,s,i,j,e);
            off.two(r,s,i,j,e);
            I a=r?(s?e.a:e.b):(s?e.c:e.d);
            I b=r?e.b:e.d,c=s?e.c:e.d;
            z[i][0].add(max(a,b));z[i][1].add(max(c,e.d));
            z[j][0].add(max(a,c));z[j][1].add(max(b,e.d));
        }
    }
    array<I,K+1> out{};
    for(int i=0;i<n;i++){
        auto& a=z[i][0];auto& b=z[i][1];
        check(a.total==all.star0[i]&&b.total==all.star1[i]);
        I t=a.total,w=b.total;
        out[0]+=max(t,w);
        for(int k=1;k<=K;k++){
            t-=a.best[k-1];w-=b.best[k-1];check(min(t,w)>=0);
            out[k]+=max(t,w);
        }
    }
    check(out[0]>=value(all)&&value(off)<=value(all));
    cout<<v[0].q<<','<<n<<','<<dec(value(all))<<','<<dec(value(off));
    for(I x:out)cout<<','<<dec(x);
    cout<<"\n";
    groups++;combined+=U(n)*n;
}
}
int main(int argc,char**argv){
    check(argc==2);
    U limit=stoull(argv[1]);
    fill();
    cutoff=32768;
    unsigned long long p,q,h,g;
    vector<P> v;U labels=0;
    while(scanf("%llu,%llu,%llu,%llu",&p,&q,&h,&g)==4&&q<=limit){
        if(!v.empty()&&q!=v.back().q){
            check(q>v.back().q);shifted::write_group(v);v.clear();
        }
        check(v.empty()||p>v.back().p);
        v.emplace_back(p,q,h,g);labels++;
    }
    check(labels>0);
    shifted::write_group(v);
    cerr<<"labels "<<labels<<" groups "<<groups<<" ordered "<<combined<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<"\n";
}
