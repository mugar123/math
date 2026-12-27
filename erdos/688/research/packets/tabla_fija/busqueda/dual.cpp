// Programa para encontrar pesos testigo, por separado del verificador exacto.
#include <algorithm>
#include <array>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <cstdlib>
using namespace std;
using V=vector<double>;
using I=vector<int>;
using Clock=chrono::steady_clock;
I primes(int a,int b){
 I ps;
 for(int p=a;p<=b;p++) {
   bool pr=p>=2;
   for(int f=2;f*f<=p;++f)if(p%f==0){pr=false;break;}
   if(pr)ps.push_back(p);
 }
 return ps;
}
struct Smooth {
 int n, m;
 I current,freeP,front,pin,terms;
 V vals;
 Smooth(int n0,int m0,const I& fixedP, int a):n(n0),m(m0),freeP(primes(fixedP.back()+1,n)),vals(n+1){
  for(int x=1;x<=m;x++){
   bool ok=true;
   for(auto p:fixedP)if((x-a)%p==0)ok=false;
   if(ok) current.push_back(x);
  }
  I pos(m+1,-1);
  for(unsigned j=0;j<current.size();j++)pos[current[j]]=int(j);
  for(auto p:freeP){
   front.push_back((int)pin.size());
   for(int r=1;r<=min(p,m-p);r++){
    int i=terms.size();
    for(int x=r;x<=m;x+=p)if(pos[x]>=0)terms.push_back(pos[x]);
    if(int(terms.size())-i>=2)pin.push_back(i);else terms.resize(i);
   }
  }
  pin.push_back(int(terms.size()));
  front.push_back(int(pin.size()-1));
 }
 double evaluate(const V& w,double mu,V& grad,double& truegap){
  fill(grad.begin(),grad.end(),-1.);
  double value=-accumulate(w.begin(),w.end(),0.);
  truegap=-value;
  for(unsigned pi=0;pi<freeP.size();pi++){
   int cnt=0,l=front[pi],r=front[pi+1];
   double hi=1;
   for(int h=l;h<r;++h){
    double t=0;
    for(int j=pin[h];j<pin[h+1];j++)t+=w[terms[j]];
    vals[h-l]=t;hi=max(hi,t);
   }
   truegap-=hi;
   double lo=hi-mu;
   vals[r-l]=1;
   double sum=0;
   for(int h=0;h<=r-l;h++) if(vals[h]>lo)++cnt,sum+=vals[h]-lo;
   double level=lo+(sum-mu)/cnt;
   for(;;){
    double u=0;
    int k=0;
    for(int h=0;h<=r-l;h++) if(vals[h]>level)++k,u+=vals[h]-level;
    if(k>=cnt || k==0)break;
    level+=(u-mu)/k;cnt=k;
   }
   double sq=0;
   for(int h=l;h<=r;++h){
    double f=(vals[h-l]-level)/mu;
    if(f<=0)continue;
    sq+=f*f;
    if(h<r)for(int j=pin[h];j<pin[h+1];j++)grad[terms[j]]+=f;
   }
   value+=level+mu*sq/2;
  }
  return value;
 }
 double solve(int steps,int verbose,double target,V& result){
  int nu=current.size();
  V x(nu),y(nu),z(nu),g(nu),best(nu);
  double opt=-1e9;
  for(int i=0;i<nu;i++)x[i]=min(1.0,2.7*min(current[i],m+1-current[i])/m);
  y=x;double lips=45.,mu=0.65;
  for(int pass=0;pass<14;pass++){
   double old=0.,gap=0.;
   y=x;
   int t=0;
   int kmax=steps+pass*steps/3;
   for(int k=0;k<kmax;k++){
    double f=evaluate(y,mu,g,gap);
    if(gap>opt){best=y;opt=gap;}
    if(t>0 && f>old+1.e-10){
     lips=min(480.,lips*1.35);y=x;t=0;continue;
    }
    if(t>0 && ((t&7)==0))lips=max(5.,lips*0.91);
    double alpha=double(t)/(t+3);
    for(int i=0;i<nu;i++){
     z[i]=clamp(y[i]-(mu/lips)*g[i],0.,1.);
     y[i]=clamp(z[i]+alpha*(z[i]-x[i]),0.,1.);
    }
    x.swap(z);
    old=f+mu*0.000005;
    ++t;
    if(opt>target){result=best;return opt;}
   }
   if(verbose)cerr<<pass<<" mu="<<mu<<" L="<<lips<<" opt="<<opt<<" current="<<gap<<" f="<<old<<endl;
   if(pass>=2 && old>mu*0.01 && gap<-0.5 && verbose<2)break;
   mu*=0.45;
   if(opt>0.0001 && pass>=9)break;
  }
  result=best;return opt;
 }
};
int main(){
 int n,m,end,a,steps;double target;
 while(cin>>n>>m>>end>>a>>steps>>target){
  if(m<end||m>n||end<7||a<0||m<10||n>2500||steps<=0)return 2;
  Smooth s(n,m,primes(7,end),a);
  V w;double val=s.solve(steps,0,target,w);
  cout<<val;
  if(val>0){
   I res(m);
   for(size_t j=0;j<w.size();j++)res[s.current[j]-1]=int(round(w[j]*100000000));
   for(auto v:res)cout<<" "<<v;
  }
  cout<<endl;
 }
 return 0;
}
