// Replay from here: TMPDIR="$PWD/.work" bash code/siftcost_edge.sh
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
#include <fstream>
#include <map>
#include <sstream>

namespace edge {
constexpr int N=4*427,mod=15015,var=42,out=96;
using Rows=map<int,V>;

// Add the positive powers at p<=241 to W. For the active price,
// e and 3e with (3,e)=1 are both represented by the 3e row.
Rows small(bool active){
    Rows res;
    res[1].assign(N+1,0);res[1][0]=S;
    for(int p=3;p<=C;p+=2){
        bool ok=true;
        for(int s=3;s*s<=p;s+=2)if(p%s==0)ok=false;
        if(!ok)continue;
        int b=length(p,427);
        U c=p<=31?4:2,d=p<=31?3:1;
        U l=c*(p*d-c),r=c*d*(p-1),den=p*p*d*d;
        if(active&&p==3)l=c*d*p;
        Rows next;
        for(auto& [g,x]:res){
            V y(N+1),z(N+1);
            U tail=0;
            for(int j=b;j<N;j++)y[j]=divround<true>(add(x[j-b],y[j-b]),p);
            for(int j=N-b;j<=N;j++)tail=add(tail,add(x[j],y[j]));
            y[N]=divround<true>(tail,p-1);
            for(int j=0;j<=N;j++){
                int i=min(j+b,N);
                z[i]=add(z[i],divround<true>(B(l)*x[j]+B(r)*y[j],den));
            }
            if(mod%p==0){
                check(mod%(g*p)==0&&!next.count(g*p));
                next[g*p]=move(z);
                if(!active||p!=3)next[g]=move(x);
            }else{
                for(int j=0;j<=N;j++)x[j]=add(x[j],z[j]);
                next[g]=move(x);
            }
        }
        res=move(next);
    }
    return res;
}

Rows input(){
    Rows res;
    ifstream in("code/receipts/siftcost.csv");
    check(in.good());
    string line;
    while(getline(in,line)){
        replace(line.begin(),line.end(),',',' ');
        istringstream ss(line);
        int g;check(bool(ss>>g)&&g>0&&mod%g==0&&!res.count(g));
        V x(N+1);
        for(int j=0;j<=N-length(C,427);j++){
            check(bool(ss>>x[j]));
            if(j)check(x[j]<=x[j-1]);
        }
        U last;check(!(ss>>last));
        res[g]=move(x);
    }
    check(res.size()==32);
    return res;
}

void mass(V& x,int b,U s){
    for(int i=b;i<N;i++)x[i]=add(x[i],divround<true>(B(s)*x[i-b],S));
    U sum=0;
    for(int i=N-b;i<N;i++)sum=add(sum,x[i]);
    x[N]=divround<true>(B(x[N])*S+B(s)*sum,S-s);
}
void endpoint(V& x,int b,U s){
    x[0]=divround<true>(B(x[0])*S,S-s);
    for(int i=1;i<=N-b;i++){
        x[i]=add(x[i],divround<true>(B(s)*x[max(0,i-b)],S));
        check(x[i]<=x[i-1]);
    }
}
struct Profile{int a,h,t;};
constexpr Profile cases[]={
    {27,96,235},{28,100,235},{33,120,235},{36,140,235},
    {36,160,235},{40,160,235},{32,160,300},{36,160,300},
    {40,160,300},{120,88,300},{120,111,300},{120,160,300},
    {120,40,300}
};
constexpr int nc=sizeof(cases)/sizeof(cases[0]);
constexpr U shrink=U(1)<<(2*K-var);

void put(B& a,U b,U c){
    check(!__builtin_add_overflow(a,B(b)*c,&a));
}
int mainprice(){
    Rows z=input(),all=small(false),act=small(true);
    check(all.size()==32&&act.size()==16);
    vector<int> ps;
    int pmax=1<<24;
    vector<bool> composite(pmax);
    for(int p=3;p<pmax;p+=2)if(!composite[p]){
        if(p>C)ps.push_back(p);
        for(int i=3*p;i<pmax;i+=2*p)composite[i]=true;
    }
    array<array<Z,4>,nc> totals{};
    int j=0,blocks=0;
    while(j<int(ps.size())){
        int q=ps[j],b=length(q,427),lo=q,hi=pmax;
        Z limit=Z(1)<<(40*b);
        // The right endpoint is outside the list. Only a prime < hi
        // can be accepted. Compute lo as the last possible integer.
        while(hi-lo>1){
            int mid=(lo+hi)/2;
            Z v;mpz_ui_pow_ui(v.get_mpz_t(),mid,427);
            if(v<=limit)lo=mid;
            else hi=mid;
        }
        U s=0;B w=0;
        while(j<int(ps.size())&&ps[j]<=lo){
            U p=ps[j++];
            s=add(s,divround<true>(2*S,p));
            check(!__builtin_add_overflow(w,((B(1)<<out)+p*p-1)/(p*p),&w));
        }
        check(0<s&&s<S);
        int L[nc];
        for(int r=0;r<nc;r++){
            const auto [a,h,t]=cases[r];
            L[r]=b>=t?427:min((a*(b-1))/4+1,(h*427+39)/40);
            check(L[r]>=427&&L[r]<=N);
        }
        B block[nc][4]={};
        for(auto& [g,x]:z){
            endpoint(x,b,s);
            V& y=all.at(g);mass(y,b,s);
            V *u=g%3?nullptr:&act.at(g);
            if(u)mass(*u,b,s);
            for(int i=0;i<=N;i++){
                U a=x[max(0,427-b-i)],rep=divround<true>(x[max(0,427-2*b-i)],q);
                U ya=u?(*u)[i]:0;
                for(int r=0;r<nc;r++){
                    U c=min(a,add(x[max(0,L[r]-b-i)],rep));
                    U d=divround<true>(B(c)*c,shrink);
                    U e=divround<true>(B(c)*add(a,a-c),shrink);
                    put(block[r][0],y[i],d);put(block[r][1],y[i],e);
                    put(block[r][2],ya,d);put(block[r][3],ya,e);
                }
            }
        }
        for(int r=0;r<nc;r++)for(int i=0;i<4;i++)
            totals[r][i]+=wide(w)*wide(block[r][i]);
        blocks++;
    }
    check(blocks==172&&j==1077818);
    cout<<"groups "<<blocks<<" primes "<<j<<" bits "<<K+var+out<<'\n';
    Z scale=Z(1)<<(K+var+out);
    for(int r=0;r<nc;r++){
        const auto [a,h,t]=cases[r];
        cout<<"row "<<a<<' '<<h<<' '<<t;
        for(auto& v:totals[r])cout<<' '<<(v*1000000000000000000UL+scale-1)/scale;
        cout<<'\n';
    }
    return 0;
}
}
int main(){return edge::mainprice();}
