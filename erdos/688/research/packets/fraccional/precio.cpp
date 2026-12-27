#include <algorithm>
#include <cmath>
#include <vector>
using namespace std;
extern "C" int price(int N,int L,int U,const double *f,const double *g,int *out,int mode){
 int z=0;
 for(int k=L;k<U;k++){
    vector<pair<double,pair<int,int>>> best;
    auto scan=[&](int d,int b){
       if(k+d>U)return;
       double cost=g[k+d]-g[k];
       int a0=max(0,-b),a1=min(k,k+d-b);
       if(a1<a0)return;
       vector<double> scores(a1-a0+1,-cost);
       for(int j=0;j*k+a0<N;j++){
           int x=j*k,y=j*(k+d)+b;
           if(x==y)return;
           double q=0.5*d/(y-x);
           for(int a=a0;a<=a1;a++) scores[a-a0]+=q*(f[min(N,y+a)]-f[min(N,x+a)]);
       }
       auto it=max_element(scores.begin(),scores.end());
       if(*it>1e-8)best.push_back({*it/d,{d*100000+b,int(it-scores.begin())+a0}});
    };
    scan(1,1);scan(1,4);scan(1,13);
    for(int r=1;r<=min(k,N/k+1);r+=2)scan(2,-r);
    if(mode){
       for(int d:{3,4,5,7,11,17,29}){
           scan(d,1);scan(d,-1);
           for(int r=1;r<=min(N/k,k*2/d);r++)scan(d,-(d*r+1)/2+(r%2==0?1:0));
       }
       for(int b:{2,3,7,25,51})scan(1,b);
    }
    if(mode==2){
       for(int d:{3,4,5,6,7,8,9,10,11,13,15,19}){
           for(int r=1;r<=min(k,(N/k+1)*d/2);r++)
               if(r%d && (k<500 || r<d)) scan(d,-r);
           for(int b:{2,3,5,7}) if(k<500) scan(d,b);
       }
    }
    sort(best.rbegin(),best.rend());
    for(int t=0;t<min(2,int(best.size()));t++){
        auto [db,a]=best[t].second;
        int d=(db+50000)/100000;
        for(int x:{k,d,a,db-100000*d})out[z++]=x;
    }
 }
 return z/4;
}
