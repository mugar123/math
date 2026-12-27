// Comprobación exhaustiva de B-329, independiente del cálculo de precios.
// Entrada por el flujo estándar. g++ -O3 -std=c++17 control.cpp -o control
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>
using namespace std;
using Z=int64_t;
static void check(bool b,const char* s){if(!b)throw runtime_error(s);}
static int readnum(int lo,int hi){
    int x;
    check(bool(cin>>x)&&lo<=x&&x<=hi,"entrada");
    return x;
}
static vector<int> ps(int q,int n) {
    vector<int> v;
    for(int p=q;p<=n;p++){
        bool ok=true;
        for(int d=2;d*d<=p;d++)if(!(p%d))ok=false;
        if(ok)v.push_back(p);
    }
    return v;
}
static int mod(int a,int p){return (a%p+p)%p;}
static int key(int a){
    int u=0;
    for(int p:{13,17,19,23})u=u*p+mod(a,p);
    return u;
}
static Z numRows=0,numCaps=0,numWeights=0;
static void block(int start,int end) {
    constexpr int M=13*17*19*23;
    readnum(start,start);readnum(end,end);
    int h=readnum(1,100000);
    vector<bool> seen(M);
    auto P=ps(29,end);
    Z least=Z(1)<<60;
    for(int i=0;i<h;i++){
        int a=readnum(0,M-1),m=readnum(23,start);
        vector<int> w(m+1,0);
        Z sum=0;
        for(int j=1;j<=m;j++) {
            w[j]=readnum(0,1000000000);sum+=w[j];
            if(w[j])for(int p:{13,17,19,23})check((j-a)%p!=0,"prefijo");
        }
        for(int p:P){
            Z top=0,stated=readnum(0,2000000000);
            for(int r=1;r<=p;r++){
                Z total=0;
                for(int j=r;j<=m;j+=p)total+=w[j];
                top=max(top,total);
            }
            check(top==stated,"cota de clase");
            sum-=top;
        }
        check(sum>0,"precio insuficiente");
        least=min(least,sum);
        // Traslado en los dos sentidos dentro de [1,start].
        for(int l=1;l+m-1<=start;l++){
            seen[key(l-1+a)]=true;
            seen[key(l+m-a)]=true;
        }
        numRows++;numCaps+=P.size();numWeights+=m;
    }
    check(count(seen.begin(),seen.end(),true)==M,"tuplas incompletas");
    cout<<"tramo "<<start<<" "<<end<<" hojas "<<h<<" margen mínimo "<<least<<"\n";
}
static void witnesses(int lo,int hi){
    int t=readnum(1,500),b=lo;
    for(int i=0;i<t;i++){
        int n=readnum(b,4100);
        auto P=ps(11,n);
        check(P.back()==b,"entra otro primo");
        readnum(int(P.size()),int(P.size()));
        vector<bool> hit(n+1,false);
        for(int p:P) {
            int r=readnum(0,p-1);
            for(int x=r?r:p;x<=n;x+=p)hit[x]=true;
        }
        check(find(hit.begin()+1,hit.end(),false)==hit.end(),"hueco");
        b=n+1;
    }
    check(b>hi,"longitud");
    cout<<"testigos "<<t<<" hasta "<<b-1<<"\n";
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    try{
        block(2503,2592);
        block(2593,2632);
        block(2633,2662);
        witnesses(2503,2662);
        cin>>ws;check(cin.eof(),"datos de más");
        cout<<"CONTROL_OK "<<numRows<<" hojas "<<numWeights<<" pesos "<<numCaps<<" máximos\n";
    }catch(const exception& e){cerr<<"VIOLATION: "<<e.what()<<"\n";return 10;}
}
