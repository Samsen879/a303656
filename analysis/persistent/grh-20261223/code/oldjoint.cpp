// From here: bash code/oldjoint.sh
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <cstdint>
#include <cassert>
using namespace std;
constexpr int countp=6,win=81*27,den=19683*243;
struct Fibre{
    int p,h,g,scale,zero;
    vector<vector<int>> cells;
    vector<int> full,base,cur;
    Fibre(int p,int h,int g):p(p),h(h),g(g),scale(den/(h*g)),zero(0),cells(win),full(p){
        assert(den%(h*g)==0&&(win%(h*g)==0||(h*g)%win==0));
    }
    void init(int c){
        vector<int> X(h),Y(g);
        int x=c>=2?3:1,y=c%2?5:1;
        for(int i=0;i<h;i++){X[i]=x;x=9*x%p;assert((x==X[0])==(i==h-1));}
        for(int j=0;j<g;j++){Y[j]=y;y=25*y%p;assert((y==Y[0])==(j==g-1));}
        for(int i=0;i<max(h,81);i++)for(int j=0;j<max(g,27);j++){
            int t=(X[i%h]+Y[j%g])%p;
            cells[(i%81)*27+j%27].push_back(t);if(i<h&&j<g)full[t]++;
        }
        zero=scale*full[0];assert(!zero||zero==den/h);
        for(auto& q:cells)assert(int(q.size())==max(1,h*g/win));
    }
    bool okay(int target,int d)const{
        return d&&zero==d?target==0:target||(!zero||zero<=d);
    }
    int best(int d)const{
        if(d&&zero==d)return cur[0];
        return *max_element(cur.begin()+(zero>d),cur.end());
    }
};
int main(){
    ios::sync_with_stdio(false);
    for(int c=1;c<=3;c++){
        array<Fibre,countp> V={Fibre(7,3,3),Fibre(19,9,9),Fibre(163,81,27),
            Fibre(487,243,27),Fibre(1459,729,243),Fibre(39367,19683,243)};
        vector<int> D;
        for(auto& v:V){
            v.init(c);
            if(v.zero)D.push_back(v.zero);
            cout<<"sizes "<<c<<" "<<v.p<<" "<<v.full[0]<<" "<<*max_element(v.full.begin()+1,v.full.end())<<" "<<v.scale<<"\n";
        }
        D.push_back(0);
        assert(is_sorted(D.rbegin(),D.rend()));
        vector<array<int,6>> answer(D.size());
        vector<int> check(D.size()),triple(D.size());
        array<vector<int>,163> marked;
        for(int t=0;t<win;t++)marked[V[2].cells[t][0]].push_back(t);
        for(int a=0;a<7;a++)for(int b=0;b<19;b++){
            vector<int> choices;
            for(int i=0;i<int(D.size());i++)if(V[0].okay(a,D[i])&&V[1].okay(b,D[i]))choices.push_back(i);
            if(choices.empty())continue;
            array<bool,win> occupied{};
            for(int k=3;k<countp;k++)V[k].base=V[k].full;
            int first=0;
            for(int t=0;t<win;t++)if(V[0].cells[t][0]==a||V[1].cells[t][0]==b){
                occupied[t]=true;first+=den/win;
                for(int k=3;k<countp;k++)for(int x:V[k].cells[t])V[k].base[x]--;
            }
            for(int z=0;z<163;z++){
                for(int k=3;k<countp;k++)V[k].cur=V[k].base;
                int fixed=first;
                for(int t:marked[z])if(!occupied[t]){
                    fixed+=den/win;
                    for(int k=3;k<countp;k++)for(int x:V[k].cells[t])V[k].cur[x]--;
                }
                for(int i:choices)if(V[2].okay(z,D[i])){
                    int s=fixed;check[i]++;
                    for(int k=3;k<countp;k++)s+=V[k].scale*V[k].best(D[i]);
                    assert(s<=den);
                    auto& v=answer[i];
                    if(s>v[0])v={s,a,b,z,fixed,first};
                    triple[i]=max(triple[i],fixed);
                }
            }
        }
        for(int i=0;i<int(D.size());i++){
            cout<<"joint "<<c<<" "<<D[i]<<" "<<check[i]<<" "<<triple[i];
            for(int v:answer[i])cout<<" "<<v;
            cout<<"\n";
        }
    }
}
