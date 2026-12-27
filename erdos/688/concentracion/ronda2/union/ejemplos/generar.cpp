// Generador opcional de los certificados finitos de OneEighth.
// Los resultados se pueden comprobar con verificar.py sin compilar este archivo.
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <vector>

using Palabra = std::uint64_t;

class UnionParcial {
    int longitud;
    std::vector<Palabra> bits;
    int cardinal = 0;

    // Un bit por entero, con índice m-1. Al final hay una palabra de relleno.
    Palabra leer(int desde) const {
        int indice = desde / 64;
        int salto = desde % 64;
        if (salto == 0) return bits[indice];
        return (bits[indice] >> salto) | (bits[indice+1] << (64-salto));
    }

public:
    explicit UnionParcial(int n) : longitud(n), bits((n + 63) / 64 + 1) {}

    void insertar(int indice) {
        Palabra mascara = Palabra{1} << (indice % 64);
        Palabra &palabra = bits[indice / 64];
        if ((palabra & mascara) == 0) {
            palabra |= mascara;
            ++cardinal;
        }
    }

    int tamano() const { return cardinal; }

    // Para el siguiente primo elegimos la primera clase de coste mínimo.
    // Primero probamos las clases cortas, después las largas. En cada grupo
    // se recorre el representante positivo en orden creciente.
    int elegir(int q) const {
        int k = longitud / q;
        int resto = longitud % q;
        int mejor = k+2;
        int elegido = -1;
        for (bool corta : {true, false}) {
            int inicio = corta ? resto : 0;
            int fin = corta ? q : resto;
            int t = k + (corta ? 0 : 1);
            int ancho = 32 - __builtin_clz(static_cast<unsigned>(t));
            for (int r = inicio; r < fin; r += 64) {
                Palabra candidatos = fin-r >= 64 ? ~Palabra{0} : (Palabra{1} << (fin-r))-1;
                if (mejor == 1) {
                    for (int j=0; j<t && candidatos; ++j) candidatos &= leer(r+j*q);
                    if (candidatos) return r + __builtin_ctzll(candidatos);
                    continue;
                }
                // Los 64 contadores se suman en paralelo. La palabra
                // cuenta[z] contiene el bit z de cada candidato.
                Palabra cuenta[32] = {};
                for (int j=0; j<t; ++j) {
                    Palabra v = leer(r+j*q);
                    for (int z=0; v; ++z) {
                        Palabra previo = cuenta[z];
                        cuenta[z] ^= v;
                        v &= previo;
                    }
                }
                int ya_cubiertos = 0;
                for (int z=ancho-1; z>=0; --z) {
                    if (candidatos & cuenta[z]) {
                        candidatos &= cuenta[z];
                        ya_cubiertos |= 1 << z;
                    }
                }
                if (t-ya_cubiertos < mejor) {
                    mejor = t-ya_cubiertos;
                    elegido = r + __builtin_ctzll(candidatos);
                    if (mejor == 0) return elegido;
                }
            }
        }
        if (elegido < 0) throw std::logic_error("Falta elegir una clase");
        return elegido;
    }
};

int main(int argc, char **argv) {
    if (argc != 5) {
        std::cerr << "Uso: generar L inferior superior salida.txt\n";
        return 2;
    }
    int L = std::stoi(argv[1]);
    int inferior = std::stoi(argv[2]);
    int superior = std::stoi(argv[3]);
    if (inferior < 2 || inferior >= superior || superior > L || L > (1<<27)) return 2;
    std::vector<bool> primo(L+1, true);
    for (int i=2; i*i<=L; ++i) {
        if (primo[i]) for (int j=i*i; j<=L; j+=i) primo[j] = false;
    }
    UnionParcial u(L);
    std::ofstream salida(argv[4]);
    if (!salida) return 2;
    int total = 0;
    for (int q=inferior+1; q<=superior; ++q) {
        if (!primo[q]) continue;
        int r = u.elegir(q);
        ++total;
        for (int i=r; i<L; i+=q) u.insertar(i);
        salida << (r+1)%q << '\n';
    }
    salida.close();
    if (!salida) return 2;
    std::cout << "L=" << L << " primos=" << total << " unión=" << u.tamano() << '\n';
}
