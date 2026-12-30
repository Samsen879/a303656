// Replay from here: TMPDIR="$PWD/.work" bash code/siftcross_block.sh
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
#include <map>

namespace xc{
constexpr int n=427,mod=15015,lim=1<<24,wbits=72,sq=42;
using Rows=map<int,V>;
int cap;
vector<int> low;
struct Entry{
    int b,p;
    U s=0,normal=0,w=0;
    B same=0,private_rate=0;
};
vector<Entry> groups;

void init(){
    cap=n-length(C,n);
    vector<bool> comp(lim);
    int hi=C,count=0;
    for(int p=3;p<lim;p+=2)if(!comp[p]){
        for(int j=3*p;j<lim;j+=2*p)comp[j]=true;
        if(p<=C){low.push_back(p);continue;}
        count++;
        if(p>hi){
            int b=length(p,n),l=p,r=lim;
            Z top=Z(1)<<(40*b);
            while(r-l>1){
                int m=(l+r)/2;
                Z x;mpz_ui_pow_ui(x.get_mpz_t(),m,n);
                if(x<=top)l=m;
                else r=m;
            }
            hi=l;
            groups.push_back({b,p,0,S,0});
        }
        auto& g=groups.back();
        U wt=divround<true>(B(1)<<wbits,U(p)*p);
        check(!__builtin_add_overflow(g.same,B(wt)*g.s,&g.same));
        check(!__builtin_add_overflow(g.private_rate,B(wt)*add(g.s,divround<true>(S,p)),&g.private_rate));
        g.s=add(g.s,divround<true>(2*S,p));
        g.normal=add(g.normal,divround<true>(2*B(g.normal),p-1));
        g.w=add(g.w,wt);
    }
    check(count==1077818&&groups.size()==172);
    for(auto& g:groups){
        g.same=divround<true>(g.same,g.s);
        g.private_rate=divround<true>(g.private_rate,g.s);
        check(g.same<=g.private_rate&&g.private_rate<=g.w);
    }
}

Rows small(int level){
    Rows res;res[1]=V(cap+1);res[1][0]=S;
    for(int p:low){
        if(p>level)break;
        int b=length(p,n);
        U c=p<=31?4:2,d=p<=31?3:1;
        U l=c*(p*d-c),r=c*d*(p-1),den=p*p*d*d;
        if(p==3)l=c*d*p;
        Rows next;
        for(auto& [g,x]:res){
            V y(cap+1),z(cap+1);
            U tail=0;
            for(int j=b;j<cap;j++)y[j]=divround<true>(add(x[j-b],y[j-b]),p);
            for(int j=cap-b;j<=cap;j++)tail=add(tail,add(x[j],y[j]));
            y[cap]=divround<true>(tail,p-1);
            for(int j=0;j<=cap;j++){
                int i=min(j+b,cap);
                z[i]=add(z[i],divround<true>(B(l)*x[j]+B(r)*y[j],den));
            }
            if(mod%p==0){
                check(mod%(g*p)==0&&!next.count(g*p));
                next[g*p]=move(z);
                if(p!=3)next[g]=move(x);
            }else{
                for(int j=0;j<=cap;j++)x[j]=add(x[j],z[j]);
                next[g]=move(x);
            }
        }
        res=move(next);
    }
    return res;
}


V common(V& d,int b,U s,bool cut){
    check(2*s<S);
    V x=d;
    for(int j=b;j<cap;j++)d[j]=add(d[j],divround<true>(B(s)*d[j-b],S));
    U w=0;
    for(int j=cap-b;j<cap;j++)w=add(w,d[j]);
    d[cap]=divround<true>(B(S)*d[cap]+B(s)*w,S-s);
    V h(cap+1);
    for(int j=b;j<cap;j++)h[j]=divround<true>(B(s)*(d[j-b]+2*B(h[j-b])),S);
    w=d[cap];
    for(int j=cap-b;j<cap;j++)w=add(add(w,d[j]),add(h[j],h[j]));
    h[cap]=divround<true>(B(s)*w,S-2*s);
    U tail=0;
    for(int j=cap-b;j<=cap;j++)tail=add(tail,x[j]);
    for(int j=0;j<=cap;j++){
        U a=j<b?0:(j==cap?tail:x[j-b]);
        d[j]=divround<true>((B(d[j])+x[j])*S+B(s)*a,2*S);
        h[j]=divround<true>(B(h[j])*S+B(s)*a,2*S);
        if(!cut)d[j]=add(d[j],h[j]);
    }
    return h;
}

void endpoint(V& row,int b,U s,bool halve=true){
    V x=row;
    row[0]=divround<true>(B(S)*row[0],S-s);
    for(int j=1;j<=cap;j++)row[j]=add(row[j],divround<true>(B(s)*row[max(0,j-b)],S));
    if(halve)for(int j=0;j<=cap;j++)
        row[j]=divround<true>((B(row[j])+x[j])*S+B(s)*x[max(0,j-b)],2*S);
}
B cost(const Rows& y,const Rows& h,int b){
    B sum=0;
    for(auto& [k,v]:y){
        const V& row=h.at(k);
        for(int j=0;j<=cap;j++)if(row[j]){
            U a=v[max(0,n-b-j)];
            U z=divround<true>(B(a)*a,U(1)<<(2*K-sq));
            check(!__builtin_add_overflow(sum,B(z)*row[j],&sum));
        }
    }
    return sum;
}
void run(int level,Rows base){
    Rows x=small(C);
    for(auto& [g,v]:x)check(base.count(g));
    U norm=S;
    Z costall=0,inner=0;
    for(int l=0;l<int(groups.size());l++){
        const auto& g=groups[l];
        Rows h;
        for(auto& [k,v]:x)h[k]=common(v,g.b,g.s,g.b<=level);
        if(g.b<=level){
            for(auto& [_,v]:base)endpoint(v,g.b,g.s);
            continue;
        }
        norm=divround<true>(B(norm)*g.normal,S);
        Rows y=base;
        for(int t=l;t<int(groups.size());t++){
            const auto& r=groups[t];
            Z a=wide(cost(y,h,r.b));
            Z full,in;
            if(t==l){
                auto z=y;
                for(auto& [_,v]:z)endpoint(v,r.b,divround<true>(S,r.p),false);
                full=wide(cost(z,h,r.b))*U(r.same);
                in=a*U(r.same);
            }else{
                for(auto& [_,v]:y)endpoint(v,r.b,r.s);
                Z b=wide(cost(y,h,r.b));
                check(b>=a);
                full=a*r.w+(b-a)*U(r.private_rate);
                in=a*r.w+(b-a)*U(r.same);
            }
            costall+=full*norm;
            if(r.b<235)inner+=in*norm;
        }
    }
    Z den=Z(1)<<(2*K+sq+wbits),unit("1000000000000000000");
    cout<<"block "<<level<<' '<<costall<<' '<<inner<<' '
        <<(costall*unit+den-1)/den<<' '<<(inner*unit+den-1)/den<<endl;
}
int work(){
    init();
    Table<true> tab(mod,1,cap);
    for(int p:low)tab.small(p,length(p,n));
    Rows base;
    for(int a=0;a<mod;a++)if(a%3==0){
        V& v=base.try_emplace(gcd(a,mod),cap+1).first->second;
        for(int i=0;i<=cap;i++)v[i]=max(v[i],tab.T[i*mod+a]);
    }
    check(base.size()==16);
    cout<<"bits "<<2*K+sq+wbits<<" groups "<<groups.size()<<" cap "<<cap<<endl;
    for(int b:{85,107,129,150,171,193,214,225,234,243})run(b,base);
    return 0;
}
}
int main(){return xc::work();}
