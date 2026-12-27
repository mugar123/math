# El detector digital del modelo de ternas en filas enteras

Sea $q$ un primo grande, $L=q^{12}$ y $i=\sum_{j=1}^{12}i_j q^{j-1}$, con $0\le i<L$ y $0\le i_j<q$. Considérese sobre las cifras en $\mathbb F_q$ la fase
$$
 \Phi(i)=c i_1 i_8 + F(i_3,\ldots,i_{12})+\ell(i_1,\ldots,i_{12}),\tag{1}
$$
con $c\ne0$, $F$ cualquier cuadrática y $\ell$ afín. Dados cualesquiera residuos $b_r$ y frecuencias reales $\alpha_r$, se cumple
$$
 \boxed{\quad L^{-1}\sum_{q^{6.99}\le r\le q^7}
 \left|\sum_{\substack{0\le i<L\\ i\equiv b_r\bmod r}}
 e_q(\Phi(i))e(\alpha_r i)\right|\ll q^{-1/60}.\quad}\tag{2}
$$
Se suma sobre **todos** los enteros $r$, por lo que también vale para subfamilias de primos. Las constantes son uniformes en (1). Una misma $\Phi$ sirve para todos los $r$ dentro de una fila, y se puede elegir de nuevo en otra fila.

## 1. Relación con el contramodelo

En [campoTernas §1](campoTernas.md), con la matriz alternante por bloques, el detector de la fila $(t,u)$ es
$$
 Z-V\cdot AW
 = Z-V_1 W_2+V_2 W_1-V_3 W_4+V_4 W_3
 -(V_5+tW_5)W_6+(u_6/t)W_5 .
$$
Se toman $i_1=V_1$, $i_8=W_2$, $i_2=W_5$, y en las nueve cifras restantes se colocan $Z,V_2,W_1,V_3,W_4,V_4,W_3,V_5+tW_5,W_6$. Es una parametrización biyectiva de la fila por $[0,L)$ y tiene la forma (1). El detector es cero en todos los encuentros y su carácter tiene media cero, por la cifra libre $Z$. En la versión reparada se conserva la enumeración de los sitios que permanecen y se completan arbitrariamente las plazas retiradas. Entonces los encuentros nuevos por fila tienen masa $O(1/q)$ frente a $1-O(1/q)$ para los iniciales, con normalización por $L$.

En enteros, sobre una fila enumerada en orden por progresión aritmética, las intersecciones con otras clases de módulos primos distintos $r$ tienen exactamente la forma de (2). Si $\sum_r1/r$ en la subfamilia es de orden uno, su masa de contactos también lo es y (2) impide que casi todos satisfagan esa condición digital. Se excluye incluso una fracción fija concentrada en $\Phi=0$, por ortogonalidad al aplicar (2) a $a\Phi$ para $1\le a<q$ con $\alpha_r=0$. No se excluyen biyecciones arbitrarias de la fila, ni se afirma que la redundancia pequeña implique la existencia de un detector digital.

## 2. Diferencias y llevadas

Escribimos $i=b_r+rs$, $0\le b_r<r$, $0\le s<N_r$, donde $N_r=L/r+O(1)\ge q^5-1$. Denotemos por $U_r$ la media de la fase de (2) sobre esa progresión. Con $H=\lfloor q^{1/10}\rfloor$, la desigualdad de van der Corput para traslaciones en $s$ por $q,2q,\ldots,Hq$ da
$$
 |U_r|^2\ll H^{-1}+Hq/N_r+
 H^{-1}\sum_{a=1}^H |C_{a,r}|,
 \qquad
 C_{a,r}=\mathbb E_s e_q(\Phi(i+qar)-\Phi(i)).\tag{3}
$$
Aquí el argumento de $\Phi$ se lee módulo $L$. Se obtiene (3) por Cauchy sobre la media de las traslaciones con extensión por cero, absorbiendo los extremos al volver al promedio completo. La fase lineal ordinaria aporta una constante en cada diferencia.

Para $a$ fijo, sea $D=qar$ y sean $D_j$ sus cifras. Se divide la suma según las llevadas $\epsilon_j\in\{0,1\}$ al sumar $D$ a $i$, incluyendo el posible desbordamiento final. Con $\epsilon_0=0$ se requiere
$$
 \epsilon_j=1_{i_j+D_j+\epsilon_{j-1}\ge q}.
$$
Fijada una elección, el dominio es producto de intervalos de cifras y, sobre él, la nueva cifra vale $i_j+D_j+\epsilon_{j-1}$ en $\mathbb F_q$. La primera cifra queda libre e inalterada porque $D_1=0$. La diferencia de la fase es lineal más constante, con coeficiente $k=c(D_8+\epsilon_7)$ en la primera cifra y cero en la segunda. Los coeficientes restantes dependen solamente de $D_j$ para $j\ge3$ y de las llevadas. Los intervalos de corte pueden variar.

Descartamos los $r$ con $D_8=0$ o $q-1$. Como $D_8=\lfloor ar/q^6\rfloor\bmod q$, hay $O(q^6+a)$ tales $r$. Los demás cumplen $k\ne0$ para toda elección. Al dividir los $r$ en bloques según $\lfloor ar/q\rfloor=\lfloor D/q^2\rfloor$ quedan fijas todas las cifras $D_j$ para $j\ge3$ y por ello todos los coeficientes lineales para cada patrón. Hay $O(aq^6)$ bloques.

## 3. Aproximación de los cortes de cifras

Para cada $j\ge2$ necesitamos el factor
$$
 f_j(i)=1_{i_j\in I_j}e_q(c_j i_j),
$$
con $c_2=0$. Se ve como función de $x=i/q^j\bmod1$ definida por la cifra $\lfloor qx\rfloor$. La aproximamos por su convolución con el núcleo de Fejér de orden $T_2=\lfloor q^{1/10}\rfloor$ para $j=2$ y $T_j=\lfloor q^{11/10}\rfloor$ para $j\ge3$. El polinomio resultante tiene módulo a lo sumo uno.

Comprobamos que en promedio sobre $1\le r\le q^7$ y sobre las progresiones correspondientes el error absoluto es $O(q^{-1/20})$, uniformemente aunque los cortes cambien con $r$. Para $j=2$, fuera de dos intervalos de radio $q^{-1/20}$ alrededor de los saltos el error es $O(q^{-1/20})$ por la cola de Fejér, cuya integral a distancia mayor que $\tau$ es $O(1/(T_j\tau))$. Para $j\ge3$ basta excluir $\|i/q^{j-1}\|\le q^{-1/20}$, pues a distancia mayor que $q^{-1-1/20}$ de cada borde de cifra se aplica la misma cota.

Las fracciones excluidas se acotan usando la discrepancia en intervalos de $i/Q\bmod1$, con $Q=q^b$ para $2\le b\le11$. Si $b\ge8$, la progresión da fracciones con error $O(r/Q)$ respecto de la longitud del intervalo, contando sus copias en los $L/Q$ períodos completos. Si $b\le7$, por Erdős–Turán con corte $H$ la discrepancia es
$$
 \ll H^{-1}+\sum_{h=1}^H h^{-1}\min(1,(N_r\|hr/Q\|)^{-1}).
$$
Al promediar en $1\le r\le q^7$ se recorren períodos completos y $h$ es invertible módulo $Q$. Así cada mínimo tiene media $O(Q^{-1}+q^{-5}\log q)$, uniforme en el inicio. En ambos casos se obtiene el error anunciado. Para estos cálculos auxiliares se extienden los $b_r$ libremente por debajo de $q^{6.99}$.

Por último los coeficientes de los polinomios de Fejér están dominados por una envolvente fija en cada bloque y patrón, de suma $O(\log^2 q)$ por cifra. En efecto para $|m|\le T_j$ al integrar en los $q$ intervalos de constancia y sumar geométricamente sobre $I_j$ se obtiene
$$
 |\widehat f_j(m)|\ll
 \min(1,q/(1+|m|))\, (1+\operatorname{dist}(m-c_j,q\mathbb Z))^{-1}.
$$
Se suma por paquetes de $q$ enteros, primero la distancia al residuo y después el factor exterior. La convolución solo disminuye los módulos de los coeficientes.

## 4. Separación de frecuencias en cada bloque

Sustituimos todos los factores de cifras salvo la primera por las aproximaciones anteriores. Por telescopaje y §3 el error medio en $r$ dividido por $q^7$ es $O(q^{-1/20})$, incluso sumando los patrones de llevadas, de número acotado. Al expandir obtenemos frecuencias ordinarias
$$
 \lambda=k/q+\omega,\qquad
 \omega=\sum_{j=2}^{12}m_j/q^j,\qquad |\omega|\le 12 q^{-19/10}.
$$
Cada tupla de frecuencias se pondera por la envolvente de §3 y la suma de las envolventes es $O(\log^{22} q)$. Se subdividen los bloques en intervalos de longitud a lo sumo $q^{4/5}$, quedando $O(aq^6+q^{7-4/5})$ intervalos. Para cada frecuencia fija en uno de ellos, los valores $\lambda r\bmod 1$ están separados por $1/(2q)$, pues $k\ne0\bmod q$ y para $0<|r-r'|\le q^{4/5}$ la perturbación $|\omega(r-r')|$ es $o(1/q)$. En consecuencia
$$
 \sum_{r\ {\rm en\ el\ intervalo}}
 \left|\mathbb E_s e(\lambda(b_r+rs))\right|
 \ll 1+q^{-5}q\log q\ll1.
$$
Usando primero esta cota, después las envolventes y sumando bloques, el coste dividido por $q^7$ es $O(q^{-4/5}\log^{22}q)$. Incluidos los descartes y errores se concluye que $q^{-7}\sum_r|C_{a,r}|\ll q^{-1/20}$ para cada $a$.

Por (3), $q^{-7}\sum_r |U_r|^2\ll q^{-1/20}$. Al volver a la normalización de (2), Cauchy y $\sum_{r\ge q^{6.99}} r^{-2}\ll q^{-6.99}$ dan $O(q^{-1/50})$, suficiente.
