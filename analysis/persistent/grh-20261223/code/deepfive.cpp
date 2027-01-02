// From this directory: bash code/deepfive.sh
#include <iostream>
#include <numeric>
#include <algorithm>
#include <array>
#include <vector>
#include <map>
#include <set>
#include <cassert>
#include <ctime>
using namespace std;
using I=long long;
constexpr I S=195312500; // 4 * 5^11
constexpr int B=81;
using Vec=array<I,272>;
using Pt=pair<int,int>;
I up(I n,I d){assert(n>=0 && d>0);return n/d+(n%d!=0);}
struct Grid{
    int p,h,g,a,b;
    vector<int> X,Y;
    // a,b are orders on the 3-part. For an old prime with a,b|81,
    // values of the 5-fibre at a fixed point of the 3-part.
    vector<I> pos,zero;
    vector<vector<int>> supp;
    Grid(int p,int h,int g):p(p),h(h),g(g),a(1),b(1){
        while(h/a%3==0)a*=3;
        while(g/b%3==0)b*=3;
        if(p>36451)return;
        X.resize(h);Y.resize(g);
        I x=3,y=1;
        for(int& k:X){k=x;x=x*9%p;}
        for(int& k:Y){k=y;y=y*25%p;}
        assert(x==3 && y==1);
        if(a>B || b>B)return;
        I V=I(h/a)*(g/b);
        assert(S%V==0);
        vector<int> hist(p);
        for(int i=0;i<a;i++)for(int j=0;j<b;j++){
            fill(hist.begin(),hist.end(),0);
            for(int l=i;l<h;l+=a)for(int t=j;t<g;t+=b)
                ++hist[(X[l]+Y[t])%p];
            assert(accumulate(hist.begin(),hist.end(),I(0))==V);
            I z=hist[0]*(S/V);
            assert(!z || z*max(h/a,g/b)==S);
            pos.push_back(*max_element(hist.begin()+1,hist.end())*(S/V));zero.push_back(z);
            if(p==31||p==271){
                assert(V==5);
                auto& col=supp.emplace_back();
                for(int r=0;r<p;r++)if(hist[r]){assert(hist[r]==1);col.push_back(r);}
            }
        }
    }
    int id(int i,int j)const{return (i%a)*b+j%b;}
    // Conditional average on a 3-cell. 'nz' restricts targets to nonzero.
    I cost(int m,const vector<Pt>& c,bool nz)const{
        assert(a%m==0&&b%m==0&&int(c.size())==m/3);
        vector<int> hist(p);
        for(auto [i,j]:c)for(int l=i;l<h;l+=m)for(int t=j;t<g;t+=m)
            ++hist[(X[l]+Y[t])%p];
        I V=I(h/m)*(g/m)*c.size();
        assert(accumulate(hist.begin(),hist.end(),I(0))==V);
        return up(S*(*max_element(hist.begin()+nz,hist.end())),V);
    }
};
map<int,Grid> H;
const array<int,7> opt{151,751,811,2251,4051,11251,33751};
// Lower bounds on 1-R evaluated before the unmodelled nonnegative remainder.
struct Slack{I a,b;};
Slack pay(I x,I d){
    assert(0<=d && d<=x && d<=S/5 && x<2*S);
    I u=max(d/4,S/4-x+d);
    I v=x<=S/4 ? S-up((S-d)*(3*S),4*(S-x)):d*S/(4*x);
    assert(0<=u && u<=v && v<=S/4);
    return {u,v};
}
struct Cell{
    Vec best; array<int,272> mask;
    set<int> covered;
    I extra,r8,r4;
    void calc(int m,const vector<Pt>& c){
        r8=H.at(811).cost(m,c,true);
        r4=H.at(4051).cost(m,c,true);
        extra=0;
        for(auto& [p,g]:H){
            if(p==21871||p==36451)extra+=g.cost(m,c,false);
            if(p>36451)extra+=min(up(S*m,max(g.h,g.g)),up(S,max(g.h/g.a,g.g/g.b)));
        }
        auto& q=H.at(31);auto& e=H.at(271);
        for(auto [i,j]:c)for(int z:q.supp[q.id(i,j)])covered.insert(z);
        assert(covered.size()==5);
        best.fill(S);
        int count=B*B/(3*m);
        for(int s=0;s<128;s++){
            // Use the exact average of an adverse histogram for 811 and 4051.
            I add=extra+(!(s&4)?r8:0)+(!(s&16)?r4:0);
            I base=0,full=0;
            Vec lo{},hi{};
            int n=0;
            for(auto [l,t]:c)for(int i=l;i<B;i+=m)for(int j=t;j<B;j+=m){
                I x=0,d=0;
                for(int p:{11,251}){
                    auto& g=H.at(p);
                    assert(!g.zero[g.id(i,j)]);
                    x+=g.pos[g.id(i,j)];
                }
                for(int k=0;k<7;k++){
                    auto& g=H.at(opt[k]);
                    int v=g.id(i,j);
                    if(s>>k&1){
                        x+=g.zero[v];d=max(d,g.zero[v]);
                    }else if(k!=2&&k!=4)x+=g.pos[v];
                }
                auto C=pay(x,d),D=pay(x+S/5,d),E=pay(x+S/5,S/5);
                base+=C.a;full+=C.b;++n;
                for(int z:e.supp[e.id(i,j)]){
                    lo[z]+=(z?D:E).a-C.a;hi[z]+=(z?D:E).b-C.b;
                }
            }
            assert(n==count);
            for(int z=0;z<=271;z++){
                I v=max({I(0),(base+lo[z])/n-add,(full+hi[z])/n-up(4*add,3)});
                if(v<best[z]){best[z]=v;mask[z]=s;}
            }
        }
    }
};
int main(){
    int p,h,g;string a;
    while(cin>>a&&a=="old"){
        cin>>p>>h>>g;H.emplace(p,Grid(p,h,g));
    }
    assert(H.size()==20);
    cout<<"unit "<<S<<'\n';
    for(int m:{3,9,27,81}){
        array<I,3> worst{S,S,S};
        for(int k=0;k<m+m/3;k++){
            array<vector<Pt>,3> points;
            for(int u=0;u<m;u++){
                int x=k<m?u:3*(k-m)*u;
                int y=k<m?k*u:u;
                points[u%3].push_back({(x-1+m)*((m+1)/2)%m,y*((m+1)/2)%m});
            }
            array<Cell,3> C;
            for(int i=0;i<3;i++)C[i].calc(m,points[i]);
            cout<<"dir "<<m<<' '<<k;
            for(int r=0;r<3;r++)cout<<' '<<C[r].extra<<' '<<C[r].r8<<' '<<C[r].r4;
            for(int j=0;j<3;j++){
                I mn=S;int u=-1,v=-1;
                for(int z=0;z<=31;z++){
                    int ct=0;
                    for(auto& x:C)ct+=x.covered.count(z);
                    if(ct==3){assert(z==0);continue;}
                    for(int w=0;w<=271;w++){
                        array<I,3> d{};
                        for(int r=0;r<3;r++)if(!C[r].covered.count(z))d[r]=C[r].best[w];
                        sort(d.begin(),d.end(),greater<I>());
                        I x=accumulate(d.begin(),d.begin()+j+1,I(0));
                        if(x<mn){mn=x;u=z;v=w;}
                    }
                }
                assert(u>=0 && v>=0);
                cout<<' '<<mn<<' '<<u<<' '<<v;
                for(auto& x:C)cout<<' '<<x.best[v]<<' '<<x.mask[v];
                worst[j]=min(worst[j],mn);
            }
            cout<<'\n';
        }
        cout<<"min "<<m<<' '<<worst[0]<<' '<<worst[1]<<' '<<worst[2]<<endl;
        cerr<<m<<" CPU "<<clock()/1.e6<<'\n';
    }
}
