// Here: bash code/offset.sh 45 3 38
// The lower and upper grid coordinates may be coalesced after all later
// primes give the same threshold test. For these tables only the upper end is needed.
vector<pair<int,int>> offset_list;
int intercept(int p){
    if(p<101)return 0;
    auto it=upper_bound(offset_list.begin(),offset_list.end(),pair{p,1});
    check(it!=offset_list.begin());
    return prev(it)->second;
}
void read_intercepts(ifstream& f){
    int i,b;
    for(int j=0;j<128;j++){
        f>>i>>b;check(bool(f)&&j==i&&0<=b&&b<=cap);
    }
    string s;f>>s;check(s=="intercept");
    for(auto [p,v]:rates){
        f>>i>>b;check(bool(f)&&p==i&&b>=-380000&&b<=0);
        int high=b+v*cap+1000*bonus(p);
        check(high<=(tiny?750000:p<10007?650000:672000));
        offset_list.push_back({i,b});
    }
}
F sq_f(const F& v){return v*v;}
U allowance(const Group& g,int label,int m,int i,int j,const F& y,
            const F& w,const F& half,const F& inter){
    if(g.count<2||m==M||g.lo<101)return 0;
    auto tau=scaled_mass(m);
    F lo=w*tau/g.lo,hi=w*tau/g.hi;
    // c1,c2,c3 are signed coefficients of the two single records and the union.
    F base=frac(bonus(g.lo),1000)*F((label<vertices?5:-11),5)+F(intercept(g.lo))/1000000;
    F extra=frac(rate(g.lo)*cap,1000000);
    F c1=base,c2=base,c3=base;
    int col=label%vertices;
    if(col==2)c1+=extra;
    if(col==1||col==2)c2+=extra;
    if(col)c3+=extra;
    F t=half*half;
    auto r=[&](F a)->F{return min(t,sq_f(a));};
    auto up=[&](F c,F z)->F{return c*r((c>=0?lo:hi)*z);};
    F dc=0;
    if(!i&&!j)dc=up(c3,1)-(2*c3-c1-c2)*r(hi/2);
    else if(!i||!j)dc=up(!i?c1:c2,F(1,2));
    F d=min(r(hi*y),inter)-dc;
    F drift=frac(T,g.sum)*g.count-g.lo;
    if(d<=0||drift<=0)return 0;
    return lower((1-frac(g.sum,T))*drift*d/(w*tau),S);
}
