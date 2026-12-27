// Restricciones lineales e inecuaciones para ganancias F_3.
// Entrada: n, seguido de una tabla latina cuyas permutaciones relativas
// de filas y de columnas sean productos de ciclos de longitud tres.
// Salida: dimensiones, base del núcleo y formas del sistema C F != 0.
// Binario de dos planos por vector sobre F_3. Uso: ./ternarias < tabla.
#include <cstdint>
#include <vector>
#include <iostream>
#include <bit>
#include <stdexcept>
#include <chrono>
#include <ctime>
#include <thread>
#include <algorithm>
#include <array>
using namespace std;
struct Control {
    chrono::steady_clock::time_point inicio=chrono::steady_clock::now();
    double tiempo_cpu=(double)clock()/CLOCKS_PER_SEC;
    void regular(){
        double t=chrono::duration<double>(chrono::steady_clock::now()-inicio).count();
        double cpu=(double)clock()/CLOCKS_PER_SEC-tiempo_cpu;
        if(cpu>0.52*t) this_thread::sleep_for(chrono::duration<double>(cpu/0.52-t));
    }
} control;
using M=uint64_t;
struct Bloque { M u=0,v=0; };
struct Fila {
    vector<Bloque> t;
    explicit Fila(int m=0):t((m+63)/64){}
    int coef(int i)const{
        auto b=t[i>>6];
        M bit=M(1)<<(i&63);
        return (b.u&bit?1:0)+(b.v&bit?2:0);
    }
    void poner(int i,int c){
        M bit=M(1)<<(i&63);
        auto &b=t[i>>6];
        b.u=(b.u&~bit)|(c==1?bit:0);
        b.v=(b.v&~bit)|(c==2?bit:0);
    }
    void sumar(int i,int c){if(i>=0)poner(i,(coef(i)+c)%3);}
    void negar(){for(auto &b:t)swap(b.u,b.v);}
    template<bool negativo>
    void acumular(const Fila& f,int inicio){
        for(int i=inicio>>6;i<(int)t.size();++i){
            M a=t[i].u,b=t[i].v;
            M c=negativo?f.t[i].v:f.t[i].u,d=negativo?f.t[i].u:f.t[i].v;
            t[i].u=(a&~(c|d))|(c&~(a|b))|(b&d);
            t[i].v=(b&~(c|d))|(d&~(a|b))|(a&c);
        }
    }
    void quitar(const Fila& f,int i){
        int c=coef(i);
        if(c==1)acumular<true>(f,i);
        if(c==2)acumular<false>(f,i);
    }
    int siguiente(int ini)const{
        for(int a=ini>>6;a<(int)t.size();++a){
            M v=t[a].u|t[a].v;
            if(a==(ini>>6))v&=(~M(0))<<(ini&63);
            if(v)return 64*a+countr_zero(v);
        }
        return -1;
    }
};
struct Eliminacion {
    int m,r=0;
    vector<Fila> piv;
    explicit Eliminacion(int m):m(m),piv(m){}
    void insertar(Fila f){
        for(int i=f.siguiente(0);i>=0;i=f.siguiente(i+1)){
            if(piv[i].t.empty()){
                if(f.coef(i)==2)f.negar();
                piv[i]=move(f);++r;return;
            }
            f.quitar(piv[i],i);
        }
    }
    vector<int> reducir(){
        vector<int>L;
        for(int i=0;i<m;++i){
            if(piv[i].t.empty())L.push_back(i);
            else for(int j=0;j<i;++j)if(!piv[j].t.empty())piv[j].quitar(piv[i],i);
        }
        return L;
    }
};
int main(){
    int n;if(!(cin>>n)||n<3||n>126||n%3)return 1;
    int m=(n-1)*(n-1);
    auto indice=[&](int i,int x){return (!i||!x)?-1:(i-1)*(n-1)+x-1;};
    vector<vector<int>> L(n,vector<int>(n)),T=L;
    for(int i=0;i<n;++i)for(int j=0;j<n;++j){
        int x;if(!(cin>>x)||x<0||x>=n)return 2;
        T[j][i]=L[i][j]=x;
    }
    Eliminacion eq(m);
    vector<array<int,4>> no;
    for(int q=0;q<2;++q){
        auto &A=q?T:L;
        auto ind=[&](int i,int j){return q?indice(j,i):indice(i,j);};
        for(int j=0;j<n;++j){
            vector<int>inv(n,-1);
            for(int x=0;x<n;++x){
                if(inv[A[j][x]]!=-1)return 3;
                inv[A[j][x]]=x;
            }
            for(int i=0;i<j;++i)for(int x=0;x<n;++x){
                int y=inv[A[i][x]],z=inv[A[i][y]];
                if(x==y||x!=inv[A[i][z]])return 4;
                if(x>y||x>z)continue;
                Fila f(m);
                for(int u:{x,y,z}){
                    f.sumar(ind(i,u),1);
                    f.sumar(ind(j,u),2);
                }
                eq.insertar(move(f));
                if(!q)no.push_back({ind(i,x),ind(j,y),ind(i,y),ind(j,x)});
            }
            control.regular();
        }
    }
    vector<int>libres=eq.reducir();
    int k=(int)libres.size();
    vector<string> G(m,string(k,'0'));
    for(int i=0;i<k;++i){
        G[libres[i]][i]='1';
        for(int j=0;j<m;++j)if(!eq.piv[j].t.empty())
            G[j][i]=char('0'+(3-eq.piv[j].coef(libres[i]))%3);
    }
    // Alfabeto reducido para inecuaciones. Una fila por diferencia.
    vector<string> C;
    for(auto a:no){
        string cadena(k,'0');
        for(int j=0;j<k;++j){
            int s=0;
            for(int i=0;i<4;++i)if(a[i]!=-1)
                s+=(i<2?1:2)*(G[a[i]][j]-'0');
            cadena[j]=char('0'+(s%3));
        }
        auto p=cadena.find_first_not_of('0');
        if(p!=string::npos && cadena[p]=='2')
            for(auto& c:cadena)if(c!='0')c=(c=='1'?'2':'1');
        C.push_back(move(cadena));
    }
    sort(C.begin(),C.end()); C.erase(unique(C.begin(),C.end()),C.end());
    cout<<n<<" "<<m<<" "<<k<<" "<<C.size()<<"\n";
    for(auto& s:G)cout<<s<<"\n";
    for(auto& s:C)cout<<s<<"\n";
    control.regular();
}
