// Replay here: bash code/toptilt.sh 3 19
#define SELECTOR_LIBRARY
#define REDUCE_ZERO_TOP
#include "selector.cpp"
#include <ctime>
struct Clip {
    T once[2],cap[2][28]{};
    U half[2],power;
    Edge main;
    int a;
};
T cone(U n,const Row &x){
    U k=x.D/x.n,t=x.D/max(x.h,x.g);
    check(k&&t&&t<=k);
    U h=16*t;
    if(x.D>300001){
        if(T(16)*k*k<=x.D)h=16;
        else{
            T rhs=T(41)*41*41*k*k;
            U l=0,r=h;
            while(l+1<r){
                U c=(l+r)/2;
                if(T(c)*c*c*x.D>=rhs)r=c;else l=c;
            }
            h=r;
        }
    }
    check(h>=16);
    return min<T>(n,up(T(h)*x.Z,16));
}
Clip setup(Row &x){
    // diag stands only for the off-diagonal contribution in the second moment.
    T separate=up(x.diag,2);
    x.diag=up(x.diag,x.h==x.g?4:2);
    x.B=small(cone(x.B,x));
    Clip z{};
    z.power=x.D/x.r;
    U Q=1;z.a=0;
    while(Q<z.power){Q*=x.q;z.a++;}
    check(Q==z.power&&z.a>=1&&z.a<28);
    T mask=scale[__builtin_popcount(x.mask)];
    for(int i=0;i<2;i++){
        z.once[i]=mul(T(i?x.B:x.Z)<<23,mask);
        check(z.once[i]<(T(1)<<88));
        U k=1;
        for(int j=1;j<28&&k<(1ull<<41);j++){
            k*=x.q;
            z.cap[i][j]=up(z.once[i],k);
        }
    }
    Counts noise;
    z.main=pairfee(x,x,noise);
    x.diag=separate;  // distinct endpoints can use different widths, even when h=g.
    z.main.a=min(z.main.a,I(z.cap[0][z.a]));
    z.main.d=min(z.main.d,I(z.cap[1][z.a]));
    z.half[0]=root(z.main.a);
    z.half[1]=root(z.main.d);
    return z;
}
Edge tighten(Edge e,const Clip &x,const Clip &y){
    auto c=[&](I v,int s,int t){
        T a=x.cap[s][y.a],b=y.cap[t][x.a];
        check(v>=0&&a&&b);
        return min(v,I(min(a,min(b,T(x.half[s])*y.half[t]))));
    };
    return {c(e.a,0,0),c(e.b,0,1),c(e.c,1,0),c(e.d,1,1)};
}
struct Tilt {
    I ref=0,all=0,upper=0,star=0,moved=0,rebound=0;
    vector<I> r0,r1,h;
    U flips=0,below=0;
    explicit Tilt(int n):r0(n),r1(n),h(n){}
    void diag(int i,bool xi,Edge e){
        I a=xi?e.a:e.d;
        ref+=a;all+=e.d;h[i]+=e.d-a;r0[i]+=a;r1[i]+=e.d;
    }
    void two(int i,int j,bool xi,bool yj,Edge e,bool again){
        I a=xi?(yj?e.a:e.b):(yj?e.c:e.d),b=xi?e.b:e.d,c=yj?e.c:e.d,d=e.d;
        I w=(a+d)-(b+c);
        if(!again){
            ref+=2*a;all+=2*d;
            r0[i]+=max(a,b);r1[i]+=max(c,d);
            r0[j]+=max(a,c);r1[j]+=max(b,d);
            h[i]+=2*(c-a)+max(I(0),w);
            h[j]+=2*(b-a)+max(I(0),w);
        }else if(w>0){
            if(h[i]<h[j])swap(i,j);
            I v=min({w,h[i],-h[j]});
            if(v>0){
                h[i]-=v;h[j]+=v;moved+=v;flips++;
            }
        }else if(w<0){
            I v=min({-2*w,h[i],h[j]});
            if(v>0){
                h[i]-=v;h[j]-=v;moved+=v;rebound+=v;below++;
            }
        }
    }
    void finish(){
        upper=ref;
        for(size_t i=0;i<h.size();i++){
            star+=max(r0[i],r1[i]);upper+=max(h[i],I(0));
        }
    }
    void show()const{
        I final=ref+rebound;
        int plus=0;
        for(I u:h){final+=max(I(0),u);plus+=u>0;}
        check(final==upper-moved);
        check(min(final,star)>=max(all,ref));
        for(I u:{all,ref,star,upper,final,min(final,star)})cout<<','<<dec(u);
        cout<<','<<flips<<','<<below<<','<<plus;
    }
};
void run(vector<Row>& v,bool detail){
    check(!v.empty()&&v.size()<=26000);
    int n=v.size();
    vector<Clip> z;
    vector<Tilt> price(4,Tilt(n));
    Counts cnt{};
    auto report=[&](int i,int j, Edge e){
        if(detail)cout<<"pair,"<<v[i].p<<','<<v[j].p<<','<<dec(e.a)<<','<<dec(e.b)<<','<<dec(e.c)<<','<<dec(e.d)<<'\n';
    };
    for(int i=0;i<n;i++){
        auto c=setup(v[i]);z.push_back(c);report(i,i,c.main);
        for(int t=0;t<4;t++)price[t].diag(i,v[i].on[t],c.main);
    }
    for(int r=0;r<2;r++){
        Counts pass{};
        for(int i=1;i<n;i++)for(int j=0;j<i;j++){
            Edge e=tighten(pairfee(v[i],v[j],pass),z[i],z[j]);
            if(!r)report(i,j,e);
            for(int t=1;t<4;t++)price[t].two(i,j,v[i].on[t],v[j].on[t],e,r);
            if(!r)price[0].two(i,j,false,false,e,false);
        }
        if(!r){
            cnt=pass;
            for(auto &p:price)p.finish();
        }else check(cnt.pairs==pass.pairs&&cnt.uncertain==pass.uncertain);
    }
    cout<<"row,"<<v[0].q<<','<<n<<','<<cnt.pairs<<','<<cnt.uncertain;
    for(auto &p:price)p.show();
    cout<<endl;
    cerr<<v[0].q<<" cumulative CPU "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
int main(int argc,char**argv){
    check(argc==3||argc==4);
    int lo=stoi(argv[1]),hi=stoi(argv[2]);
    for(int i=0;i<=9;i++){
        scale[i]=1;
        for(int j=0;j<10;j++)scale[i]*=(j<=i?4:3);
    }
    unsigned long long p,q,h,g;
    vector<Row> v;
    while(scanf("%llu,%llu,%llu,%llu",&p,&q,&h,&g)==4){
        if(q<U(lo)||q>U(hi))continue;
        if(!v.empty()&&q!=v.back().q){check(q>v.back().q);run(v,argc==4);v.clear();}
        check(v.empty()||p>v.back().p);
        check(10000000<p&&p<(1ull<<41));
        v.emplace_back(p,q,h,g);
    }
    check(!v.empty()&&feof(stdin));
    run(v,argc==4);
}
