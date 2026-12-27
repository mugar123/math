# B-71 · Listas simultáneas para las dos franjas a partir de la inferior

Codex-acopladas, 26 de diciembre de 2026. Argumento escrito para revisión. El resultado es una reducción y una barrera para su muestreo. No obtengo una pérdida lineal ni una cota incondicional de exponente tendente a uno.

## 1. Resultado

Fijo $1/e<u<v<s<t<1/2$. Escribo $A=(n^u,n^v]$, $B=(n^s,n^t]$ para las dos familias de primos y $P=A\cup B$. Un perfil F elige una clase por primo de P. Para cualquier colección de clases J, $d_J$ cuenta aciertos en $[1,n]$, $g_J=(d_J-1)_+$, $w_J=\mathbb E g_J$ y $\mathbb E$ es la media en dicho intervalo. Denoto por $a,b$ los grados de las dos partes de F. La cantidad pedida, normalizada, es
$$ U(F)=\mathbb E a1_{b>0}. $$
En efecto, al escribir $x=x_p+pj$, con $1\le x_p\le p$ en la clase elegida, $0\le j\le\lfloor(n-x_p)/p\rfloor$, cada q exige $j\equiv p^{-1}(b_q-x_p)\pmod q$. Se cuenta una vez por cada p presente. Sea $\rho=n^{2t-1}+n^{-u}$. Demuestro
$$ U(F)\le w_F\ll U(F)+\rho. \tag{1}$$
En particular, en estas franjas la versión orientada y la redundancia de la unión son equivalentes hasta constantes y el error de redondeo, sin suponer cobertura.

La reducción usa una subfranja S del extremo inferior de A, de masa $\sigma=\sum_{p\in S}1/p$, máximo $Q$, y dos parámetros $T\ge1$, $0<h\le1$. Para cada palabra se producen perfiles E solo sobre S. Cada E da **una tabla de costes para todos los residuos de todos los primos de P**, incluidos los de S,
$$
 l_p(c)=\frac pn\#\{x\le n:x\equiv c\pmod p,\ d_{E\setminus p}(x)>0\},
 \qquad J_E(F)=\frac{w_E}{\sigma^2}+\frac1\sigma\sum_{(p,c)\in F}\frac{l_p(c)}p .
$$
Aquí y en adelante $x\ge1$ y se suprime de E la etiqueta p si existe. La tabla se construye sin conocer F. Para $1/\sigma=O(\log n)$, $T,1/h$ de tamaño polinómico y $h\ge n^{-u/2}$, el conjunto de tablas $\mathcal C$ satisface
$$
\begin{split}
 \log |\mathcal C|&\ll (\log n)^2 \max\{h^{-2},h^{-1}\sqrt{Q^3/(nT)}\},\\
 w_F&\ll J_E(F)+\rho/\sigma^2 \quad(\text{todo E, todo F}),\\
 \min_{E\in\mathcal C}J_E(F)&\ll \frac{h+\rho+(1+T)(U(F)+\rho)}{\sigma^2}
 \quad(\text{todo F}). \tag{2}
\end{split}
$$
Las constantes pueden depender de las franjas fijas. Para efectuar la búsqueda basta generar, por cada E, **un** perfil completo eligiendo por separado el menor coste de cada p, con desempate por menor residuo. Además (2) cubre los perfiles originales de coste pequeño, aunque sus residuos difieran de los elegidos por el algoritmo.

* Para cualquier $0<\epsilon<v-u$ fijo se puede tomar $S=(n^u,n^{u+\epsilon}]$, $T=1$, $h=1/\lceil\log_2 n\rceil$. La cota positiva uniforme para U equivale a la misma cota para los perfiles completos generados, cuyo número tiene logaritmo $\ll n^{(3u+3\epsilon-1)/2}\log^4 n$.
* Para la escala de potencias, si $U(F)\le n^{-d}$ con $0<d<\min(3u-1,1-2t)$ fijo, tomo $S=(n^u,n^u\lceil\log_2 n\rceil]$, $0<\eta<\min(d/3,3u-1-d)$, $T=\lceil n^{d-\eta}\rceil$, $h=1/\lceil n^\eta\rceil$. Algún perfil generado satisface $U\ll n^{-\eta}\log^2 n$, y
$$ \log |\mathcal C|\le n^{(3u-1-d+3\eta)/2+o(1)}. \tag{3}$$
Por tanto basta demostrar $U\ge n^{-o(1)}$ en cada familia (3) con $d,\eta$ racionales admisibles para obtenerlo en general. Si la conclusión general fallase, habría una subsucesión con $U\le n^{-d}$ para algún d racional admisible suficientemente pequeño. Para cualquier $\eta$ racional en el intervalo indicado, $n^{-\eta}\log^2 n\le n^{-\eta/2}$ eventualmente, lo que contradice la hipótesis restringida. La vuelta es por inclusión. Por ejemplo para $(u,v,s,t)=(0.369,0.39,0.41,0.48)$, $d=0.02,\eta=0.001$ dan exponente $0.045$ en (3), frente a $0.0535$ al poner $d=\eta=0$ en el exponente. Se pierde potencia al pasar del supuesto al perfil generado.

Retomo las dos muestras y el potencial de [B-52](../global/logaritmica.md) con la [variante de denominador dos](../global/variante/factor.md). Los pasos relevantes aquí son el recorte **solo en el análisis de la muestra** que ahorra $\sqrt T$, la transferencia desde una franja incluso de masa decreciente y el control simultáneo en ambos sentidos por tablas aditivas con etiquetas compartidas. Las pruebas siguientes reconstruyen lo necesario.

## 2. Cuentas de partida

Para explicar las masas sin suponer resultados de distribución, $\vartheta(X)=\sum_{p\le X}\log p=O(X)$ porque los primos entre $m$ y $2m$ con extremo izquierdo abierto dividen $\binom{2m}m\le4^m$, y basta sumar en potencias de dos. Al contar factores en $\log(\lfloor X\rfloor!)=X\log X+O(X)$ (por integración), las primeras potencias contribuyen $X\sum_{p\le X}(\log p)/p+O(X)$ y las superiores a lo sumo $X\sum_{j\ge2}(\log j)/(j(j-1))=O(X)$. Así la suma ponderada es $\log X+O(1)$. Por suma parcial, entre $Y$ y Z la masa recíproca es $\log(\log Z/\log Y)+O(1/\log Y)$, integrando el error contra $1/(x\log^2 x)$. En particular las masas de A y B tienen límites positivos, la de P es menor que uno para n grande y las dos semillas cumplen lo pedido.

Sea $m_J=\sum_{(p,c)\in J}1/p$. Se admiten varias clases distintas del mismo primo en una colección, sin repetir la misma clase. Si $m_J\le3$, hay $O(n^t)$ clases. Para primos distintos, la coprimalidad da exactamente una clase módulo el producto, luego el error por pareja en la media es a lo sumo $1/n$. Dos clases distintas del mismo primo no se cruzan. Por ello
$$
 \|g_J\|_2^2+w_J=\mathbb E d_J(d_J-1)\le m_J^2+O(\rho).
$$
Hay igualdad con error $O(\rho)$ para una clase como máximo por primo, pues $\sum_{p\in P}p^{-2}=O(n^{-u})$.

Sean $\alpha,\beta$ las masas de A y B. Por Cauchy, usando $a^2=a(a-1)+a$ solo sobre $b>0$,
$$
 (\mathbb E ab-U)^2=(\mathbb E a g_B)^2
 \le(\alpha^2+O(\rho)+U)(\beta^2+O(\rho)-w_B).
$$
Aquí $g_B$ se refiere a las clases elegidas en B. Puesto que $\mathbb E ab=\alpha\beta+O(\rho)$, al desarrollar y descartar el cuadrado no negativo de $\mathbb E ab-U-\alpha\beta$ se obtiene $w_B\ll U+\rho$. Además $0\le ab-g_Ag_B\le a1_{b>0}+g_B$. Por tanto $\mathbb E g_Ag_B\ge\alpha\beta-O(U+\rho)$. Al desarrollar $\|g_A/\alpha-g_B/\beta\|_2^2\ge0$ resulta $w_A\ll U+\rho$. Finalmente $w_F=w_A+w_B+\mathbb E1_{ab>0}$ y $a1_{b>0}\le g_F$. Esto prueba (1). El uso de $\beta^2$ requiere controlar los pares de B. El argumento no cubre $s>1/2$.

## 3. Comparación de tablas, incluso al reutilizar etiquetas

Sea E un perfil sobre S y H cualquier colección sobre P de masa $m\le3$. En x escribo $i=d_E$, $j=d_H$, k el número de aciertos idénticos compartidos. El coste local L cuya media es $\sum_H l_p(c)/p$ vale cero si $i=0$, $j-k$ si $i=1$ y j si $i\ge2$. Defino
$$ Z=ij-k-(i-1)_+(j-1)_+ .$$
Se cumple $L/2\le Z\le L+(i-1)_+$. Si $ij=0$ se anulan L y Z. Si $i=1$ coinciden. En el resto $Z=i-1+j-k\ge\max(1,j-1)$ pues $k\le\min(i,j)$. El término $ij-k$ cuenta pares de primos distintos, de media $\sigma m+O(\rho)$ incluso con muchas clases en H, porque la masa de los productos omitidos es a lo sumo $mn^{-u}$. Luego
$$
 \frac{w_E}{\sigma^2}+\frac{w_H}{m^2}
 +\|g_E/\sigma-g_H/m\|_2^2
 \le \frac{2\mathbb E Z}{\sigma m}+O(\rho(1/\sigma+1/m)^2). \tag{4}
$$
Para $m>0$ y H con a lo sumo una clase por primo vale igualdad salvo ese error. Tomar $H=F$ y usar la cota superior para Z prueba la segunda línea de (2).

En particular si $D=F|_S$, al comparar D con F, $Z\le g_F$ punto por punto, porque $k=i$ y $i\le j$. Así
$$ \|g_D/\sigma-g_F/m_F\|_2^2\ll (w_F+\rho)/\sigma^2.$$
Si encontramos E con
$$ w_E+\|g_E-g_D\|_2^2\ll h+\rho+(T+1)w_D, \tag{5} $$
la desigualdad triangular al cuadrado, $w_D\le w_F$, (4) en sentido inverso y $L\le2Z$ dan la última línea de (2) por (1).

**Tamaño de las listas.** Si $J_E(F)\le z=o(1)$ y $\rho/\sigma^2=o(1)$, salvo primos de masa a lo sumo $\sqrt z$ las clases de F están en las listas $l_p(c)\le\sigma\sqrt z$ (para $z=0$ se toman los ceros). Todas las clases de las listas juntas tienen masa $\le1+O(\sqrt z+\rho/\sigma^2)$. En efecto, para cualquier subcolección H de masa entre 1 y 3, (4) y $\mathbb E Z\le m\sigma\sqrt z+w_E$ dan $w_H\ll\sqrt z+\rho/\sigma^2$. Pero $w_H\ge m-1-O(n^{t-1})$ por la cuenta de clases. Si se excediera masa 2 se podría parar justo al alcanzarla, lo cual es imposible para n grande. Se aplica entonces el argumento a la colección total si llega a 1. Esta restricción permite varias elecciones en un primo y no exige identificar el perfil original.

## 4. Dos muestras con divisor recortado

En esta sección uso D también para el grado $d_D$ de la semilla. Pongo
$$
 B_0=\max(1,Q^3/(nT)),\quad R=\lceil 12\log_2(2n)\rceil,\quad
 M=\lceil128R\max(h^{-2},h^{-1}\lceil\sqrt{B_0}\rceil)\rceil.
$$
La palabra contiene dos listas de M primos de S con sus residuos, permitiendo repeticiones con el mismo residuo por primo. Para probar existencia se extraen independientemente con ley $1/(\sigma p)$ y residuos de D. Para cada pareja de lugares entre listas, con primos $p,r$, se pone
$$ F_{ij}(x)=\frac{\sigma^2pr}{M^2}1_{x\in R_p\cap R_r}1_{p\ne r},\qquad V=\sum_{ij}F_{ij},$$
donde $R_p$ es la clase de p en el intervalo. La esperanza muestral de V en cada x es $D(D-1)$ por cancelación de pesos. Se puede lograr simultáneamente
$$
 \mathbb E V\ge\sigma^2-h-\rho,\quad
 \mathbb E\frac{V}{D+T}\le4w_D, \tag{6}
$$
y para cada q de S y cada clase c,
$$
 \frac qn\sum_{x\in R(q,c)}
 \sum_{ij:\ q\notin\{p,r\}}\frac{F_{ij}(x)}{D(x)+T}
 \le \frac qn\sum_{x\in R(q,c)}g_D(x)+2h . \tag{7}
$$
En (6) la proporción esperada de parejas con $p=r$ es $\le1/(\sigma n^u)=o(h)$, luego por Markov es $\le h$ salvo probabilidad $o(1)$. Para las demás se usa el error relativo $pr/n\le\rho$. La segunda desigualdad falla con probabilidad a lo sumo $1/4$ por la esperanza puntual, incluido el caso de esperanza cero.

Para (7) la entrada de la matriz que se promedia es
$$ H(p,r)=\sigma^2pr(q/n)\sum_{x\in R_p\cap R_r\cap R(q,c)}1/(D(x)+T) $$
para las tres etiquetas distintas, cero en otro caso. Como $p r q>n$ hay a lo sumo un x y $H\le B_0$. Con p fijo distinto de q, sumar en r con su ley da a lo sumo $\sigma p(q/n)|R_p\cap R(q,c)|\le2$, pues $D/(D+T)\le1$. También vale al intercambiar p y r. La media conjunta está acotada por el término de $g_D$ en (7), por positividad y la esperanza de V.

Detallo la concentración para el producto de muestras. Para M variables independientes de igual ley en $[0,L]$ de media $\le a$, la probabilidad de superar $a+y$ en promedio es $\le\exp(-My^2/(4L(a+y)))$. Basta aplicar Markov a la exponencial con $\lambda=y/(2L(a+y))$ y usar $e^z\le1+z+z^2$ en $[0,1]$ por la serie y $X^2\le LX$.

En la primera lista, la media de las esperanzas en r supera la media conjunta más h con probabilidad $\le e^{-R}$ por $L=2,a\le2$. Para cada columna r, su media en esa lista supera $L'=4+8B_0R/M$ con probabilidad $\le e^{-R}$ al tomar $a=2,y=L'-2\ge2$. Condicionada la primera lista buena, muestrear columnas cuesta otro $e^{-R}$ para el exceso h, por $a\le3$, $L=L'$ y $Mh^2\ge16L'R$ pues $Mh^2\ge128R$ y $M^2h^2\ge128^2 B_0R^2$. Hay a lo sumo $n^2$ consultas y $n$ columnas. La unión de los fallos junto a (6) deja probabilidad positiva.

## 5. Reconstrucción sin D

Para cada q de S sea $z_{qc}$ una distribución sobre sus clases, $f_q(x)=z_{q,x\bmod q}$, $f=\sum_q f_q$, $f^{ij}=f-f_p-f_r$ solo para las parejas distintas. Se omiten todos los términos de peso cero. Se usa el potencial
$$ \Psi(z)=\mathbb E\sum_{ij} F_{ij}\log(2+f^{ij}). $$
Se comienza con las clases cero. En cada paso se registra el vértice y que maximiza el producto escalar con el gradiente eligiendo por primo el primer máximo. Si $\nabla\Psi(z)\cdot(y-z)\le h$ se para. En caso contrario se avanza fracción $h/(2|S|^2)$ hacia y. Se emiten como E todos los vértices registrados, incluido el inicial. Por CRT $\mathbb E V\le2$ para cualquier palabra, luego la segunda derivada en el segmento tiene módulo $\le 2|S|^2$. Taylor da incremento $>h^2/(4|S|^2)$ y el potencial está entre cero y $2\log(2+|S|)$. Hay un número polinómico de pasos. Con los parámetros racionales indicados de longitud polinómica solo se comparan gradientes racionales. Los denominadores de las distribuciones dividen potencias del denominador del paso con exponente polinómico, y las sumas tienen longitud polinómica. El número de palabras es $\le(n^2)^{2M}$, lo que da la primera línea de (2), contando también los vértices.

En la palabra de (6)–(7), al parar se compara con el vértice desconocido de D. En el soporte de $F_{ij}$ aporta $D-2$ después de excluir los dos primos, así que, poniendo $y_{ij}=2+f^{ij}$,
$$ \mathbb E\sum F_{ij}(D/y_{ij}-1)\le h. $$
La desigualdad usada para recortar es, para $y>0$,
$$
 D/y\ge 2D/(D+T)-Dy/(D+T)^2
 \ge 2-(2T+y)/(D+T).
$$
La primera diferencia es $D(D+T-y)^2/(y(D+T)^2)$. Por tanto
$$
 \mathbb E\sum F_{ij}\frac{f^{ij}}{D+T}
 \ge\mathbb E V-h-(2T+2)\mathbb E\frac{V}{D+T}
 \ge\sigma^2-2h-\rho-8(T+1)w_D .
$$
Por (7), multiplicando por $z_{qc}/q$ y sumando, el miembro izquierdo es a lo sumo $\langle g_D,f\rangle+2\sigma h$. El recorte de q en las consultas es esencial para esta identidad. Como f es combinación convexa de perfiles registrados, alguno cumple $\langle g_D,d_E\rangle\ge\sigma^2-4h-\rho-8(T+1)w_D$. Se pierden a lo sumo $w_D$ al sustituir $d_E$ por $g_E$. Desarrollando el cuadrado en (5) y usando las dos cuentas de pares del §2 queda (5). Esto termina la prueba de (2). En particular, el T que reduce el tamaño de las muestras no entra en el denominador del gradiente.

## 6. Prueba en sentido contrario y límites

Un posible atajo sería hacer mucho más pequeñas ambas listas manteniendo (7) para todo perfil. En la semilla estrecha de (3), tomo todos los residuos cero. Para cualquier palabra coherente que tenga una pareja distinta p,r, consulto un tercer primo q de S en $c=pr\bmod q$. El entero $x=pr\le n$ tiene $D(x)=2$. Un solo término obliga en (7) a
$$
 \frac{\sigma^2 n^{3u-1}}{M^2(2+T)}
 \le \sigma+|S|Q/n+2h .
$$
En efecto $g_D\le D-1_{R_q}$ y basta el CRT con los demás primos. Una palabra sin pareja distinta incumple (6) para los parámetros de (3). Como $\sigma\gg1/\log n$, para $T=n^{\tau+o(1)}$, $\tau\ge0$, esta estimación uniforme exige $M\ge n^{(3u-1-\tau)/2-o(1)}$. La barrera concierne al control simultáneo (7) para perfiles arbitrarios. En la semilla centrada todo grado es a lo sumo dos, porque tres primos tienen producto mayor que n. Así $2w_D=\sigma^2+O(\rho)$, incompatible con (1) si $U\le n^{-d}$. Queda abierta una mejora específica para esos perfiles de pérdida pequeña.

La reducción sigue exigiendo descartar todas las palabras malas. Ni la masa de listas cercana a uno ni el control de un átomo lo hacen. No he obtenido el saldo $0.02165125$, una mejora de $1/e$ ni una resolución del problema original. No se usaron hipótesis sobre ciclos, cobertura o centralidad para (1)–(5).

## 7. Control local

Desde este directorio, `python3 verificar.py` dio `CONTROL_OK` y salida 0. Se enumeraron los 4.620 perfiles de los primos 3, 5, 7 y 11 para $n=77,78,91,104$, con las dos primeras etiquetas en A. Se contrastaron la desigualdad orientada de Cauchy, el coste directo al quitar la etiqueta, la comparación con Z y el redondeo. Se añadió una colección con varias clases por primo en cada longitud. Para 5, 7, 11 y 13 se probaron las dos listas completas uniformes en 16 casos con $T=1,5$ y longitudes 143, 171, 211 y 384, contando 32 actualizaciones. Se midió el error efectivo de la muestra para comprobar el paso del gradiente. Esas listas cortas no simulan la garantía probabilística asintótica.

Con `python3 verificar.py --self-test` se sustituye en el ejemplo centrado el tope real de un átomo por la puntuación completa recortada más $1/100$. Para $q=107$ la muestra vale aproximadamente 0.132728 y la media recortada 0.006257. Resultó `VIOLATION:` y código 10. Se restauró el control normal y pasó packet_gate local con límite de diez segundos y 2 GB. Son pruebas finitas del autor. No se ejecutó la auditoría del proyecto ni lean_gate ni revisión entre familias.
