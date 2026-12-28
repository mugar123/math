# Un déficit adicional de entropía en los soportes densos

28 de diciembre de 2026. Argumento candidato para Erdős 810. La [cota de entropía de las recoloraciones](../obstruccion/entropia_giros.md) de la rama de Obstrucción da un término principal con error $O(n^2)$ para pocas infracciones. Aquí se demuestra que, contando también los conflictos en línea, el déficit respecto de ese término principal dividido por $n^2$ tiende a infinito. Se usan el [lema de dispersión](dispersion_colores.md) y la recurrencia de entropías de aquella nota. Todos los logaritmos son naturales.

## La ley de una celda

Sea $A$ una matriz de ceros y unos de orden $n$. Una ley $Q$ de una celda ocupada es una matriz no negativa de suma uno apoyada en $A$. Ponemos
$$
     M_A(Q)=\sum_{x,y,u,v}Q(x,y)Q(u,v)A(x,v)A(u,y),
     \qquad H(Q)=-\sum_{x,y}Q(x,y)\log Q(x,y).
$$
Como de costumbre los sumandos nulos de entropía se omiten.

**Lema.** Si $Q$ es aleatoria, $\mathbb E Q(x,y)\le C/n^2$ para $C$ fijo y $b=\mathbb E M_A(Q)\to0$, entonces
$$
               \mathbb E H(Q)
                      \le 2\log n+\tfrac12\log b-\omega(1).        \tag{1}
$$

**Demostración.** Sea $B=n^2\sqrt b$. Para cada $K>0$ fijo conservemos en $Q'$ las entradas de $Q$ de peso a lo sumo $K/B$, anulando el resto. Como $Q'\le (K/B)A$, se cumple
$$
      \|Q'\|_{S_4}^4\le (K/B)^2 M_A(Q'),\qquad
                   \mathbb E n^4\|Q'\|_{S_4}^4\le K^2.
$$
En efecto en el desarrollo de la traza de cuarta potencia se acotan dos posiciones opuestas por el múltiplo de $A$. El [teorema de dispersión](dispersion_colores.md) aplicado a $Q'$ da $\mathbb E|Q'|=o(1)$. Para verlo se separa el suceso $n\|Q'\|_{S_4}\le L$ con $L$ fijo, y en el complementario se usan $|Q'|\le1$ y Markov, con coste a lo sumo $K^2/L^4$. Después se aumenta $L$.

Si $U(x,y)=\sqrt{Q(x,y)}$, Cauchy da
$$
      M_A(Q)\ge\|U\|_{S_4}^4
              \ge\|U\|_{\rm op}^4
              \ge n^{-4}\left(\sum_{x,y}\sqrt{Q(x,y)}\right)^4.    \tag{2}
$$
Para la primera desigualdad se aplica Cauchy a los dos productos de pesos opuestos en los rectángulos completos, cuyas sumas son ambas $M_A(Q)$. Para la última se prueba contra los vectores constantes de norma uno. Así, con $\log^+ t=\max(0,\log t)$,
$$
  \mathbb E\sum_{Q(x,y)>0} Q(x,y)\log^+\frac{1}{BQ(x,y)}
     \le \frac{2}{\sqrt B}\mathbb E\sum_{x,y}\sqrt{Q(x,y)}\le2.
$$
En cambio la suma con $\log^+(BQ(x,y))$ en vez del logaritmo anterior tiene esperanza al menos $(1-o(1))\log K$ para cada $K>1$ fijo por la estimación de $|Q'|$. Restando y aumentando $K$ queda (1). $\square$

## Entropía de asignaciones de colores

Sea $A\subseteq[n]^2$ un soporte fijo con $a\ge\delta n^2$ celdas, para $\delta>0$ fija. Fijemos una paleta $[m]$ de $m\le Cn$ colores etiquetados, común a todas las realizaciones. Sea $T$ una asignación aleatoria de colores de esta paleta a $A$. Llamemos conflicto a una pareja no ordenada de celdas distintas del mismo color con los dos cruces en $A$, incluso si las celdas son de la misma fila o columna. Sea $V$ la esperanza del número de conflictos. No se suponen independencia, propiedad en las líneas ni tamaños fijos de las clases.

**Teorema.** Si $V=o(n^3)$, se cumple
$$
        H(T)\le \frac a2\log\big(n(1+V/a)\big)-\omega(n^2).       \tag{3}
$$
En particular el número de coloraciones propias sin diagonales repetidas en los rectángulos completos es a lo sumo $n^{a/2}\exp(-\omega(n^2))$, por la ley uniforme sobre ellas si existen. La afirmación no da una reducción fija del exponente $1/2$.

### Recurrencia en cada clase

Primero se revela el vector $S$ de tamaños de las clases de color. Su entropía es a lo sumo $m\log(a+1)=o(n^2)$. Para cada valor de $S$ con probabilidad positiva y cada clase de tamaño $s\ge1$, ordenamos sus celdas uniformemente al azar como $E_1,\ldots,E_s$. Bajo la ley condicionada sólo en el valor de $S$, sean $Q_j$ la ley aleatoria de $E_{j+1}$ conocido el prefijo de longitud $j$, $h_j=\mathbb E H(Q_j)$ y $b_j=\mathbb E M_A(Q_j)$, para $0\le j<s$. Si $v$ es la esperanza condicional de conflictos de la clase, ponemos $\lambda=v/\binom{s}{2}$ para $s\ge2$ y cero para $s=1$.

Recordemos las desigualdades
$$
 \begin{split}
 h_j-h_{j+1}&\ge(1-e^{-1})b_j-\lambda\qquad (j<s-1),\\
 h_j&\le 2\log n-\tfrac12\log(j+1)
             +\tfrac12\log(1+2\lambda(j+1))\qquad(j<s).           \tag{4}
 \end{split}
$$
La primera es la estimación variacional de la divergencia entre la ley de las dos celdas siguientes y el producto de sus marginales dado el prefijo, usando el negativo del indicador de cruces completos. Por intercambiabilidad la divergencia media es $h_j-h_{j+1}$, en particular las $h_j$ no aumentan. La segunda es [la recurrencia de Obstrucción, apartado 1](../obstruccion/entropia_giros.md). Se sigue también directamente de (2), que por Jensen da $b_j\ge n^{-4}e^{2h_j}$. En efecto $W_j=n^4e^{-2h_j}$ satisface $W_j\ge1$ y, para $2\lambda<1$, $W_{j+1}\ge(1-2\lambda)W_j+1$ por la primera desigualdad y $2(1-e^{-1})>1$. La suma geométrica da $W_j\ge(j+1)/(1+2\lambda(j+1))$, y si $2\lambda\ge1$ basta $W_j\ge1$.

### Ubicación del posible caso extremo

Pongamos
$$
      b_*=(1+V/a)/n,\qquad l=2\log n+\tfrac12\log b_*.
$$
Se tiene $b_*\to0$. Usamos un promedio $\mathbb E_*$ en que se escoge $S$ con su ley original, después un color no vacío con probabilidad $s/a$ y al final $j$ uniforme entre $0$ y $s-1$. Se cumple
$$
    \mathbb E_*\,(1+2\lambda s)\le1+8V/a,\qquad
                   \mathbb E_*\,(h_j-l)_+=O_{\delta,C}(1).       \tag{5}
$$
La primera cota resulta de $2\lambda s^2\le8v$. Para la segunda, por (4) doblar la parte positiva cuesta a lo sumo
$$
          \log^+\frac{n}{j+1}
                   +\log^+\frac{1+2\lambda s}{1+V/a}.
$$
La suma del primer término en una clase no supera $n$, por comparación con la integral de $\log(n/t)$ de cero a $n$. El promedio global cuesta a lo sumo $mn/a$. Para el segundo término usamos la primera desigualdad de (5) y $\log^+ t\le t$.

Supongamos que (3) falla en una subsucesión. Entonces
$$
       H(T)\ge \tfrac a2\log(n(1+V/a))-O(n^2).
$$
Por subaditividad, condicionando en $S$ y descontando el orden aleatorio en cada clase,
$$
        H(T)\le H(S)+a\mathbb E_* h_j-\mathbb E_S\sum_i\log(s_i!).
$$
Aquí $s_i$ es el tamaño de la clase $i$. Como $\sum_i\log(s_i!)\ge a\log(a/m)-a\ge a\log n-O(n^2)$, se deduce $\mathbb E_* h_j\ge l-O(1)$. Así (5) da
$$
                            \mathbb E_*|h_j-l|=O(1).              \tag{6}
$$

### Una mezcla de leyes de celdas que contradice (1)

Por (5), (6) y Markov, hay constantes $D$ suficientemente grande y $\tau>0$ suficientemente pequeña tales que con probabilidad al menos $1/2$ en la elección de $S$ y del color se cumple
$$
     s\ge\tau n,\qquad \lambda\le D b_*,\qquad
                 \frac1s\sum_{j=0}^{s-1}|h_j-l|\le D.             \tag{7}
$$
En efecto la probabilidad de $s<\tau n$ es a lo sumo $m\tau n/a$, y en el resto se usa (5) para $\lambda s$. Llamemos buenas a estas elecciones.

En cada elección buena, por monotonía de las entropías y el último promedio de (7) se tiene $|h_j-l|\le 5D$ para $\lfloor s/4\rfloor\le j\le \lfloor s/2\rfloor$, cuando $n$ es grande. Sumando la primera desigualdad de (4) desde $\lfloor s/4\rfloor$ hasta $\lfloor s/2\rfloor-1$ y usando (7) hay en este intervalo un índice $j_*$ con
$$
             b_{j_*}\le O_{D,\tau}(1/n+b_*)=O_{D,\tau}(b_*).
$$
Fijamos el índice para cada elección, sin usar el valor que luego tome el prefijo.

Seleccionamos $S$ y el color con la ley anterior condicionada a (7), después el prefijo de longitud $j_*$ según su ley, y tomamos $Q=Q_{j_*}$. Se cumplen
$$
        \mathbb E H(Q)\ge l-5D,\qquad
                 \mathbb E M_A(Q)=O_{D,\tau}(b_*)=o(1).
$$
Además $\mathbb E Q(x,y)\le 2/a$ en cada celda. Para cada $S$ y color $i$ buenos la probabilidad media de esa celda en la posición $j_*+1$ es $\Pr[T(x,y)=i\mid S]/s_i$, por el orden uniforme. El peso de la clase antes de condicionar a (7) es $s_i/a$. Al sumar sobre los colores y promediar en $S$ se tiene la cota, pues el condicionamiento cuesta un factor a lo sumo dos.

Por tanto el lema (1) da $\mathbb E H(Q)\le l+O(1)-\omega(1)$, una contradicción. Esto demuestra (3). La mejora afecta al número de coloraciones posibles. No demuestra que para un soporte denso dicho número sea cero.

## Comprobaciones finitas

El [verificador](verifica_dispersion_colores.py) calcula con fracciones las dos cotas inferiores de la partición de filas, el error de sustituir la máscara y la estimación de la diferencia de trazas por las normas de Schatten. Verifica también el recorte de las entradas de bajo peso y la reconstrucción de la ley de una celda al mezclar las clases con peso proporcional al tamaño. En este último control usa las 243 asignaciones de tres colores a cinco celdas, con pesos no uniformes y permitiendo conflictos en línea. La [salida](verifica_dispersion_colores.out) se reproduce con `python3 -B verifica_dispersion_colores.py` en este directorio. La [recurrencia](../obstruccion/entropia_giros.md) cuenta además con el [control de la rama de Obstrucción](../obstruccion/verifica_entropia_giros.py). Los controles no se usan como sustituto del argumento asintótico.
