// From here: bash code/multisign.sh 6
// Eight units modulo 15, large axes 7..23. Same endpoints as slope7.
#define AXES_ONLY
#define SLOPE
#include "sign10.cpp"
#include <sys/resource.h>
constexpr int big[]={7,11,13,17,19,23};
// In each order: a max over pairs at a single 3-class, all 3-classes
// and a pair, all 3-classes and one 5-class, all units, all except one
// 5-class. The 5-classes are paired between {1,4} and {2,3}.
using Five=array<U,5>;
Five evaluate(const U *a) {
    U x=a[0]+a[4],y=a[1]+a[5],z=a[2]+a[6],w=a[3]+a[7];
    U low=max(max(a[0],a[3])+max(a[1],a[2]),max(a[4],a[7])+max(a[5],a[6]));
    U both=max(x,w)+max(y,z),all=x+y+z+w;
    return {low,both,max(max(x,w),max(y,z)),all,all-min(min(x,w),min(y,z))};
}
void direct(const U *a,Five val){
    Five best{};
    for(int z=1;z<=15;z++) for(int c=1;c<=3;c++){
        U sum=0;
        for(int q=1;q<15;q++)if(gcd(q,15)==1){
            int p=2*q*z+1;
            if(gcd(p,15)!=1) continue;
            bool act=((c>>1)*(p%3==1)+(c&1)*(p%5==2||p%5==3))%2;
            if(act)sum+=a[(q%3-1)*4+q%5-1];
        }
        int i;
        if(z%3!=0){
            if(c==2){check(sum==0);continue;}
            if(z%5==0){check(sum==0);continue;}
            i=0;
        }else if(z%5==0){
            if(c==1){check(sum==0);continue;}
            i=3;
        }else i=c==1?1:c==3?2:4;
        best[i]=max(best[i],sum);
    }
    check(best==val);
}
int main(int argc,char**argv){
    check(argc==2);
    int s=stoi(argv[1]);check(2<=s&&s<=6);
    int n=1;for(int i=0;i<s;i++)n*=big[i];
    vector<uint8_t> flags(n);
    for(int i=0;i<n;i++){
        int w=i;
        for(int j=0;j<s;j++){
            if(w%big[j]==0)flags[i]|=1<<j;
            w/=big[j];
        }
    }
    vector<bool> comp(Q);
    vector<Batch> g;B a=B(1)<<84,b=a,total=0;int count=0;
    for(int p=3;p<Q;p+=2) if(!comp[p]){
        if(p<Q/p)for(int i=p*p;i<Q;i+=p+p)comp[i]=true;
        if(p<=97)continue;
        count++;
        if(g.empty()||p<=2048||U(p)*128>U(g.back().lo)*129||binary_search(begin(cuts),end(cuts),p))
            g.push_back({p,p,0,{}});
        U x=p<401?48:p<1001?30:p<3001?80:p<9974?24:1;
        U y=p>=9974?1:p>=1001&&p<3001?69:23;
        U div=(U(p)*p*y)<<14;
        check((div>>14)==U(p)*p*y);
        U l=a*x/div,h=up(b*x,div);total+=h;
        check(l>0&&h>=l&&total<(B(1)<<64));
        int pos=0;
        for(int j=s-1;j>=0;j--)pos=pos*big[j]+p%big[j];
        check(!flags[pos]);
        pos=pos*8+(p%3-1)*4+(p%5-1);
        g.back().hi=p;g.back().mass+=h;g.back().atoms.emplace_back(pos,l);
        a=a*(p-2)/p;b=up(b*(p-2),p);
    }
    U credit=a>>49;
    check(g.size()==1398&&count==1077846&&credit==2698664226&&U(total)==3250096581382668732ull);
    cout<<"Q "<<Q<<" groups "<<g.size()<<" price "<<U(total)<<" credit "<<credit<<" mod "<<n<<'\n';
    vector<U> mass(8*n),row(8*n);U low=0;
    int cnt=0, tests=0;
    for(auto it=g.rbegin();it!=g.rend();it++){
        auto put=[&](){for(auto [pos,v]:it->atoms)mass[pos]+=v,low+=v;};
        bool one=it->atoms.size()==1;
        if(one)put();
        row=mass;U* p=row.data();
        axis<7,8>(p,8*n);axis<11,56>(p,8*n);
        if(s>=3)axis<13,616>(p,8*n);
        if(s>=4)axis<17,8008>(p,8*n);
        if(s>=5)axis<19,136136>(p,8*n);
        if(s>=6)axis<23,2586584>(p,8*n);
        check(accumulate(p,p+8,U(0))==low);
        array<Five,64> best={};
        array<array<int,5>,64> index;
        for(auto &v:index)v.fill(-1);
        for(int j=0;j<n;j++){
            U* ptr=p+8*j;
            Five dt=evaluate(ptr);
            if(s==2||(U(j)*110119+U(cnt)*27)%1000003==0){direct(ptr,dt);tests++;}
            int k=flags[j];
            for(int i=0;i<5;i++)if(index[k][i]<0||dt[i]>best[k][i])
                best[k][i]=dt[i],index[k][i]=j;
        }
        cout<<it->lo<<" "<<it->hi<<" "<<it->mass;
        for(int j=0;j<(1<<s);j++)for(int i=0;i<5;i++){
            check(index[j][i]>=0&&best[j][i]<=low);
            cout<<" "<<low-best[j][i]+credit<<" "<<index[j][i];
        }
        cout<<'\n';
        if(!one)put();
        if(++cnt%100==0||cnt==int(g.size()))
            cerr<<cnt<<" low "<<low<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
    rusage u{};getrusage(RUSAGE_SELF,&u);
    cerr<<"direct "<<tests<<" peak KiB "<<u.ru_maxrss<<endl;
}
