// Here: bash code/chordnorm.sh | cmp - code/receipts/chordnorm.txt
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using I=__int128_t;
using Row=array<int,4>;
using Six=array<int,6>;
const int nmax=51;
void verify(bool b){if(!b)throw logic_error("chordnorm");}
string dec(I a){
    if(!a)return "0";
    verify(a>0);
    string w;
    while(a){w.push_back(char('0'+a%10));a/=10;}
    reverse(w.begin(),w.end());return w;
}
struct Order {
    int s;
    vector<int> units,ram;
    I maximum=0,clean=0;
    map<I,int> values;
    int count=0,nonzero=0;
    explicit Order(int v):s(v),ram(v){
        for(int u=1;u<s;u++)if(gcd(s,u)==1)units.push_back(u);
        verify(s<=nmax&&units.size()<=46);
        // Sum over primitive roots by subtracting all proper divisors.
        for(int a=0;a<s;a++){
            int d[nmax+1]={};
            for(int m=1;m<=s;m++)if(s%m==0){
                d[m]=(a%m==0?m:0);
                for(int h=1;h<m;h++)if(m%h==0)d[m]-=d[h];
            }
            ram[a]=d[s];
        }
    }
    I norm(const Row& r)const{
        auto [a,b,c,d]=r;
        I w[2][nmax]={};
        int f=0;w[f][0]=1;
        for(int u:units){
            Six j={(a+d)*u%s,b*u%s,c*u%s,(b+c)*u%s,a*u%s,d*u%s};
            I *x=w[f],*y=w[1-f];
            for(int h=0;h<s;h++){
                y[h]=x[j[0]]+x[j[1]]+x[j[2]]-x[j[3]]-x[j[4]]-x[j[5]];
                for(auto& k:j)if(++k==s)k=0;
            }
            // The exponent shift here is -u. The set of all -u is the same.
            f=1-f;
        }
        I v=0;
        for(int h=0;h<s;h++)v+=w[f][h]*ram[h];
        verify(v>0&&v%int(units.size())==0);
        return v/int(units.size());
    }
    void enumerate(){
        // Take the least simultaneous unit translate. The minimum first entry
        // must divide s. Weights are phi(s) per representative.
        for(int a=1;a<s;a++)if(s%a==0){
            vector<int> stab;
            for(int u:units)if(a*u%s==a)stab.push_back(u);
            for(int b=1;b<s;b++)if(a!=b)
            for(int c=1;c<s;c++)if(a!=c)
            for(int d=1;d<s;d++)if(b!=d&&c!=d&&(a+d-b-c)%s){
                if(gcd(gcd(gcd(a,b),gcd(c,d)),s)!=1)continue;
                Row r{a,b,c,d};bool first=true;
                for(int u:stab)if(Row{a,u*b%s,u*c%s,u*d%s}<r){first=false;break;}
                if(!first)continue;
                count++;
                I v=norm(r);
                maximum=max(maximum,v);
                for(int h=3;h<=s;h+=2)if(s%h==0)while(v%h==0)v/=h;
                if(v>1)nonzero++;
                clean=max(clean,v);
                values[v]++;
            }
        }
        cout<<"order "<<s<<' '<<units.size()<<' '<<count<<' '<<nonzero<<' '
            <<dec(maximum)<<' '<<dec(clean)<<' '<<values.size()<<'\n';
        for(auto [v,k]:values)cout<<"norm "<<s<<' '<<dec(v)<<' '<<k<<'\n';
        cout.flush();
    }
};
int main(){
    for(int s=3;s<=nmax;s+=2)Order(s).enumerate();
}
