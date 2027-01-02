// Here: TMPDIR="$PWD/.work" g++ -O3 -std=c++17 code/partialhit.cpp -o .work/partialhit && .work/partialhit | cmp - code/receipts/partialhit.txt
// Direct counts for the target in powerpartial.py. No prime table or input file.
#include <iostream>
#include <cassert>
#include <algorithm>
#include <numeric>
#include <vector>
#include <cstdint>
using namespace std;
constexpr unsigned p=14112071;
vector<unsigned> axis(unsigned a,unsigned c){
    vector<unsigned> h;
    unsigned x=c;
    do{
        h.push_back(x);
        x=x*a%p;
        assert(h.size()<p);
    }while(x!=c);
    return h;
}
int main(){
    for(unsigned i=2;i*i<=p;i++)assert(p%i);
    assert(p%4==3 && p==2*5*449*449*7+1);
    for(unsigned c=0;c<4;c++){
        auto h=axis(9,c/2?3:1),g=axis(25,c%2?5:1);
        assert(h.size()==449 && g.size()==1411207);
        sort(g.begin(),g.end());
        vector<uint16_t> cnt(p);
        for(auto x:h)for(auto y:g){
            unsigned z=x+y;
            ++cnt[z>=p?z-p:z];
        }
        const uint64_t a=uint64_t(h.size())*g.size();
        assert(accumulate(cnt.begin(),cnt.end(),uint64_t(0))==a);
        auto it=max_element(cnt.begin()+1,cnt.end());
        assert(*it<=449 && cnt[0]<=449);
        cout<<c<<' '<<a<<' '<<cnt[0]<<' '<<*it<<' '<<(it-cnt.begin())<<' '<<count(cnt.begin()+1,cnt.end(),*it)<<endl;
    }
}
