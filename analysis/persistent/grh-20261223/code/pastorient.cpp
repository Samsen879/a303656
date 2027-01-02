// From here: bash code/past.sh
#define BRIDGE_DIRECTION_ONLY
#include "orient.cpp"
// Input from past check, sorted by q, fully validated independently by past.py.
int main(){
    init();orient::Worker w(65536);
    vector<Entry> rows;
    U count=0;
    auto flush=[&]{
        if(rows.empty())return;
        U q=rows.front().q;
        w.stat=orient::Totals{};
        w.group(rows);
        w.stat.print(int(q));
        count+=rows.size();
        rows.clear();
    };
    unsigned long long p,q,h,g;
    while(scanf("%llu,%llu,%llu,%llu",&p,&q,&h,&g)==4){
        chk(h&&g&&(p/2)%h==0&&(p/2)%g==0&&p<=10000000);
        if(!rows.empty()&&rows.front().q!=q){chk(q>rows.front().q);flush();}
        rows.push_back({q,p,(p/2)/h,(p/2)/g});
    }
    chk(feof(stdin));flush();
    chk(count==330252);
}
