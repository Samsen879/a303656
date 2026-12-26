// Here: g++ -O3 -std=c++17 code/uncut.cpp -lgmpxx -lgmp -o .work/uncut && .work/uncut 150000
#define MODEL_LIBRARY 1
#include "model.cpp"


int main(int argc,char** argv){
    int count=stoi(argv[1]);
    vector<int> cuts={18,22,26,30,36,44,54,65,80,100,120,150,180,210,240};
    int Q=10000000;vector<bool> comp(Q+1);vector<I> ps;
    for(int p=3;p<=Q;p+=2)if(!comp[p]){
        ps.push_back(p);if(p<=Q/p)for(int i=p*p;i<=Q;i+=2*p)comp[i]=true;
    }
    gen.seed(314159); cout<<setprecision(6);
    for(int k=1;k<=7;k++){
        Dist F(k,true,ps);Draw x;vector<array<long double,11>> fee(cuts.size());
        for(int it=0;it<count;it++){
            x.sample(F);
            double s=0,t=0,d=0,common=1;
            for(auto &e:x.loc){
                double u=log(e.l);s+=e.e[0]*u;t+=e.e[1]*u;
                if(!e.top&&min(e.e[0],e.e[1])){
                    d+=min(e.e[0],e.e[1])*u;
                    common*=1+min(e.e[0],e.e[1])*(1-2./(e.l+1));
                }
            }
            if(k==1&&it==0)cout<<"k cut cost high high1 angle primal bounds mean centered low_high sqrt_weight cross\n";
            double q=log(x.loc[0].l),g=min(s,t);
            double w=F.tops.back()/count*exp(-(s+t)*F.power);
            for(unsigned l=0;l<cuts.size()&&cuts[l]<g;l++){
                fee[l][0]+=w;
                fee[l][1]+=w*(2*d+q>g/2);
                fee[l][2]+=w*(d+q>g/2);
                fee[l][3]+=w*exp(-d)*common;
                fee[l][4]+=w*4/(s*t);
                fee[l][5]+=w*max(exp(-d)*common,min(1.,exp(d+q-g/2)));
                fee[l][6]+=w*exp(-d);
                fee[l][7]+=w*exp(d-.5*(s+t));
                fee[l][8]+=w*exp(-abs(d-.5*(s+t))*.5);
                fee[l][9]+=w*min(2*exp(d-.5*(s+t)),exp(-d));
                fee[l][10]+=w*exp(-.5*s);
            }
        }
        for(unsigned l=0;l<cuts.size();l++){
            cout<<k<<" "<<cuts[l];for(auto a:fee[l])cout<<" "<<a;cout<<"\n";
        }
    }
}
