// Busca un emparejamiento compatible cuyas sumas sean todas distintas.
// Grupos Z/n y (Z/2)^d, este último con n=2^d.
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <random>
#include <thread>
#include <vector>
using namespace std;
using mask_t = uint64_t;
struct Busqueda {
    int n = 0, k = 0;
    bool binario = false;
    int suma[64][64]{}, resta[64][64]{};
    mask_t valido[64][64]{};
    int a[64]{};
    mask_t soporte = 0;
    uint64_t visitas=0, sistemas=0, limite=500000;
    mt19937_64 aleatorio;
    chrono::steady_clock::time_point inicio;
    double tiempo_cpu=0;
    void regular() {
        double cpu=(double)clock()/CLOCKS_PER_SEC-tiempo_cpu;
        auto t=chrono::duration<double>(chrono::steady_clock::now()-inicio).count();
        if(cpu>0.52*t) this_thread::sleep_for(chrono::duration<double>(cpu/0.52-t));
    }
    void preparar(uint64_t seed){
        aleatorio.seed(seed);
        inicio=chrono::steady_clock::now();
        tiempo_cpu=(double)clock()/CLOCKS_PER_SEC;
        for(int i=0;i<n;++i)for(int j=0;j<n;++j){
            suma[i][j]=binario?(i^j):((i+j)%n);
            resta[i][j]=binario?(i^j):((i-j+n)%n);
        }
    }
    static mask_t una(int x){return 1ULL<<x;}
    mask_t desplazar(mask_t m,int d)const{
        if(!d)return m;
        if(!binario)return ((m<<d)|(m>>(n-d)))& (una(n)-1);
        mask_t res=0;
        for(;m;m&=m-1)res|=una(countr_zero(m)^d);
        return res;
    }
    bool continuar(mask_t libres, const array<mask_t,64>& dominios) {
        ++visitas;
        if((visitas&16383ULL)==0)regular();
        if(visitas>limite)return false;
        if(!libres)return true;
        int s=-1,menor=n+1;
        for(mask_t b=libres;b;b&=b-1){
            int t=countr_zero(b),c=popcount(dominios[t]);
            if(c<menor){menor=c;s=t;}
        }
        if(!menor)return false;
        libres ^= una(s);
        for(mask_t opciones=dominios[s];opciones;opciones&=opciones-1){
            int h=countr_zero(opciones);
            if(popcount(libres)==k-2 && h>resta[s][h]) continue;
            a[s]=h;
            array<mask_t,64> d;
            bool bien=true;
            for(mask_t b=libres;b;b&=b-1){
                int t=countr_zero(b);
                d[t]=dominios[t]&desplazar(valido[s][t],h);
                if(!d[t]){bien=false;break;}
            }
            if(bien && continuar(libres,d)) return true;
            if(visitas>limite)return false;
        }
        return false;
    }
    bool intentar(mask_t S) {
        if(++sistemas%2048==0)regular();
        soporte=S;
        array<mask_t,64> dominios{};
        for(mask_t b=S;b;b&=b-1){
            int s=countr_zero(b);
            for(mask_t c=S;c;c&=c-1) {
                int t=countr_zero(c);
                mask_t v=0;
                for(int d=0;d<n;++d)
                    if(!(S&una(suma[s][d])) || !(S&una(resta[t][d]))) v|=una(d);
                valido[s][t]=v;
            }
        }
        for(mask_t c=S;c;c&=c-1){
            int t=countr_zero(c);
            dominios[t]=valido[0][t];
        }
        a[0]=0;
        return continuar(S^1ULL,dominios);
    }
    bool canonico(mask_t S)const {
        if(binario)return true;
        for(int d=1;d<n;++d){
            if(gcd(d,n)!=1)continue;
            mask_t W=0;
            for(mask_t c=S;c;c&=c-1) W|=una((countr_zero(c)*d)%n);
            for(mask_t c=W;c;c&=c-1){
                int t=countr_zero(c);
                if(desplazar(W,resta[0][t])<S)return false;
            }
        }
        return true;
    }
    bool elegir(mask_t S,int minimo,int faltan){
        if(!faltan) return canonico(S) && intentar(S);
        for(int t=minimo;t<=n-faltan;++t) {
            if(elegir(S|una(t),t+1,faltan-1))return true;
            if(visitas>limite)return false;
        }
        return false;
    }
    bool buscar(int ensayos) {
        if(!ensayos) return elegir(1,1,k-1);
        vector<int> v(n-1);iota(v.begin(),v.end(),1);
        for(int j=0;j<ensayos && visitas<=limite;++j){
            shuffle(v.begin(),v.end(),aleatorio);
            mask_t S=1;
            for(int t=0;t<k-1;++t)S|=una(v[t]);
            if(intentar(S))return true;
        }
        return false;
    }
    void imprimir(bool ok,int ensayos)const{
        cout<<(binario?"xor":"z")<<" "<<n<<" "<<k<<" "<<sistemas<<" "<<visitas<<" ";
        if(!ok){cout<<((ensayos||visitas>limite)?"inconcluso":"imposible")<<"\n";return;}
        cout<<"testigo";
        for(mask_t b=soporte;b;b&=b-1){
            int s=countr_zero(b);
            cout<<" "<<s<<":"<<a[s];
        }
        cout<<"\n";
    }
};
int main(int argc,char**argv){
    if(argc!=7){cerr<<"uso: transversales z|xor n k ensayos semilla visitas\n";return 1;}
    Busqueda c;
    c.binario=string(argv[1])=="xor";c.n=stoi(argv[2]);c.k=stoi(argv[3]);
    if(c.n<2||c.n>63||c.k<1||c.k>c.n||(c.binario&&!has_single_bit((unsigned)c.n)))return 2;
    int ensayos=stoi(argv[4]);c.limite=stoull(argv[6]);c.preparar(stoull(argv[5]));
    bool ok=c.buscar(ensayos);
    c.imprimir(ok,ensayos);
    c.regular();
}
