// Replay from here: TMPDIR="$PWD/.work" bash code/siftreal_tail.sh 9973
#define BRIDGESIFT_LIBRARY
#include "bridgesift.cpp"
// The terminal formula is BRIDGESIFT (3979). Only the common length
// threshold is changed. The higher threshold decreases with q.
int cutoff(int q){
    return q<=503?468:q<=4001?460:452;
}
template<bool up> void evaluate(int code,const vector<int>& ends,const vector<int>& ps,bool coupled){
    int h=code?abs(code):1;
    const bool joint=h>100;
    const int r=joint?3:R;
    check(up==(code>=0));
    const bool needT=joint||!up;
    const int last=cutoff(C)-length(C,427);
    Table<up> X(r,h,last),A(R,1,last);
    array<Z,nb> totals{},upperDD{};
    Z full=0,totalDD=0;
    // Only the negative columns need this error account.
    U upperMass=S,errV=0;
    constexpr U errF=U(1)<<24;
    for(int p:ps){
        int b=length(p,427);
        if(p<=C){
            X.small(p,b);if(needT)A.small(p,b);
            if(!up&&coupled){
                U f=p<=31?4:2,d=p<=31?3:1;
                upperMass=add(upperMass,divround<true>(
                    B(upperMass)*f*(d*(p+1)-f),d*d*p*p));
            }
            if(p==C){
                X.cumulative();
                if(!up&&coupled){
                    U w=0;
                    for(int i=0;i<X.H;i++)w=add(w,X.W[i]);
                    check(upperMass>=w);
                    errV=upperMass-w;
                }
            }
            continue;
        }
        int n=cutoff(p)-b;
        X.big(p,b,n,true);if(needT)A.big(p,b,n,false);
        B sum=0,same=0;
        if(!up&&coupled){
            errV=add(errV,add(divround<true>(2*B(errV),p-1),3*X.H));
            U hi=add(errF,*max_element(X.T.begin(),X.T.begin()+X.H));
            same=B(errV)*fit((B(hi)*hi+S-1)>>K);
        }
        V row(r);
        for(int i=0;i<=n;i++){
            int j=n-i;
            U *x=X.ptr(X.W,j),*y=i?X.ptr(X.W,j+1):nullptr,*d=X.ptr(X.T,i);
            if(needT){
                U *a=A.ptr(A.T,i);
                if(joint){
                    fill(row.begin(),row.end(),0);
                    for(int t=0;t<R;t++)row[t%3]=max(row[t%3],a[t]);
                }else copy(a,a+R,row.begin());
            }
            for(int a=0;a<X.H;a++){
                int t=X.next[a];U w=x[a];
                if(i){check(w>=y[a]);w-=y[a];}
                U f=d[t],g=needT?row[t%r]:f;
                U z=fit((B(f)*g+(up?S-1:0))>>K);
                check(!__builtin_add_overflow(sum,B(w)*z,&sum));
                if(!up&&coupled){
                    U hi=add(f,errF);
                    U y=fit((B(hi)*hi+S-1)>>K);
                    check(!__builtin_add_overflow(same,B(w)*y,&same));
                }
            }
        }
        int k=lower_bound(ends.begin(),ends.end(),p)-ends.begin();check(k<int(ends.size()));
        Z den=Z(p)*p,num=wide(sum)<<32;
        Z paid=up?Z((num+den-1)/den):Z(num/den);
        totals[k]+=paid;full+=paid;
        if(!up&&coupled){
            Z charge=((wide(same)<<32)+den-1)/den;
            upperDD[k]+=charge;totalDD+=charge;
        }
    }
    cout<<code;for(int k=0;k<int(ends.size());k++)cout<<','<<totals[k];
    cout<<','<<full<<endl;
    if(!up&&coupled){
        cout<<-code;for(int k=0;k<int(ends.size());k++)cout<<','<<upperDD[k];
        cout<<','<<totalDD<<endl;
    }
}
int main(int argc,char**argv){
    check(argc==2||argc==3);
    bool coupled=argc==2||string(argv[2])!="separate";
    int P=stoi(argv[1]);
    check(P<=9973&&binary_search(begin(bands),end(bands),P));
    vector<bool> blocked(P+1);vector<int> ps;
    for(int p=3;p<=P;p+=2)if(!blocked[p]){
        ps.push_back(p);for(int t=3*p;t<=P;t+=2*p)blocked[t]=true;
    }
    vector<int> ends;
    for(int t:bands)if(t<=P)ends.push_back(t);
    if(argc==3&&coupled){
        // Optional extra cut within a band, without changing either profile.
        int b=stoi(argv[2]);
        check(241<b&&b<P&&binary_search(ps.begin(),ps.end(),b));
        check(!binary_search(ends.begin(),ends.end(),b));
        ends.insert(lower_bound(ends.begin(),ends.end(),b),b);
    }
    check(ends.size()<=nb);
    cout<<"code";for(int t:ends)cout<<','<<t;cout<<",sum"<<endl;
    vector<int> columns{0};
    for(int p:{11,13,17,19,23}){
        columns.push_back(-p);if(!coupled)columns.push_back(p);
        for(int t:{11,13,17,19,23})if(p<t)columns.push_back(p*t);
    }
    check(ps.size()<=1228);
    for(int c:columns){
        if(c<0)evaluate<false>(c,ends,ps,coupled);else evaluate<true>(c,ends,ps,coupled);
        cerr<<"column "<<c<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
    }
}
