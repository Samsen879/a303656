// Here: see "bash code/qjoin.sh 4608 11" (stdin from qjoin.py).
#include <iostream>
#include <cassert>
#include <cstdint>
#include <vector>
using namespace std;
using U=uint64_t;
int main(){
    int n,m,W;assert(cin>>n>>m>>W);
    assert(W==255&&n>0&&n<=4096&&m>=1&&m<=n);
    vector<vector<U>> costs(n,vector<U>(W/2+1));
    vector<int> a(n),s(m),t(m),k(n);
    for(int j=0;j<m;j++){
        assert(cin>>s[j]>>t[j]);assert(1<=s[j]&&s[j]<t[j]&&t[j]<=8192);
        if(j)assert(t[j-1]==s[j]);
    }
    for(int i=0;i<n;i++){
        assert(cin>>a[i]>>k[i]);
        int j=k[i];
        assert(0<=j&&j<m&&s[j]<=a[i]&&a[i]+2<=t[j]);
        if(i)assert(a[i-1]+2==a[i]);
        for(auto& v:costs[i])assert(cin>>v);
    }
    vector<vector<U>> M(m,vector<U>(m));
    for(int i=0;i<n;i++){
        int b=a[i]+2;
        for(int j=0;j<m;j++){
            U& y=M[k[i]][j];
            if(k[i]==j)continue;
            for(int w=1;w<=W;w+=2){
                // Open interval s_j w/b < w' < t_j w/a.
                int l=s[j]*w/b,h=(t[j]*w-1)/a[i];
                if((h+1)/2<=(l+1)/2){
                    U v=costs[i][w/2];y+=v;assert(y>=v);
                }
            }
        }
    }
    for(auto& r:M){
        for(size_t j=0;j<r.size();j++)cout<<(j?" ":"")<<r[j];
        cout<<'\n';
    }
}
