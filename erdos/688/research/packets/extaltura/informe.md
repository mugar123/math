# C-25 · Altura exterior y tramo inferior libre

Codex-Orca C-25, 26 de diciembre de 2026. Argumento del autor para revisión. Sin Lean ni revisión independiente de esta extensión.

## Resultado

Sean $L=\log n$, $t=\log L$, $\rho(u)=1/L$ con $\rho$ de Dickman, $r=1/u$ e $y=n^r$. Para cada primo $y<p\le n$ se elige una clase de posiciones en $[1,n]$ y $h$ cuenta las posiciones en ninguna clase. Sea $b$ entero exterior, $a=-b$ si $b<0$ y $a=b-n-1$ si $b>n$. Supongamos $nL\le a\le n^A$. Defino
$$
 S(A)=\begin{cases}
 1/2-A/4 & 1<A<5/3,\\
 1/2-11A/40 & 5/3\le A<12/7.
 \end{cases}
$$
Para todo **$0<s<S(A)$ fijo**, si las clases de $n^s<p\le n/4$ son las de $b$, uniformemente en el resto de las elecciones y en $a$ se obtiene
$$
 h\gg_{A,s}\frac nL\frac tu,\qquad h/(n/L)\longrightarrow\infty .
$$
El límite izquierdo de $S$ en $5/3$ es $1/12$, su valor allí es $1/24$ y su límite en $12/7$ es $1/35$. Es el supremo obtenido con los niveles citados y el criterio de criba usado aquí. No se afirma optimalidad para el problema ni se incluye la igualdad. No se trata $a<nL$ ni se resuelven las preguntas generales de Erdős 688.

## Entrada externa y niveles uniformes

Uso J. Thorner, *A variant of the Bombieri-Vinogradov theorem in short intervals with applications*, arXiv:1405.5486v6, p. 2, (1.4) y párrafo posterior. Cotejé la copia local thorner.pdf de /workspace/scratch/round14/literatura con extracción en modo raw. Thorner atribuye el siguiente resultado incondicional a N. M. Timofeev, referencia [21], Izv. Akad. Nauk SSSR Ser. Mat. 51 (1987), 341–362, 447. No he cotejado el original ni reproducido su prueba.

Para constantes fijas $D>0$, $0<\delta<5/12$, $0<\theta<c-\delta$ y $Y\ge x^{1-\delta}$ se tiene
$$
 \sum_{d\le x^\theta}\max_{(j,d)=1}
 \max_{0<w\le Y}\max_{x/2\le N\le x}
 \left|\sum_{\substack{N<m\le N+w\\m\equiv j\bmod d}}\Lambda(m)
       -\frac w{\varphi(d)}\right|
 \ll_{\delta,\theta,D}Y(\log x)^{-D},
 \quad
 c=\begin{cases}
 1/2&\delta<2/5,\\
 9/20&2/5\le\delta<5/12.
 \end{cases} \tag{1}
$$
Aquí $\Lambda$ es la función de von Mangoldt. El nivel $1/2-\delta$ en toda la banda hasta $1/2$ figura como predicción bajo la hipótesis de densidad. No lo uso fuera de su primer tramo probado. En particular, el segundo tramo lleva $9/20-\delta$, con el extremo $2/5$ incluido.

Para $k$ impar, $1\le k\le L$, tomamos $x=a/k$, $Y=n/k$, $N=x$, $w=Y$, $\alpha=\log_n x\in[1,A]$. Fijamos $c=1/2$ si $A<5/3$ y $c=9/20$ en otro caso. Este último valor también es admisible como debilitamiento para $\delta<2/5$. Sea $\delta_* = 2/5$ o $5/12$ respectivamente. Con
$$
 T=1-(1-c)A=2S(A),\quad 2s<H<T,\qquad
 0<\eta\le\min\left(\frac{\delta_*-(1-1/A)}2,\frac{T-H}6\right)
$$
partimos $[1,A]$ desde arriba en franjas $[B-\eta,B]$ con $B=A,A-\eta,\ldots>1$, recortando la última. Para la franja de $\alpha$ usamos
$$
 \delta=1-1/B+\eta,\qquad \theta=c-\delta-\eta .
$$
En efecto $0<\delta<\delta_*$ y $B\theta=1-(1-c)B-2B\eta>0$. Como $\theta<1/2$,
$$
 \alpha\theta\ge T-(2A+1/2)\eta>H,\qquad
 x^{1-\delta}\le n^{1-B\eta}\le n/L\le Y
$$
eventualmente. Así (1) cubre todos los $d\le n^H$ con constantes uniformes por finitud de la partición. No se varía un parámetro de Timofeev continuamente con $n$. Una altura límite $\alpha=A$ con $k=1$ exige $\delta\ge1-1/A$ en esta aplicación, lo que explica el salto y la restricción estricta en el nivel. Tampoco se necesita decidir a qué lado del salto cae cada $a/k$ cuando $A\ge5/3$.

## Potencias y clases

Escribo $I_k=(x,x+Y]$. Para cada módulo y clase, la masa de potencias propias de primos en $I_k$ es $O_A(n^{A/2}L^2)$, contando hasta $2n^A$ con exponente entre 2 y $\log_2(2n^A)$ y peso a lo sumo $\log(2n^A)$. Por tanto sustituir $\Lambda$ por el peso **no negativo** $\log q$ solo en primos cuesta a lo sumo $O_A(n^{H+A/2}L^2)$ en la suma de máximos. Como $H<T\le1-A/2$, se absorbe en $O_{A,s,D}(Y L^{-D})$ incluso para $k$ máximo. En adelante usamos (1) con estos pesos y el mismo principal, incluido $d=1$.

Por [C-14, §2](../frontera_centro/informe.md) con [su alcance](../frontera_centro/alcance.md), $u\sim t/\log t$, de modo que $L<y<n^s<n/4$ eventualmente, $3^u=L^{o(1)}$ y $t/u\to\infty$. Toda distancia $kq$ con $q$ primo de $I_k$ cumple $q>x\ge n$. El primo $q$ es el único factor primo mayor que $y$ y ningún primo del tramo forzado divide $kq$. Las parejas producen posiciones distintas, también entre diferentes $k$.

La posición es $i=b+\sigma kq$ con $\sigma=1$ a la izquierda y $-1$ a la derecha según dónde esté $b$. Una clase $c_p$ para $y<p\le n^s$ prohíbe
$$
 q\equiv \sigma(c_p-b) k^{-1}\pmod p .
$$
La inversa existe porque $k<y$. Si sale cero, el acierto es imposible para esos primos $q$. Podemos añadir en su lugar una prohibición ficticia no nula y contar un subconjunto. Así todos los prefijos usan el intervalo completo desde **después de $y$** y todas las clases simultáneas son reducidas por el teorema chino de los restos.

## Criba y coste agregado

Uso solo la construcción de polinomios de [C-19, §§3–5](../nivel/informe.md), con [las precisiones de NS](../nivel/alcance.md). La distribución de su familia de productos se sustituye aquí por (1). En la escala de exponentes de $n$ la raíz inferior tiene nivel $H$ y prefijo hasta $v=s$. Escribo $j$ para el nivel restante, $\lambda=301/200$, y $f,F$ para las funciones normalizadas de C-19. Las medias de referencia son
$$
 D_j(v)=\frac rv f((j+\lambda r)/v),\qquad
 U_j(v)=\frac rv F((j+\lambda r)/v).
$$
Verifico el alcance de la recursión para este cambio de escala.

* Siempre $r\le v\le s<1/4$, $0\le j\le H<1/2$. En rama inferior se requiere $j\ge v$, cierto al inicio. Si $j+\lambda r\le2v$ se devuelve cero. En los demás casos se resta de 1 cada indicador de primer acierto en $p$ usando una mayoración del prefijo abierto anterior, de nivel $j-z\ge0$ con $z=\log_n p\in(r,v]$.
* En rama superior con $j>2v$ se resta usando la cota inferior de nivel $j-z\ge z$, con lo cual se conserva la condición inferior. Para $j\le2v$ se usa el cuadrado de Selberg con divisores hasta $n^{j/2}\le n^v$, incluso si solo entra 1. El parámetro $j/(2r)$ es a lo sumo $s u$ y se aplica la estimación de C-19 §4. Los cortes abiertos permiten omitir el último primo. Cada producto de indicadores tiene módulo a lo sumo $n^H$ tras incorporar sus ancestros.
* En las dos ramas que integran la identidad de primer acierto se tiene $(j+\lambda r)/z>2$, así que el argumento desplazado supera 1. Las estimaciones de variación de C-19 §5 valen en todo el rango. El error local $O(u^2/L)$ en media se suma con factor a lo sumo $\prod_{y<p\le n^s}(1+1/(p-1))\ll_s u$ por Mertens. Los módulos tienen a lo sumo $Hu\le u$ factores. Para cada módulo la longitud de la lista decreciente de ancestros determina sus factores mayores y el cuadrado final cuesta a lo sumo $4\cdot3^{\omega(d)}$ por coeficiente. De aquí el máximo $O((u+1)3^u)=L^{o(1)}$ del polinomio agrupado.

En el modelo independiente la probabilidad por primo es $1/(p-1)$ y cada monomio tiene media $1/\varphi(d)$. La media del polinomio inferior es al menos
$$
 \frac rs f((H+\lambda r)/s)-O_s(u^3/L)\gg_{A,s}r
$$
porque $H/s>2$ es fijo, $f$ es creciente en sentido amplio y positiva después de 2, y $u^4=o(L)$. Se puede fijar $H=(T+2s)/2$. La desigualdad puntual se multiplica por $\log q\ge0$. Al evaluar el polinomio se paga (1) una sola vez por $k$ tras agrupar, pues el residuo para $d$ está fijado por sus factores. Con $D=5$ el coste total ponderado es
$$
 \ll_{A,s} L^{-5+o(1)} \sum_{k\le L,\ k\ {\rm impar}} n/k
 \ll_{A,s} nt L^{-5+o(1)}=o(ntr).
$$
No hay un coste por cada nodo aplicado al error aritmético. El principal sumado es $\gg_{A,s} ntr$ por $\sum_{k\le L,\ k\ {\rm impar}}1/k=t/2+O(1)$. Dividiendo por $\log(2n^A)$ quedan $\gg_{A,s}ntr/L$ posiciones. Todas tienen paridad opuesta a $b$. Por [C-18](../exterior/informe.md) y [su alcance](../exterior/alcance.md), cada primo de $(n/4,n/2]$ cubre a lo sumo dos y cada uno de $(n/2,n]$ a lo sumo una, por separación de $2p$. El coste es $(1+o(1))n/L$ por el teorema de los primos. Esto prueba la cota.

## Frontera y controles

Con $s=T/2$ ningún $H<T$ fijo activa la rama inferior inicial para todo $n$ grande. Aun si se dispusiera de $H=T$, el principal de referencia sería de orden $r^2$ por $f(2+\epsilon)=\log(1+\epsilon)/(\ell(2+\epsilon))$ cerca de 2. Con esta lista de $k$, $t/u^2\to0$. El margen de C-19 en el extremo no basta para la divergencia pedida. Bajo la predicción de densidad citada en Thorner, el mismo argumento daría $s<1/2-A/4$ también en la segunda banda, tomando $\delta_*=1/2$ y $c=1/2$. Esa extensión es condicional.

El control verificar.py usa aritmética exacta para decidir. Ensaya siete alturas a ambos lados del salto y en él, con $s=0,49T$, y todos los intervalos de la partición elegida. Recorre 67 704 nodos de prefijos discretos con $r$ como unidad, niveles iniciales de 3 a 24 y $1\le v<j/2$. En $n=100,103,128$, $a=5n,5n+1,n^2$, umbrales de prueba $K=y=5$, $Z=13$ y ambas orientaciones agota 18 018 configuraciones de clases inferiores, incluidos ceros. Comprueba los intervalos, la disjunción, las inversiones y el primer acierto. Estos ejemplos prueban la implementación en ese dominio finito. No verifican las estimaciones analíticas ni la prueba asintótica.

El control normal emitió CONTROL_OK con código 0 dentro de 10 segundos y 2 GB. Con --self-test se fuerza la primera rama en $5/3$ y se obtiene «VIOLATION: rama sin holgura 5/3 1/2 0» con código 10. El recibo gate0_receipt.json registra el control normal.
