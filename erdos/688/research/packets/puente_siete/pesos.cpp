// Erdős 688, B-316. Certificados de que hace falta una coincidencia triple.
// Adaptación del ajuste de pesos de B-306 y las ventanas de B-307.
// El verificador autónomo no llama a este programa.
#include <algorithm>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;

bool primo(int p) {
    for (int j = 2; j*j <= p; ++j) if (p % j == 0) return false;
    return p >= 2;
}

struct Ventana {
    int b, r, centro, medio, ancho;
};

// Ventana de longitud m = b - ancho, desplazable de 0 a ancho.
// La fase es centro - 1001 * medio / 2 en cada primo del prefijo.
const Ventana ejemplos[] = {
    {907,936,908,0,20}, {907,936,929,0,20}, {907,936,950,0,20},
    {907,936,971,0,30}, {907,936,908,1,46},
    {937,952,938,0,15}, {937,952,954,0,15}, {937,952,970,0,15},
    {937,952,986,0,15}, {937,952,938,1,31},
    {953,970,954,0,15}, {953,970,970,0,15}, {953,970,986,0,15},
    {953,970,954,1,23},
    {971,982,972,0,9}, {971,982,982,0,9}, {971,982,992,0,9},
    {971,982,972,1,14},
    {983,990,984,0,8}, {983,990,993,0,8}, {983,990,984,1,8},
    {991,996,992,0,9}, {991,996,992,1,4},
    {997,1000,998,0,3}, {997,1000,998,1,1}
};

struct Busqueda {
    static constexpr int S = 32768;
    using Fila = vector<int>;
    int m;
    Fila ocupado;
    // Un vector por primo, empezando en 29. En cada uno, las clases
    // con al menos dos sitios que sobrevivieron al prefijo.
    vector<vector<Fila>> opciones;

    explicit Busqueda(Ventana v) : m(v.b - v.ancho), ocupado(m+1, 0) {
        for (int p = 7; p <= v.r; ++p) if (primo(p)) {
            if (p <= 23) {
                for (int x = 1; x <= m; ++x)
                    if ((2*(x-v.centro)+1001*v.medio) % p == 0) ocupado[x] = 1;
            } else {
                vector<Fila> clases;
                for (int a = 1; a+p <= m && a <= p; ++a) {
                    Fila sitios;
                    for (int x = a; x <= m; x += p)
                        if (!ocupado[x]) sitios.push_back(x);
                    if (sitios.size() >= 2) clases.push_back(move(sitios));
                }
                opciones.push_back(move(clases));
            }
        }
    }

    // Con a29 = -1 el primo 29 queda libre. Se pide margen positivo,
    // mayorando también por S el posible aporte de un sitio aislado.
    Fila resolver(int a29) const {
        Fila w(m+1), aciertos(m+1), libres;
        for (int x = 1; x <= m; ++x) if (!ocupado[x] && x % 29 != a29) {
            libres.push_back(x);
            w[x] = S*(20+min({360,x,m+1-x}))/380;
        }
        for (int t = 0; t < 1000; ++t) {
            fill(aciertos.begin(), aciertos.end(), 0);
            int margen = 0;
            for (int j = a29 >= 0; j < int(opciones.size()); ++j) {
                const auto& clases = opciones[j];
                int mayor = S, indice = -1;
                for (int i = 0; i < int(clases.size()); ++i) {
                    int suma = 0;
                    for (int x : clases[i]) suma += w[x];
                    if (suma > mayor) mayor = suma, indice = i;
                }
                margen -= mayor;
                if (indice >= 0)
                    for (int x : clases[indice]) ++aciertos[x];
            }
            for (int x : libres) margen += w[x];
            if (margen > 0) return w;
            int paso = S*3/(110+2*t);
            for (int x : libres) w[x] = clamp(w[x]+paso*(1-aciertos[x]), 0, S);
        }
        return {};
    }
};

int main() {
    cout << "[\n";
    bool primera = true;
    for (const auto& v : ejemplos) {
        Busqueda busqueda(v);
        auto raiz = busqueda.resolver(-1);
        int ramas = raiz.empty() ? 29 : 1;
        if (!primera) cout << ",\n";
        primera = false;
        cout << "[" << v.b << "," << v.r << "," << v.centro << ","
             << v.medio << "," << busqueda.m << ",[";
        for (int i = 0; i < ramas; ++i) {
            auto w = ramas == 1 ? raiz : busqueda.resolver(i);
            if (w.empty()) throw runtime_error("Rama sin resolver");
            cout << (i ? ",\n[" : "\n[");
            for (int x = 1; x <= busqueda.m; ++x) cout << (x > 1 ? "," : "") << w[x];
            cout << "]";
        }
        cout << "]]";
    }
    cout << "\n]\n";
}
