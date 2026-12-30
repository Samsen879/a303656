// Here after CENSUS: bash code/fieldrows.sh 38 | python3 -I -B -S code/fieldrows.py
#include <sstream>
#define TRIM_VIEW
#include "censusmerge.cpp"
int main(int argc,char**argv){
    chk(argc>2&&compact(1)==Z);
    int j=stoi(argv[1]); chk(j>=38&&j<=42);
    const U X=1ull<<j;
    vector<Source> src(argc-2);vector<Entry> notes;
    using Item=tuple<U,U,size_t>;
    priority_queue<Item,vector<Item>,greater<Item>> todo;
    U count=0,labels=0,terms=0,hits=0,kept=0;
    auto next=[&](size_t i){auto& s=src[i];if(s.next())todo.emplace(s.x,s.y,i);};
    ostringstream msg;
    for(size_t i=0;i<src.size();i++){
        auto& s=src[i];s.open(argv[i+2],j,notes,false,msg);
        if(i)chk(s.first==src[i-1].last);
        labels+=s.labels;terms+=s.terms;
        next(i);
    }
    chk(src[0].first==X>>31&&src.back().last==X>>30);
    cout<<"window "<<j<<" "<<labels<<" "<<terms<<"\n";
    while(!todo.empty()){
        U u=get<0>(todo.top()),v=get<1>(todo.top()),n=0;
        do{
            auto i=get<2>(todo.top());todo.pop();auto& s=src[i];
            chk(u==s.x&&v==s.y&&n+s.cnt>n);
            n+=s.cnt;next(i);
        }while(!todo.empty()&&get<0>(todo.top())==u&&get<1>(todo.top())==v);
        count++;hits+=n;
        chk(u<X&&v<X&&critical::rare(B(u)*v,X/2)&&B(u/gcd(u,v))*v<X);
        // At the diagonal use c^6>X. Off it, P>sqrt(X/2) and min>=3 suffice to dump.
        U P0=1ull<<((j-1)/2);
        if(u==v ? critical::big(u,j) : min(u,v)>=3&&B(u)*v>P0){
            kept++;
            cout<<u<<" "<<v<<" "<<n<<" "<<totient(u/gcd(u,v)*v)<<"\n";
        }
    }
    chk(hits==terms);
    cout<<"done "<<count<<" "<<kept<<"\n";
}
