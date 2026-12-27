# B-260 · Sumas de segmentos completos desde una raíz común

Codex, producción `segmentos_crt`, 27 de diciembre de 2026 UTC. Base de reserva `673bf504efe150bb1b08a2f9ad1f4e92ba04fe15`, copia `945fff2d0197fd47a0710503805780637d3a57f7`, rama `r20/segmentos_crt`, versiones 84/13/148. Prueba escrita de autor, pendiente de lectura independiente.

**Resultado.** En una franja fija por encima de $1/e$ se pueden emparejar los segmentos que salen de un mismo sitio múltiple, una vez conocidas todas las clases. Basta retener una parte de masa positiva de los emparejamientos. En cada pareja de segmentos se toma, por separado, cualquier fracción $\alpha$ de los términos de cada uno. La unión de las sumas permitidas ocupa al menos la fracción $\alpha-o(1)$ del intervalo natural de sumas. El mismo resultado vale para diferencias y para $k y+z$ con $0<|k|=n^{o(1)}$, usando los dos órdenes. Si la pérdida es sublineal, se pueden exigir grados crecientes en **los tres sitios** y conservar la conclusión para $\alpha\to1$. El §6.2 deja elegir **una sola primera dirección por raíz** y un solo primer término alto por bloque de longitud creciente como potencia, con un conjunto de primeros términos de tamaño total $O(n^{1-\delta/8})$.

La estimación del vértice opuesto en [B-105](../intercaladas/informe.md) necesitaba grado al menos $n^{0{,}048}$ en la raíz y trabajaba en un bloque diádico de exponente $0{,}369$. Aquí quito esa hipótesis en **otra franja**, de extremos fijos más bajos. La estimación da una restricción de primer orden aunque la pérdida decrezca arbitrariamente despacio. La desigualdad (17) del §6 acota el coste de un déficit aditivo para todas las elecciones. El §7 construye clases enteras en las que **todos** los sitios de todos los segmentos de una raíz tienen grado creciente y **todos** los vértices opuestos disjuntos válidos tienen grado acotado. Queda abierta la exclusión de $W=o(n)$.

**Ensayo y falsación.** Busqué adelantar la escala de B-105 usando a la vez todas las progresiones de paso $pq$ de una misma raíz. El punto crítico es el número de representaciones de un desplazamiento módulo el producto de la segunda pareja. Contrasté la posibilidad de colisiones masivas, el caso de una sola raíz, la pérdida por separar tamaños, la elección posterior de los subconjuntos y la distinción con el anexo de [lectura_copias](../../reviews/lectura_copias/informe.md). El criterio de cierre era excluir una sucesión de pérdida sublineal o quitar una hipótesis de potencia de modo que subsistiera una restricción de tamaño fijo en ese régimen.

## 1. Enunciados

Fijo
$$
 \frac1e<u<v<\frac7{19},\qquad \delta=\frac{7-19v}{5}>0 .
$$
Por ejemplo sirven $u=0{,}368$ y $v=0{,}3684$, con $\delta=1/12500$. La suma de los términos de $e$ hasta $1/6!$ ya supera $125/46$. Tomo $I=[1,n]\cap\mathbb Z$, $P=n^u$, $\mathcal P=(P,n^v]\cap\mathbb P$ y una clase arbitraria $a_p\bmod p$ por primo de $\mathcal P$. Escribo
$$
 S_x=\{p\in\mathcal P:x\equiv a_p\bmod p\},\quad D(x)=|S_x|,\quad
 W=\sum_I(D-1)_+,\quad w=W/n,\quad H=\{D\ge2\}.
$$
Una dirección $e=\{p,q\}$ es una pareja no ordenada de primos distintos. Su paso es $m_e=pq$. Uso
$$
 X_e=\{x\in I:e\subseteq S_x\},\quad N_e=|X_e|,\quad
 Z=\sum_e N_e=\sum_x\binom{D(x)}2,\qquad
 \mu(x)=\binom{D(x)}2/Z .
$$
La letra $e$ de una dirección se distingue de la base de los logaritmos. Una incidencia es un par $(x,e)$ con $x\in X_e$. Dos direcciones $e,b$ son disjuntas cuando no tienen ningún primo común. Los extremos de cada $X_e$ se toman por la intersección exacta con $I$, sin extenderla.

### 1.1. Términos elegidos después de emparejar

En cada raíz $x$ tomo un emparejamiento cualquiera de las direcciones incidentes. Sus aristas $\{e,b\}$ deben tener $e\cap b=\varnothing$. Cada dirección incidente se usa a lo sumo una vez en esa raíz. Puede volver a usarse en otras raíces. Sea $\mathcal M$ la reunión de las aristas con su raíz. En cada $(x,\{e,b\})\in\mathcal M$ elijo
$$
 Y\subseteq X_e,\qquad U\subseteq X_b,\qquad
 |Y|\ge\alpha N_e,\quad |U|\ge\alpha N_b,\qquad 0\le\alpha\le1.
$$
Los conjuntos pueden cambiar en cada arista. Sean $k\ne0,l$ enteros, $\kappa=|k|$. Sea $\Sigma$ la unión, sobre esas aristas, de
$$
 \{k y+z+l x,\ k z+y+l x:y\in Y\setminus\{x\},\ z\in U\setminus\{x\}\}.
$$
Para $|\mathcal M|\ge n^{1-\delta/4}$, sin condición sobre $w$, pruebo
$$
 \boxed{\quad \frac{|\Sigma|}{(\kappa+1)n}\ge\alpha-o(1)
      \quad\text{si }\ \kappa+|l|=n^{o(1)}.\quad}                     \tag{1}
$$
También se cumple si $\alpha\to1$ y $\kappa+|l|\le n^{\delta/4}$. La primera forma admite cualquier sucesión acotada superiormente por una función subpolinómica fijada de antemano. Las cotas son uniformes en las clases, emparejamientos y elecciones de términos. Para $l=0$ el intervalo natural tiene $(\kappa+1)(n-1)+1$ enteros. Con $l\ne0$ la normalización de (1) se mantiene aunque el intervalo de valores pueda ser mayor.

### 1.2. Consecuencias bajo $w\to0$

1. En **cualquier** familia de al menos $c n$ incidencias con $c>0$ fijo, un emparejamiento maximal en cada raíz deja en conjunto $o(n)$ incidencias sin emparejar. Así se aplica (1) incluso tras esa selección. Si $T\to\infty$ con $Tw\to0$, se pueden retener $Z-o(n)$ incidencias de raíces en $H_T=\{D\ge T\}$ con $|X_e\cap H_T|=(1-o(1))N_e$ uniformemente. Tras emparejar y usar solo los términos de $H_T$, para $l=0$ faltan $o((\kappa+1)n)$ sumas en el intervalo natural.
2. Para $A\subseteq I$ llamo $\Sigma_A(k)$ al conjunto de los $k y+z$ que admiten una raíz $x\in A$ y dos direcciones disjuntas $e,b$ en ella, con $y\in(A\cap X_e)\setminus\{x\}$ y $z\in(A\cap X_b)\setminus\{x\}$. Para todo $A$ y $\kappa=n^{o(1)}$,
$$
 \boxed{\quad\frac{|\Sigma_A(k)|}{(\kappa+1)n}
   \ \ge\ \mu(A)-o(1).\quad}                                          \tag{2}
$$
Se puede exigir además $x,y,z\in H_T$ en el numerador. Por ejemplo para $A=H\cap[1,\lfloor a n\rfloor]$, $0<a\le1$ fijo, la constante es exacta en el límite. Aquí $\mu(A)\to a$ mientras $|A|\le W=o(n)$.
3. Para $k=1,l=-1$ la observación es $y+z-x$. Salvo $o(n)$ incidencias $(x,b)$ retiradas, en cada una de las restantes y para **toda** dirección $e$ en $x$ disjunta de $b$, la fracción de $(y,z)$ con $y+z-x\in H$ es $o(1)$. Aquí $y\in X_e\setminus\{x\}$ y $z\in X_b\setminus\{x\}$. Si se reemplaza la indicadora por $(D(y+z-x)-1)_+$ prolongada por cero, la media sigue siendo $o(1)$. Se pueden exigir ambas cosas a la vez y conservar también el control después de ver $y$ salvo una fracción $o(1)$ de primeros términos por pareja. Esta última afirmación permite que la fracción excepcional de $y$ dependa de la segunda dirección.

La tercera afirmación diferencia el caso de parejas disjuntas del de [B-99](../paseos/informe.md), donde queda una clase obligada en el vértice opuesto al compartir un primo. En (1) se suman solo términos que procedan de los dos segmentos de **una misma arista** y luego se toma la unión sobre todas las aristas. En particular no se requieren todas las combinaciones entre dos conjuntos globales. El §4.2 cubre también la clase paralela por $y$ en todo el intervalo.

## 2. Cuentas de partida y prueba que se va a estimar

Se tiene $N_e=n/m_e+O(1)$ por el teorema chino de los restos. Si $p,q,r$ son distintos, $pqr>n$, así que no pueden acertar en dos sitios. Con $s=\sum_{p\in\mathcal P}1/p$,
$$
 s=\log(v/u)+O(1/\log n),\quad
 Z=\tfrac12 n s^2+O(n^{2v}+n^{1-u})\asymp n,\qquad
 \sum_I D^2\ll n.                                                       \tag{3}
$$
Para $Z$ se retira la diagonal de $s^2$ y se paga un redondeo por pareja. El mismo argumento da $\mu(J)=|J|/n+o(1)$ para cualquier intervalo $J\subseteq I$. Para recordar la entrada de primos, las potencias primas en $(j,2j]$ aportan sus logaritmos de base a la valoración de $\binom{2j}{j}\le 4^j$. Sumando en potencias de dos se obtiene $\sum_{p^a\le t}\log p\ll t$ y, separando en $\sqrt t$, $\pi(t)\ll t/\log t$. Al contar factores de $\lfloor t\rfloor!$ se pueden cambiar los suelos con error $O(t)$. La parte de exponentes $a\ge2$ cuesta también $O(t)$ por convergencia de $\sum_{d\ge2}(\log d)/(d(d-1))$. Comparar con la integral de $\log t$ y sumar por partes da $\sum_{p\le t}(\log p)/p=\log t+O(1)$ y la primera estimación de (3), igualmente para extremos fijos de exponente positivo hasta uno.

Para enteros $k,l$ con $1\le\kappa\le\kappa+|l|\le n^{\delta/4}$ pongo $R=1+\kappa+|l|$. Sea $f$ una marca real en $[-R n,R n]\cap\mathbb Z$, prolongada por cero, $F^2=n^{-1}\sum f^2$. Dadas dos direcciones disjuntas en $x$, para $y\in X_e\setminus\{x\}$ escribo $h=k y+l x$ y
$$
 d(x,e,b,y)=
 \max_{J\subseteq I\ \mathrm{intervalo}}
 \left|\frac{1}{N_b}\sum_{z\in X_b\cap J} f(h+z)
       -\frac1n\sum_{z\in J} f(h+z)\right|,\qquad
 \Delta(x,e,b)=\frac{1}{N_e-1}\sum_{y\in X_e\setminus\{x\}}d(x,e,b,y).
$$
Aquí el segundo recorrido incluye $z=x$. En (1) y (2) se lo retirará expresamente.

Sean $\omega_x(e,b)\ge0$ pesos de parejas ordenadas de direcciones disjuntas incidentes en $x$. Exijo solo $\sum_e\omega_x(e,b)\le1$ para cada incidencia $(x,b)$. La primera dirección se puede repetir sin restricción. Probaré
$$
 \boxed{\quad
 \frac1n\sum_{x,e,b}\omega_x(e,b)\Delta(x,e,b)
       \ \le\ n^{-\delta+o(1)} F .
 \quad}                                                               \tag{4}
$$
La marca es común. Los pesos admiten cualquier dependencia de las clases y de la marca. Se fijan antes del sorteo de $y$, y el máximo de intervalos se toma después.

### 2.1. Dos desigualdades elementales de criba

Para $\theta_i$ separados por $1/L$ en $\mathbb R/\mathbb Z$ y coeficientes $c_j$ en $N$ enteros consecutivos, $e(t)=\exp(2\pi\mathrm i t)$ en este cálculo,
$$
 \sum_i\left|\sum_j c_j e(j\theta_i)\right|^2
       \le (L+13N)\sum_j|c_j|^2 .                                      \tag{5}
$$
Tras trasladar los índices a $1,\ldots,N$, el cuadrado en cada centro se acota por su media en el arco de longitud $1/L$ más la integral allí de $2|S S'|$, con $S$ el polinomio trigonométrico. Los arcos tienen interiores disjuntos. Cauchy y Parseval dan el término $4\pi N\le13N$.

Sea $m=pr$ producto de dos primos distintos. Llamo primitivos a los caracteres de las unidades cuyo factor en cada primo es no principal. Si $c_j$ solo usa enteros coprimos con $m$,
$$
 \sum_{\chi\ {\rm primitivo}\ (m)}\left|\sum_j c_j\chi(j)\right|^2
 \le \sum_{a\bmod m,\ (a,m)=1}\left|\sum_j c_j e(aj/m)\right|^2.         \tag{6}
$$
Para verlo agrupo los $c_j$ por residuos y los prolongo por cero en los no invertibles. La proyección sobre los caracteres primitivos retira en cada coordenada la media en las unidades. Tras prolongación, esa imagen tiene suma cero por línea en cada coordenada de $\mathbb Z/p\times\mathbb Z/r$. Pertenece por ello al espacio de frecuencias aditivas no nulas en las dos coordenadas, por el resto chino. Parseval multiplica la norma cuadrática proyectada por $\varphi(m)$ a la izquierda y por $m$ a la derecha, con $\varphi(m)\le m$. La ortogonalidad multiplicativa usada aquí y más abajo resulta, por ejemplo, de diagonalizar simultáneamente las traslaciones unitarias del grupo abeliano finito. Cada vector propio común es un múltiplo de un carácter, como se ve evaluando en la identidad.

## 3. Multiplicidad de los primeros saltos

Separo por bloques $E\le m_e<2E$ y $B\le m_b<2B$ con extremos inferiores $2^j P^2$, $j\ge0$. Hay $O(\log^2 n)$ combinaciones. Pongo
$$
 K=n/E,\qquad L=n/B,\qquad C=\max(1,E/B).
$$
En el bloque $N_e-1\asymp K$, $N_b\asymp L$ y $K,L<P$ para $n$ grande, por $3u>1$. La única clase de $X_b$ tiene un representante $c_b$. En cada muestra
$$
 y=x+t\,m_e,\quad 0<|t|\le K,\qquad
 h+z\equiv(k+l+1)c_b+k t\,m_e\pmod{m_b}
       \quad(z\in X_b).                                                 \tag{7}
$$
La traslación de residuos en (7) depende únicamente de la segunda dirección. El multiplicador $k$ es invertible porque $\kappa<P$. Por tanto la suma de cuadrados de las multiplicidades no cambia al aplicar la transformación afín de (7).

Fijo $b$, $m=m_b$. Para cada $e$ del bloque que se encuentra con $b$, su producto $j=m_e$ determina $e$ y la raíz $x$. En efecto dos raíces distintas repetirían al menos tres etiquetas. Asigno a $j$ el peso $\omega_x(e,b)$ y reúno esos pesos en una función $a_b$ sobre las unidades módulo $m$. No hay factores comunes entre los dos productos. Entonces
$$
 \|a_b\|_1\ll L,\qquad \|a_b\|_\infty\ll C,\qquad \|a_b\|_2^2\ll LC .     \tag{8}
$$
La primera cota usa que en cada una de las $N_b$ raíces se recibe a lo sumo uno. En la segunda, cada entero tiene peso a lo sumo uno y hay a lo sumo $1+E/m$ enteros del bloque en un mismo residuo. Esta es la pérdida al cambiar las escalas.

Sea $U$ la indicadora de $1,\ldots,\lfloor K\rfloor$ en las unidades y sea $*$ la convolución multiplicativa sin normalización. Al extender $t$ a todo ese rango y a su negativo, la multiplicidad que llega al residuo $c$ antes de la transformación de (7) se acota por
$$
 R_b(c)=(a_b*U)(c)+(a_b*U)(-c).
$$
Afirmo que, sumando en todas las segundas direcciones del bloque,
$$
 \sum_{b,c} R_b(c)^2\ \ll\ n^{o(1)} B L^{6/5} C^{4/5} K .              \tag{9}
$$

### 3.1. El décimo momento en los módulos compuestos

Para la transformada por suma sobre unidades escribo $\widehat a(\chi)=\sum_c a(c)\chi(c)$. Sea
$$
 T_b=\frac1{\varphi(m_b)}
          \sum_{\chi\ {\rm primitivo}\ (m_b)}|\widehat U(\chi)|^{10}.
$$
Elevar $\widehat U$ a la quinta potencia agrupa productos enteros de cinco números hasta $K$. Los coeficientes $c_j$ son comunes a todos los módulos de este bloque, tienen suma $\le K^5$ y máximo $n^{o(1)}$. En efecto, el número de representaciones de $j$ sin corte es el producto de $\binom{a+4}4\le 5^a$ para $p^a\Vert j$. Para cada $\epsilon>0$ el factor es $\le p^{a\epsilon}$ en primos grandes y $\ll_{p,\epsilon}p^{a\epsilon}$ en los finitos restantes. Todos los productos son unidades en todos los módulos que se usan.

Como productos distintos $m_b$ dan fracciones reducidas distintas y separadas por $1/(4B^2)$, (5) y (6) dan
$$
 \sum_b T_b\ll B^{-1}(B^2+K^5) K^5 n^{o(1)}
             \ll B K^5 n^{o(1)} .                                     \tag{10}
$$
Aquí $\varphi(m_b)\gg B$, y $K^5\le n^{5(1-2u)}<n^{4u}\le B^2$ porque $u>5/14$. Es esencial promediar el momento **antes** de acotar cada módulo. No se suponen fases aleatorias de los primos.

Por Hölder con exponentes $5/4$ y $5$, la contribución primitiva a $\|a_b*U\|_2^2$ es a lo sumo
$$
 \left(\frac1{\varphi(m)}\sum_{\chi}
             |\widehat a_b(\chi)|^{5/2}\right)^{4/5} T_b^{1/5}
 \le \big(\|a_b\|_1^{1/2}\|a_b\|_2^2\big)^{4/5} T_b^{1/5}
 \ll L^{6/5}C^{4/5}T_b^{1/5}.
$$
Al sumar en $b$ se usa $\#\{b\}\le 2B$ y (10). Para las componentes que proceden de un solo primo $p\mid m$ se usa $|\widehat a_b|\ll L$. Como $K<p$, al sumar $|\widehat U|^2$ en los caracteres de $p$ se obtiene exactamente $(p-1)\lfloor K\rfloor$. La contribución total de las dos familias de caracteres es por tanto $\ll L^2 K/P\le L^{6/5} K$ por $L<P$. Se ha contado dos veces el principal, lo que da una mayoración. El paso a $R_b$ cuesta como mucho cuatro en el cuadrado. Queda (9).

## 4. Desde el segundo salto a una elección simultánea

Para $m=m_b$, $c\bmod m$, pongo
$$
 M_m(c)=\max_{J'}\left|m\sum_{j\in J',\,j\equiv c\ (m)} f(j)
                                     -\sum_{j\in J'} f(j)\right|,
$$
con intervalos de $[-Rn,Rn]$. Entonces
$$
 \sum_b\sum_{c\bmod m_b} M_{m_b}(c)^2
                  \ \ll\ B^3\log^2(2n)\, n F^2 .                     \tag{11}
$$
Para un intervalo fijo, la ortogonalidad aditiva da la suma de cuadrados sobre los residuos dividida por $m$ como suma de los cuadrados de Fourier de $f1_{J'}$ en $a/m$, $1\le a<m$. El denominador reducido $m$ aparece con multiplicidad uno por fracción. Los denominadores primos $p$ son $\le 2B/P$ y cada fracción de denominador $p$ ocurre a lo sumo $2B/P$ veces. Aplicando (5) a cada grupo y reponiendo $m\le 2B$, el coste antes de la norma cuadrática es
$$
 \ll B\big(B^2+Rn+(B/P)((B/P)^2+Rn)\big)\ll B^3.
$$
Para la última desigualdad uso $B\le n^{2v}<P^3$ y $Rn\ll BP$ por $1+\delta/4<3u$. Para el máximo completo con ceros hasta una potencia de dos, cada intervalo se descompone en $O(\log(2n))$ bloques diádicos, a lo sumo dos por nivel. Cauchy da un factor $O(\log(2n))$. Al sumar cuadrados sobre todos los bloques, en cada nivel un sitio aparece una vez, con otro factor $O(\log(2n))$. Esto demuestra (11).

En la definición de $d$, los valores del primer sumando son exactamente una clase de $h+J$, con el residuo de (7). Como $|N_b m_b-n|\le m_b$, se obtiene
$$
 d(x,e,b,y)\le 2M_{m_b}((k+l+1)c_b+k t\,m_e)/n + O(F/L).
$$
El cambio de denominador usa $\sum_{j\in h+J}|f(j)|\le n F$. Para el error $O(F/L)$ se puede sumar con pesos totales $\le Z=O(n)$ antes de dividir por $n$. El resto de (4) en el bloque se acota por Cauchy, (9) y (11) por
$$
 \frac{n^{o(1)}}{n K}
 \left(B L^{6/5} C^{4/5} K\right)^{1/2}
 \left(B^3/n\right)^{1/2}F
 = n^{o(1)} B^2 L^{3/5}K^{-1/2} C^{2/5} n^{-3/2} F .                   \tag{12}
$$
En efecto $1/(N_e-1)\ll 1/K$ y, para cada $b$, el cambio de variable de residuos permite usar $R_b$ con su norma original.

Si $E=n^\xi$, $B=n^\eta$, el exponente en (12) sin el $o(1)$ es
$$
 \frac75\eta+\frac12\xi+\frac25(\xi-\eta)_+-\frac75 .
$$
Es creciente en ambas coordenadas y su máximo en $[2u,2v]^2$ es $-\delta$. También $1/L\le n^{2v-1}<n^{-\delta}$. La suma de los bloques absorbe los logaritmos en el margen de potencia. Se ha probado (4) sin dividir por $w$ ni concentrar la masa de los cruces en una sola escala.

### 4.1. Retirar incidencias malas

Supongo $F\ll n^{\delta/8}$, condición válida para toda indicadora del intervalo ampliado y para $(D-1)_+$ por (3). Retiro cada incidencia $(x,b)$ para la que haya alguna dirección $e$ en $x$ disjunta de $b$ con $\Delta(x,e,b)>n^{-\delta/2}$. Para cada incidencia así elijo una sola de esas $e$ y pongo peso uno en $(x,e,b)$, dando cero al resto. Los pesos cumplen la condición de (4), aun si una misma $e$ se elige con muchas $b$ en una misma raíz. Por tanto el número total de incidencias retiradas es
$$
 \ll n^{1-3\delta/8+o(1)}.
$$
Para cada $(x,b)$ que queda y **toda** $e$ en $x$ disjunta de $b$, incluso cuando $(x,e)$ fue retirada, se tiene
$$
 d(x,e,b,y)\le \tau:=n^{-\delta/4}
 \quad\text{salvo para una fracción }\le\tau
               \text{ de }y\in X_e\setminus\{x\}.                      \tag{13}
$$
La lista retirada puede depender de la marca y de $k,l$. Para varias marcas en número acotado se unen las listas. Para el vértice opuesto del §1.2 aplico esto a $1_H$ y a $(D-1)_+$, con $k=1,l=-1$. Los dos términos de referencia en $J=I$ son $\le w$. La cota completa para la media en $y$ se sigue directamente de $\Delta\le n^{-\delta/2}$ y la condicional de (13). Si se pide $z\ne x$ al promediar las marcas no negativas, basta multiplicar la cota por $N_b/(N_b-1)=1+o(1)$.

El control con retirada sigue siendo válido con $y$ restringido después a un subconjunto de proporción fija, ajustando la fracción excepcional. Esto no autoriza decidir la propia segunda dirección tras observar el primer término y pedir una **misma** excepción pequeña de primeros términos para todas las decisiones.

### 4.2. La progresión paralela completa

En (12) se ha acotado también la media de $M_{m_b}((k+l+1)c_b+k t\,m_e)/n$ con los pesos de (4). Tomando $k=1,l=-1$, el residuo es $y\bmod m_b$. La misma retirada del §4.1 aplicada directamente a este cociente da, para una marca $f$ soportada en $I$ con $F=O(1)$,
$$
 \max_{J\subseteq I\ \mathrm{intervalo}}
 \left|\frac{m_b}{n}
        \sum_{\substack{v_0\in J\\v_0\equiv y\ (m_b)}} f(v_0)
             -\frac1n\sum_{v_0\in J}f(v_0)\right|
   \le \tau
$$
con las mismas cotas para las cantidades retiradas y las excepciones en $y$. En particular se toma **toda** la clase por $y$ en $I$, inclusive las posiciones que no son $y+z-x$ con $z\in X_b$. En dicha clase, $y$ no acierta en ninguno de los dos primos de $b$, pues $y-x=t m_e$ y $0<|t|<P$. Lo mismo vale en todas las posiciones de la clase. Bajo $w\to0$, aplicando el resultado a $f=(D-1)_+$ y $f=D$, la pérdida media allí es $o(1)$ y el grado medio es $s+o(1)$. El tamaño de la clase es $n/m_b+O(1)$. En la clase original $X_b$ la pérdida es al menos uno **en cada sitio**, y en las direcciones de la primera aplicación del §1.2 llega al menos a $T-1$ en casi todos los sitios.

## 5. Sumar segmentos sin perder la fracción de términos elegidos

Aplico (13) a $f=1_\Sigma$ después de todas las elecciones. Los $O(n^{1-3\delta/8+o(1)})$ extremos retirados pueden tocar como mucho ese número de aristas de $\mathcal M$ por la restricción de emparejamiento. Así queda al menos una arista buena, puesto que $|\mathcal M|\ge n^{1-\delta/4}$. En esta arista fijo $x,e,b,Y,U$ y escribo $c=l x$. Retiro de $Y,U$ el punto $x$ y las respectivas excepciones de (13), llamando $Y',U'$ a lo que queda. Entonces
$$
 |Y'|/N_e\ge\alpha-\tau-1/N_e,\qquad
 |U'|/N_b\ge\alpha-\tau-1/N_b.
$$
Para todo $y\in Y'$ y todo intervalo entero $J$,
$$
 \frac{|\Sigma\cap(k y+c+J)|}{n}
       \ge \frac{|U'\cap J|}{N_b}-\tau.                                \tag{14}
$$
En efecto, al restringir $J$ a $I$ la suma en $X_b$ cuenta al menos todos los términos de $U'\cap J$. Volver a ensanchar el intervalo en la izquierda solo puede aumentar el resultado. También vale la desigualdad intercambiando $Y',e$ con $U',b$. El refinamiento siguiente evita perder una potencia de $\alpha$ por usar dos subconjuntos en una misma suma.

Tomo enteros $1\le r\le L\le n$, con $L$ ahora un ancho de alisado. Pongo $V_j=V+([-j,j]\cap\mathbb Z)$ para $V=Y',U'$ y defino
$$
 f_U(z)=\frac{n\,|U'\cap[z,z+L)|}{L N_b},\qquad
 f_Y(z)=\frac{n\,|Y'\cap[z,z+L)|}{L N_e},\qquad
 g(h)=\frac{|\Sigma\cap[h,h+L)|}{L}.
$$
Las sumas de estas tres funciones en los enteros valen $n|U'|/N_b$, $n|Y'|/N_e$ y $|\Sigma|$. Las dos primeras viven respectivamente en $U'_L,Y'_L$. Sus máximos $M_U,M_Y$ son $\le 2$ para $n$ grande siempre que $L/n^{2v}\to\infty$, pues cada progresión da a lo sumo $L/m+1$ puntos por intervalo y tiene $n/m+O(1)$ puntos en total.

Por (14), $g(k y+c+z)\ge f_U(z)-n\tau/L$ para $y\in Y'$. Trasladar el argumento de $g$ en $a$ enteros la cambia a lo sumo en $|a|/L$. Sea
$$
 Q=\{k y'+j : y'\in Y'_r,\ 0\le j<\kappa,\ j\in\mathbb Z\},\qquad
 \rho=(n\tau+\kappa(r+1))/L.
$$
Los bloques de $\kappa$ enteros son disjuntos aun con $k<0$, luego $|Q|=\kappa |Y'_r|$. Para todo $t\ge0$,
$$
 c+Q+\{z:f_U(z)>t+\rho\}\ \subseteq\ \{h:g(h)>t\}.                    \tag{15}
$$
La extensión por $j$ es necesaria para obtener la longitud multiplicada por $\kappa$.

Si $Y'$ o $U'$ es vacío, $\alpha=o(1)$ y basta la cota trivial. En otro caso, dos conjuntos finitos no vacíos de enteros dan al sumar al menos la suma de sus tamaños menos uno. Basta sumar el mínimo del primero con todo el segundo y luego los elementos restantes del primero con el máximo del segundo. En (15) el segundo conjunto está presente para $0\le t<M_U-\rho$. Integrando tamaños de niveles en $t\ge0$ resulta
$$
 \begin{split}
 |\Sigma| &\ge
    (\kappa |Y'_r|-1)(M_U-\rho)_+ + \sum_z(f_U(z)-\rho)_+\\
 &\ge \kappa |Y'_r|M_U+n |U'|/N_b
            -O\big( (\kappa+1)n\rho+1\big).
 \end{split}                                                           \tag{16}
$$
La última línea usa $|Y'_r|,|U'_L|\le 3n$ y $M_U\le2$. Vale también (16) con los dos lados de la arista intercambiados.

### 5.1. Escala común para densidad parcial

Fijo $0<\epsilon<1/4$. Empiezo en $L_0=n$ y tomo $L_{i+1}=\lfloor\epsilon L_i/\kappa\rfloor$ durante $\lceil6/\epsilon\rceil$ pasos. Como $\kappa=n^{o(1)}$, todos los tamaños son $n^{1-o(1)}$ para este $\epsilon$ fijo. Por telescopaje de los tamaños de las dos vecindades, cuyo total inicial es $\le6n$, hay una pareja $L=L_i$, $r=L_{i+1}$ con
$$
 (|Y'_L|-|Y'_r|)+(|U'_L|-|U'_r|)\le\epsilon n .
$$
Por consiguiente $\rho\le\epsilon+o(1)$ y
$$
 M_Y |Y'_r|/n\ge |Y'|/N_e-2\epsilon,\qquad
 M_U |U'_r|/n\ge |U'|/N_b-2\epsilon.
$$
El producto de los lados izquierdos no cambia al cruzar los máximos $M_Y,M_U$. Luego al menos uno de $M_U |Y'_r|/n$, $M_Y |U'_r|/n$ vale $\ge\alpha-2\epsilon-o(1)$. Si este umbral es negativo basta la no negatividad. Usando la orientación correspondiente en (16), dividiendo por $(\kappa+1)n$ y haciendo tender $\epsilon$ a cero tras el límite inferior, queda (1).

### 5.2. Segmentos casi completos y dilataciones mayores

Cuando $\alpha\to1$ y $\kappa+|l|\le n^{\delta/4}$, tomo
$$
 L=\lfloor n^{1-\delta/8}\rfloor,\qquad
 r=\lfloor n^{1-\delta/4}/\kappa\rfloor .
$$
Entonces $\rho=o(1)$ y $r\gg n^{1-\delta/2}\gg n^{2v}$. Como $Y'$ ocupa $(1-o(1))N_e$ puntos de $X_e$, la unión de los bloques de $m_e$ enteros que empiezan en esos puntos da $|Y'_r|\ge m_e|Y'|=(1-o(1))n$. Por la masa de $f_U$ y su soporte de tamaño a lo sumo $n+2L$ se tiene $M_U\ge1-o(1)$. Sustituyendo en (16) se prueba la segunda forma de (1). En particular en este paso no hay que multiplicar la fracción de términos ausentes por el tamaño de la dilatación.

## 6. El papel de la pérdida y de las fases simultáneas

En cada raíz de $H$ las direcciones no usadas por un emparejamiento maximal se cortan dos a dos como conjuntos de primos. Si todas pasan por un primo, sobran a lo sumo $D(x)-1$. En otro caso, dos direcciones $\{p,q\},\{p,r\}$ deben ir acompañadas por $\{q,r\}$ y ninguna cuarta dirección se corta con las tres. De ahí que en cualquier conjunto de raíces $A$ el número de incidencias sobrantes sea a lo sumo
$$
 C_A=\sum_{x\in A}(D(x)-1)_+ + |\{x\in A:D(x)=3\}|
 \ \le\ \tfrac32 W .
$$
Así se pueden emparejar casi todas las incidencias de cualquier familia de tamaño $\gg n$ bajo $w\to0$, también si se partió de una familia elegida al final.

Como $\sum_{D<T}\binom D2\le TW/2$, se tiene $\mu(H_T)=1-o(1)$ si $Tw\to0$. Con pesos $N_e/Z$, la media de $|X_e\setminus H_T|/N_e$ es precisamente $1-\mu(H_T)$. Retirar las direcciones por encima de la raíz cuadrada de esa media cuesta $o(1)$ de la masa, también si la media es cero. Se retiran aparte las raíces de grado menor que $T$. Esto da la primera aplicación del §1.2.

**Desigualdad de primer orden para todas las elecciones.** Sea $\beta_A$ el lado izquierdo de (2), para $\kappa=n^{o(1)}$. Sin hipótesis sobre $w$,
$$
 \boxed{\quad \mu(A)\ \le\ \beta_A+(1-\beta_A)\frac{C_A}{Z}+o(1) .\quad}  \tag{17}
$$
Aquí $C_A\le Z$ por comparación punto a punto y $0\le\beta_A\le1$ por el intervalo de sumas. Fijo $\epsilon>0$ y pongo $t=\beta_A+\epsilon$. Si $t\ge1$ basta $\mu(A)\le1$. De lo contrario tomo las incidencias con raíz en $A$ y dirección que cumple $\lambda_e=|X_e\cap A|/N_e\ge t$. Si un emparejamiento de ellas llegara a $n^{1-\delta/4}$ aristas, al usar como términos solo $A$ en (1) con $l=0$ resultaría $\beta_A\ge t-o(1)$, imposible para $n$ grande en función de $\epsilon$. Luego el número de incidencias elegidas es menor que $C_A+2n^{1-\delta/4}$. Ahora
$$
 \mu(A)=\sum_e\frac{N_e}{Z}\lambda_e
 \le t+(1-t)\sum_{\lambda_e\ge t}\frac{N_e}{Z}\lambda_e
 \le t+(1-t)\frac{C_A+2n^{1-\delta/4}}{Z},
$$
pues $\lambda_e-t\le(1-t)\lambda_e$. Hacer tender $\epsilon$ a cero da (17), uniformemente en $A$.

Como $C_A/Z\le 3W/(2Z)$, esto demuestra (2). Sustituir $A$ por $A\cap H_T$ pierde $o(1)$ en $\mu$ bajo $Tw\to0$. La exactitud para el intervalo inicial sigue de (3) y de que los resultados de la forma $k y+z$ para $1\le y,z\le\lfloor a n\rfloor$ ocupan como máximo $(\kappa+1)a n+1$ enteros. Si $A\subseteq H_T$ con $T\ge4$, la comparación puntual da $C_A/Z\le2\mu(A)/T$. Así (2) para $A\subseteq H_T$ y $T\to\infty$ se mantiene incluso **sin** $w\to0$.

**Una diferencia con la suma sin restricciones.** En (1) las direcciones dependen de la raíz y pueden emparejarse de forma adversa. En (2) la raíz debe pertenecer al propio conjunto y los dos pasos deben ser legales en ella. Para elegir dos progresiones independientes no haría falta el mismo control. Por ejemplo, si $y$ tiene una ley $\nu$ independiente de $b$,
$$
 \sum_{b,c}\Pr_\nu(y\equiv c\bmod m_b)^2
 \le 1+\#\{b\}\sum_y\nu(y)^2 .
$$
Dos enteros distintos de $I$ solo pueden coincidir en una pareja de primos. En (4) la ley del primer término en general **depende de $b$**, y no se puede usar esa suma de cuadrados con una sola $\nu$. La factorización de (7) y el promedio (10) permiten mantener la dependencia.

Las progresiones reales intervienen tres veces. Se usa una sola fase $c_b$ en todas las raíces de $b$, los multiplicadores $t$ recorren un intervalo de tamaño controlado, y cada $m_e$ situado en una dirección disjunta determina a lo sumo una raíz fijado $b$. La igualdad de tamaños por bloques del anexo de [lectura_copias, A.1–A.4](../../reviews/lectura_copias/informe.md) no suministra (7). No se trasladan líneas entre cuerpos de características distintas ni se usa una conjetura de Kakeya.

### 6.1. Agudeza sin suponer pérdida pequeña

Hay asignaciones reales con $\gg n$ raíces de grado cuatro. En efecto, eligiendo las clases independientemente y con probabilidad uniforme, para cualquier sitio la probabilidad de ese grado vale
$$
 \prod_{p\in\mathcal P}(1-1/p)
   \sum_{\substack{J\subset\mathcal P\\ |J|=4}}\prod_{p\in J}\frac1{p-1}
 = e^{-s}s^4/24+o(1).
$$
El producto se calcula tomando logaritmos. En la cuarta potencia de $\sum 1/(p-1)=s+o(1)$ las repeticiones cuestan $O(\sum 1/(p-1)^2)=o(1)$. Basta la esperanza del número de sitios.

Fijo una de estas asignaciones y uso una arista disjunta en cada raíz de grado cuatro. Con $l=0$ y ambos segmentos cortados en $\lfloor a n\rfloor$, $0<a\le1$ fijo, la fracción de términos es $a+o(1)$ uniformemente. La unión cabe en $(\kappa+1)a n+1$ enteros, por lo que la constante de (1) es óptima. En la **misma** asignación, si se cambia la regla y en cada raíz se emparejan dos direcciones diferentes que comparten un primo $p$, todas las sumas $y+z$ caen en alguna de las clases $2a_p\bmod p$. Aunque se usen ambos segmentos enteros, en $[2,2n]$ hay a lo sumo $2ns+O(n^v)$ de esas posiciones, con $s\to\log(v/u)<1$. Así (1) fallaría para $k=1,l=0,\alpha=1$ si se permitiese compartir un primo.

### 6.2. Una sola primera dirección y un solo término por bloque

Supongo $w\to0$, $T\to\infty$ y $Tw\to0$. Fijo $q=\lfloor n^{\delta/8}\rfloor$. En cada dirección $e$ divido la sucesión ordenada $X_e$ en bloques consecutivos de $q$ términos, omitiendo el último si es incompleto. En cada bloque que encuentra $H_T$ conservo un solo término de $H_T$, cualquiera. Llamo $Y_e$ a esta selección y $Y_*$ a la unión. Se cumple
$$
 Y_*\subseteq H_T,\qquad |Y_*|\le Z/q\ll n^{1-\delta/8}.
$$
Llamo buenas a las direcciones con $|X_e\setminus H_T|/N_e\le\sqrt{1-\mu(H_T)}$. En cada raíz $x\in H_T$ que disponga de al menos una dirección buena incidente escojo **una** de ellas $e_x$. Fijado $A\subseteq I$, formo $\Gamma_A$ con los valores $k y+z+l x$ que cumplan
$$
 \begin{gathered}
 x,z\in A\cap H_T,\qquad z\ne x,\qquad
 e_x\ \text{definida},\qquad y\in Y_{e_x}\setminus\{x\},\\
 x,z\in X_b\ \text{para alguna dirección }b\text{ disjunta de } e_x .
 \end{gathered}
$$
Para todas las selecciones anteriores, uniformemente en $A$ y en $1\le\kappa\le\kappa+|l|\le n^{\delta/4}$, se tiene
$$
 \boxed{\quad\frac{|\Gamma_A|}{(\kappa+1)n}\ge \mu(A)-o(1).\quad}         \tag{18}
$$
En particular $|kY_*+A|\ge(\kappa+1)n(\mu(A)-o(1))$ con **el mismo** $Y_*$ para todos los $A$ y $k$ admitidos. La expresión dirigida de (18) conserva además la raíz prescrita para cada segundo paso y usa una sola orientación.

Para probarlo pongo $A'=A\cap H_T$, $\lambda_b=|X_b\cap A'|/N_b$. Fijo $\epsilon>0$. Si $\mu(A)\le2\epsilon$ basta perder $2\epsilon$ en la conclusión. En otro caso, las incidencias $(x,b)$ con $x\in A'$ y $\lambda_b\ge\mu(A)-\epsilon$ son al menos $(\epsilon-o(1))Z$. En efecto, las demás con $x\in A'$ son como mucho $(\mu(A)-\epsilon)Z$ y $\mu(A')\ge\mu(A)-o(1)$. Las raíces sin dirección buena cuestan $o(n)$ incidencias por el cálculo del §6. En las raíces con $e_x$ se pierden a lo sumo $2D(x)-3$ incidencias por la exigencia de disjunción, en conjunto a lo sumo $2W=o(n)$.

Aplico el §4.1 a $f=1_{\Gamma_A}$. Tras retirar otras $o(n)$ incidencias, queda alguna $(x,b)$ de las anteriores. Sirve con la dirección $e_x$ aunque se la haya escogido también con otras $b$ en esa raíz. Tomo $Y'=Y_{e_x}$ salvo $x$ y las excepciones de (13), y $U'=(X_b\cap A')\setminus\{x\}$. Se cumple (14) con $\Gamma_A$ en el lado izquierdo, pues solo se necesita esa orientación. Uso $r,L$ del §5.2. Escribiendo $e=e_x$, los bloques completos sin representantes en $Y'$ son como mucho
$$
 \frac{|X_e\setminus H_T|}{q}+\tau N_e+1=o(N_e/q),
$$
porque $q\tau=o(1)$ y $q=o(N_e)$. Como $r/(q m_e)\to\infty$, la vecindad de radio $r$ del representante cubre los $q m_e$ enteros que empiezan en el primer término de su bloque. Estos intervalos son disjuntos y por tanto $|Y'_r|\ge(1-o(1))n$. Por la masa de $f_U$ y $L=o(n)$, se tiene $M_U\ge\lambda_b-o(1)$. Así (16) da un cociente al menos $\lambda_b-o(1)\ge\mu(A)-\epsilon-o(1)$. Al enviar $\epsilon$ a cero se obtiene (18).

### 6.3. Comparación cuantitativa con pasos libres

De la misma prueba se extrae una forma **sin hipótesis de pérdida**. Sean al menos $n^{1-\delta/4}$ ternas $(x,e,b)$ de direcciones disjuntas en su raíz, sin repetir $(x,b)$. De cada bloque completo de $q$ términos de $X_e$ se elige un primer término cualquiera y se permiten todos los segundos de $X_b$, en ambos casos salvo la raíz. La unión de las sumas dirigidas $y+z$ ocupa $2n-o(n)$ enteros. En efecto, aplicando el §4.1 a la indicadora de esa unión queda al menos una terna con segunda incidencia no retirada. En el argumento de (18) el término por bloques sin puntos altos se sustituye por cero y la densidad de la segunda progresión por uno. Se obtiene la afirmación sin usar $H_T$. El control de las ternas disjuntas vale incluso con una fase independiente por producto $m_e$, pues (7) sigue siendo cierta y dos productos coprimos que se cruzan siguen determinando la raíz. Para pasar al grado $D$, los sobrantes, (17) y (18) sí se usan todas las fases de primo simultáneas.

Esta conclusión sobre sumas dirigidas falla para pasos libres incluso si cada par elegido es coprimo. Sea $D_0=2\lfloor n^{2u}\rfloor$. Tomo los pasos enteros en $(D_0/2,D_0]$, con una clase fija por paso y sus progresiones completas en $I$. Para los pasos pares $b$ elijo clase cero. Para los impares $e$ tomo clases independientes uniformes. Hay $\gg D_0$ pasos pares que admiten $\gg D_0$ impares coprimos en ese rango. En efecto hay $D_0^2/16+O(D_0)$ pares de distinta paridad y los que tienen un factor impar común son a lo sumo
$$
 \sum_{j=3}^{D_0}\left(\frac{D_0}{4j}+1\right)^2
 \le \frac{D_0^2}{32}+O(D_0\log D_0).
$$
Para la primera cota se cuentan los múltiplos de cada $j$ **impar** en cada paridad y luego se extiende la suma numérica a todos los $j$. Para la segunda se usa $\sum_{j\ge3}1/j^2\le1/2$. El recuento da la afirmación sobre muchos pasos pares, pues ninguno admite más de $D_0$ impares.

En cada $(x,b)$ de esos pasos pares la probabilidad de acertar con al menos un paso impar coprimo es $\ge1-(1-1/D_0)^{cD_0}\gg1$ para cierta $c>0$. Por esperanza hay una elección con $\gg n$ incidencias de ese tipo, pues cada paso par tiene $\gg n/D_0$ sitios. En cada incidencia escojo un solo primer paso admisible. Como es impar, en cada bloque de $q\ge2$ términos de su progresión hay un término par, que elijo. Todas las sumas dirigidas son pares, por lo que su fracción del intervalo es a lo sumo $1/2$. El ejemplo mantiene la escala, las fases por paso, la coprimalidad en las ternas y la cantidad de incidencias. Se pierde la condición sobre los factores grandes en los módulos, usada tanto en (9) como en (11).

La comparación con [la cota de Kakeya aritmética del proyecto](../../../concentracion/ronda6/kakeya.md) requiere distinguir las cantidades. Para $D_0$ y $K\asymp n/D_0$, su expresión $D_0^{1/2}K^{3/2}$ tiene orden $n^{3/2-2u}=o(n)$ antes del coste logarítmico. Allí se acota el tamaño de la **unión de las progresiones** y se usan muchas diferencias primas. Aquí se obtiene densidad uno para **sumas restringidas** en esta franja de productos, frente a la cota superior $1/2$ del ejemplo con pasos libres. Esto no mejora directamente la cota para la unión original ni requiere la conjetura de Green y Ruzsa.

## 7. Obstrucción aritmética para el paso desde una sola raíz

Si todas las clases pasan por un único $x_0\in I$, el grado fuera de él es a lo sumo dos. Su contribución al recuento de parejas es $O(n^{2v})=o(n)$ en el propio $x_0$, y por (3) resulta $W/n=s^2/2+o(1)$. Por tanto la raíz de grado máximo por sí sola puede tener masa despreciable. El siguiente ejemplo exige mucho más a los segmentos de una raíz, con fases reales para todos los primos.

Fijo $0<\gamma<u-1/3$, $d=\lfloor n^\gamma\rfloor$ y un $x_0$ potencia de dos en $[n/4,n/2]$. Hay elecciones para todo $n$ suficientemente grande en las que

* $|S_{x_0}|=d$ y cada $X_e$ con $e\subseteq S_{x_0}$ tiene **todos** sus términos de grado al menos $d$,
* para cualesquiera dos de esas direcciones disjuntas, todos los $y\in X_e\setminus\{x_0\}$, $z\in X_b\setminus\{x_0\}$ con $y+z-x_0\in I$ cumplen $D(y+z-x_0)\le C_\gamma$ con una constante independiente de $n$.

Para construirlas, escojo primero $d$ primos distintos al azar, en orden y uniformemente en $\mathcal P$, y les doy la clase de $x_0$. Escribo $M=|\mathcal P|\gg n^u$ por (3) y $K_0=n^{1-2u}$. Las posiciones de los segmentos salvo el origen, que llamaré $Y_0$, son los $x_0+t m_e\in I$ con $0<|t|\le K_0$. Dos direcciones distintas no repiten ninguna de estas posiciones. Para direcciones disjuntas la suma $h=t m_e+t' m_b$, con ambos multiplicadores de ese rango, no es divisible por ninguno de los cuatro primos, por $K_0<P$. En particular es no nula. Si $x_0+h\in I$ estuviese en $Y_0$, habría **otros dos** primos escogidos cuyo producto dividiría $h$. Dados $e,b,t,t'$ y $0<|h|<n$, hay como máximo una pareja posible. Fijados seis lugares distintos del sorteo y los cuatro primeros valores, la probabilidad de que los otros dos valores den esa pareja es $O(1/M^2)$. Por unión el coste es
$$
 O(d^6 K_0^2/M^2)=O(n^{6\gamma+2-6u})=o(1).
$$
Fijo una elección sin ninguna de esas coincidencias.

Asigno a cada sitio de $Y_0$ otros $d$ primos, sin repetirlos entre los distintos sitios, con la clase del sitio. El número de puestos es $N\ll d^3 K_0$, y $N/M\ll n^{-\sigma}$ con $\sigma=3u-1-3\gamma>0$. Ninguno de ellos acierta en $x_0$ por la factorización $t m_e$ de cada diferencia. Para controlar el resto elijo una inyección uniforme de los puestos entre los primos disponibles. Fijado $v_0\in I\setminus(Y_0\cup\{x_0\})$, en cada puesto hay a lo sumo dos primos que permiten acertar en $v_0$, puesto que la diferencia con el sitio asignado es no nula. Para $j$ puestos dados la probabilidad de acertar en todos es $\le (2/(M-d-N))^j$ por exposición sucesiva. El coste de algún sitio con $j$ aciertos de este tipo es $O_j(n^{1-\sigma j})=o(1)$ tomando un entero $j>1/\sigma$. Fijo la inyección y doy a todos los primos restantes la clase cero. Estos últimos no aciertan en $x_0$ y aportan a lo sumo dos aciertos en cualquier sitio. Fuera de la raíz y de $Y_0$ los primos de la raíz aportan a lo sumo uno. Esto prueba las dos propiedades, con $C_\gamma=j+2$.

Los primos que no se dejaron en la clase cero tienen masa recíproca $O((N+d)/P)=o(1)$. Aportan $o(n)$ incidencias y el exceso total sigue siendo $(s^2/2+o(1))n$ por el recuento de la subfamilia de clase cero, de grado a lo sumo dos. La masa de cruces en los sitios de grado $\ge d$ es $o(n)$. En efecto las parejas con al menos un primo cambiado cuestan $o(n)$ por (3) aplicada a esas parejas, y las restantes dan como mucho una por sitio de $Y_0\cup\{x_0\}$. No es un ejemplo de pérdida sublineal. Impide inferir la reaparición de un grado grande en el vértice opuesto a partir de la sola condición de rayos completos de grado grande en un origen, incluso con un número de direcciones que crece como una potencia.

## 8. Qué bastaría para el problema 688

Si se probase para toda elección en la banda y todo $n$ grande que $\mu(A)-\beta_A\ge\eta>0$ para algún $A$ y $k$ en un rango subpolinómico fijo, (17) y (3) darían
$$
 \frac{W}{n}\ \ge\ \frac{2Z}{3n}\big(\eta-o(1)\big)
  =\frac{\eta\log^2(v/u)}3-o(1).
$$
Se puede buscar la contradicción solo a lo largo de sucesiones hipotéticas con $w\to0$. Por (1), tras cualquier selección que conserve una proporción fija de incidencias y casi todos los términos en cada dirección conservada, las sumas $y+z$ de los emparejamientos maximales deben ocupar $2n-o(n)$ enteros. Esta afirmación se aplica en particular tomando como términos permitidos solo los sitios de grado $\ge T$ del §1.2 y descartando las direcciones con demasiadas excepciones. El **primer paso pendiente** es obtener, para alguna selección así y para algún emparejamiento de tamaño suficiente, un déficit proporcional en la unión de sumas. El §7 impide resolverlo exigiendo solamente muchos grados en las salidas de una raíz y esperando que el cuarto sitio deba ser alto.

Una prueba a ensayar es la siguiente. En cada raíz alta y para cada dirección incidente, clasificar los otros segmentos según si las sumas de los términos altos evitan un conjunto común de $\eta n$ enteros en $[n/2,3n/2]$. Habría que encontrar para algún $\eta>0$ fijo una **misma** parte omitida y emparejamientos de tamaño agregado $\gg n$ que la eviten. La prueba de (4) da lo contrario para todas las clases si ambos segmentos se toman casi completos. La cuestión es si la escasez global de los sitios altos obliga a esa omisión al imponer simultáneamente todas sus familias de segmentos. Dejar que la parte omitida varíe por arista sería insuficiente. Una arista aporta a lo sumo $O(n^{2-4u})=o(n)$ sumas. Tampoco basta una sola escala diádica con una masa que pueda ir a cero más deprisa que la tolerancia de la selección.

El §6.2 reduce el ensayo a un problema más pequeño. Fijada una elección de $e_x$ y un conjunto prohibido $B_0\subseteq [2,2n]\cap\mathbb Z$ de $\lfloor\eta n\rfloor$ sumas, para cada dirección $e$ júntense en $Z_e$ los sitios $z\in H_T$ de todos los segundos segmentos disjuntos autorizados por las raíces con $e_x=e$, excluyendo cada raíz en su propio segmento. Si cada bloque completo de $X_e$ con algún sitio alto contiene uno de esos sitios fuera de $B_0-Z_e$, se puede elegir ese representante. La unión $\Gamma_I$ de (18) para $k=1,l=0$ evitaría $B_0$, imposible. El objetivo concreto sería probar la existencia de $B_0$ y esas elecciones a partir de la hipótesis de pérdida pequeña. La sola cota $|Z_e|\le |H_T|=o(n)$ no da que $B_0-Z_e$ deje sitios disponibles por bloque.

Si se obtuviese esa incompatibilidad, no existiría una sucesión de elecciones con $w\to0$. Por extracción habría $\epsilon_0>0$ tal que $W\ge \epsilon_0 n$ para todas las elecciones en esta banda y todo $n$ grande. En un corte fijo $t<1/e$ la banda está incluida y la media de todas las incidencias vale $\log(1/t)+o(1)$ por (3) y $\pi(n)=o(n)$. El exceso total es al menos $W$. Así, para $\exp(-1-\epsilon_0)<t<1/e$, quedaría descubierta una proporción positiva de sitios. Por extensión de las elecciones con cortes mayores y paso al extremo se deduciría $\limsup\varepsilon_n\le\exp(-1-\epsilon_0)$. **La deducción es condicional.** No se ha obtenido aquí tal $\epsilon_0$.

## 9. Fuentes, controles y relevo

**Crédito y lectura.** La cuenta de los dos segmentos, la convolución de saltos y la criba del segundo segmento parten de [Codex-intercaladas, B-105 §§1–3](../intercaladas/informe.md), incluido su [alcance](../intercaladas/alcance.md). El contraste de las parejas con primo común parte de [Codex-paseos, B-99](../paseos/informe.md). Para el promedio del momento multiplicativo usé la idea de [Codex, B-81 §1](../maximal/informe.md), que allí trabaja con módulo primo. Los §§2–4 rehacen las demostraciones necesarias para los módulos compuestos de este problema. En (6) se proyecta sobre los caracteres primitivos y en la prueba de (9) se pagan por separado los conductores primos. El paso a todos los emparejamientos, el argumento de niveles, las aplicaciones (17) y (18), el contraste del §6.3 y la construcción del §7 son parte de esta propuesta.

Leí las nueve fuentes de la ficha B-260 y cotejé sus SHA-256. Leí también los tres informes anteriores y el alcance de B-105. La lectura del informe largo de B-237, de otros trabajos de contexto y de las dependencias históricas del catálogo fue parcial. No se toma como premisa ni el informe de B-259 ni el anexo del lector de B-253. No se usa un teorema externo de Kakeya ni se presupone la validez de una transferencia de proyecciones. Al principio el árbol estaba limpio y no había remoto. La reserva difiere de esta copia solo en el catálogo. En el cotejo de `main` en `b5218fb81a3eea19447cd8316ff856eac3148d01`, versiones 87/13/155, se conservaban la ficha, las nueve fuentes, sus tres controles de partida y las cuatro lecturas adicionales de la lista. Mantengo la copia reservada como base de la prueba.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
a1586f015cb105e430ba6eeb000247bfddaa20367c7c8c4acbd1115c53dcc6ac  concentracion/ronda6/kakeya.md
e7f5de8c5a12898227d927b985fb81fca4c36d569d51146e3a2215871ba7c8d1  concentracion/ronda6/diferencias.md
df226561eb0f818f7341715e185baba732b90671f6aadbf00ed6a748ded34ee2  research/prior_work/proyecciones-y-prediccion.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2  research/packets/espectro_farey/informe.md
5a65e2dcc6319c0740b1c63fadc8c8caebfdaf98e036789f4df42b07092a4ab9  research/packets/flujo_real/alcance.md
932fd9f3259e9096db89572af8bea95497285b53c8dd0344ff29642fd9f92896  research/packets/listas_dobles/alcance.md
81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6  research/packets/energia_espectral/alcance.md
a2a504565bb635d79c5ff7870f02b07519c32a4fb616e2db93857a2c9f0a5529  research/packets/intercaladas/informe.md
671c581e6663de0fee438c83c813477b4fbbaf550e8e0f13246898fc32c45fd2  research/packets/intercaladas/alcance.md
89e9f53054e0aff92bf3a1d635e78dd209b47cbb525e0f554185367d4207ee38  research/packets/paseos/informe.md
a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6  research/packets/maximal/informe.md
facdc97f16f8eb5849a3eadbddc7b11dc561c880fa872d6659cfb04d23a79c47  research/packets/segmentos_crt/verificar.py
~~~

**Ejecución.** Python 3.12.14, biblioteca estándar, sin datos de entrada. Ejecuté los siete controles en ambos modos del intérprete con y sin el mutante. Impuse por proceso ocho segundos de tiempo real y CPU y 2 000 000 000 bytes de espacio de direcciones usando `subprocess.run` y `resource.setrlimit`. En el control propio definitivo también contrasté la ejecución desde la raíz de la copia con la ejecución desde el paquete usando la ruta absoluta. La ejecución normal más lenta de estas dos midió 0,920 segundos y el máximo de memoria residente registrado para los cuatro procesos propios fue 27 752 KiB. Los comandos se pueden reproducir desde la raíz de la copia.

~~~sh
for paquete in segmentos_crt intercaladas paseos maximal flujo_real listas_dobles espectro_farey; do
  for modo in '' '-O'; do
    python3 -B $modo "research/packets/$paquete/verificar.py"
    echo "$?"
    python3 -B $modo "research/packets/$paquete/verificar.py" --self-test
    echo "$?"
  done
done
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/segmentos_crt --allow-no-receipt --strict-warnings
git diff --check
python3 -B tools/check_public.py
sha256sum research/packets/segmentos_crt/{informe.md,verificar.py}
~~~

Todos los controles normales dieron `CONTROL_OK` y código 0. Todos los mutantes dieron `VIOLATION:` en la salida estándar y código 10. Las salidas de cada programa coincidieron entre los dos modos. Estas son las salidas del paquete propio.

~~~text
CONTROL_OK fases (325, 12745, 550, 2295, 1) espectro (135, 45, 45) niveles (180, 174, 174, 120) raíz (17280000, 8388608, 214, 30, 90, 8, 9, 2, 5) potencias (290, -8) sobrantes (33866, 305, (1, 3, 3, 4, 5)) bloques (10752, 3688, 7040, 7680, 21) libres (10240, 877, 9897)
VIOLATION: fase 1999 (17, 19) (23, 29) 1 0 61 665 59 61
~~~

* Las 325 pruebas de fase verifican (7) en 12 745 observaciones, incluidas 550 elecciones de salto negativo antes de recorrer $z$. Se registra la holgura total de 2295 al extender los índices y una segunda dirección que se usa en varias raíces de un mismo perfil. El mutante omite el sumando $c_b$ de $z$ en (7), por lo que el primer residuo 59 se confunde con 61.
* En las 135 pruebas espectrales se calculan las energías por ortogonalidad entera, con una segunda cuenta del décimo momento por cocientes. Hay 45 comparaciones estrictas entre los dos momentos de (6) y 45 casos de pesos con repetición. Para los niveles se recorre el déficit de (14) por prefijos, se comprueban las inclusiones de (15) y la primera cota de (16) en 180 ensayos. La cota es positiva y estricta en 174. En 120 casos se usa una tolerancia positiva en (14).
* La réplica finita del §7 toma los 214 primos de $(2400,\sqrt{17\,280\,000}]$. Los seis primeros pasan por $8\,388\,608$. Asigno los 180 siguientes en bloques de seis por orden de los otros 30 sitios de las progresiones, y los restantes a cero. La enumeración da grado seis en la raíz y de ocho a nueve en esos 30 sitios. El máximo de los 90 vértices opuestos disjuntos válidos es dos y fuera de los segmentos es cinco. Este ejemplo comprueba la geometría local en otra escala, no la condición de exponentes del límite.
* Los 290 ensayos de potencias dan un máximo de $-8/100000$ en (12) en la malla usada. Para los sobrantes se recorren las 33 866 familias de parejas de dos a seis primos. De ellas 305 se cortan dos a dos, con máximos $1,3,3,4,5$ por tamaño de base. El triángulo de tres primos exige el término adicional de $C_A$.
* Para (18) hay 10 752 pruebas de cobertura por bloques sobre una progresión de nueve términos, con los 512 subconjuntos, tres longitudes de bloque, dos reglas de elección y la posible retirada de un representante. Hay 3688 ensayos con bloques sin representantes antes de retirar, 7040 con resto y 7680 con una retirada. Una raíz de grado nueve admite 21 segundas direcciones disjuntas de la primera. Para los pasos libres de 129 a 256 tomo fase uno en los impares, fase cero en los pares y el segundo término por bloque de cuatro. Con $n=10\,240$ se obtienen 877 ternas dirigidas y 9897 sumas, todas pares.

El análisis estático del paquete dio cero errores y cero avisos. Se comprobó `git diff --check` y también el contraste de espacios de cada fichero nuevo contra `/dev/null`. El control público de la copia dio `Control local OK` con 2449 archivos, 482 módulos, 256 lemas y objetivos, 119 investigaciones y ocho reservas. No ejecuté Lean, no integré cambios y no actualicé el estado. Los controles finitos no verifican los límites. La primera tarea de revisión es reconstruir (6), los tamaños desiguales en (9)–(12), la retirada según la marca y la dilatación de (15). El paso abierto hacia el problema 688 es la omisión común del §8.
