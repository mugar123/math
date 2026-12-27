# B-117 · Déficit de cobertura sobre un conjunto de primos de la mitad superior

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión. Este documento incluye los datos que permiten añadir los demás primos en B-118.

## 1. Enunciado

Escribimos $[n]=\{1,\ldots,n\}$. Dados $H\subseteq[n]$ y un conjunto de primos $P\subset(n/2,n]$, sea $I_P(H)$ el máximo de puntos de $H$ cubiertos eligiendo una clase de residuos por primo. Si para cada primo se puede repartir una unidad de masa entre las clases, sea $F_P(H)$ el máximo de $\sum_{x\in H}\min(1,d_x)$, con $d_x$ la suma de las masas incidentes en $x$. Usamos logaritmos naturales.

**Proposición.** Para todo $n$ suficientemente grande, con
$$
 g=\lfloor n\exp(-20\sqrt{\log n})\rfloor,
$$
existen $S\subset [0{,}60n,0{,}625n]$ formado por $5g$ primos y un conjunto $H$ de $9g$ puntos tales que $F_S(H)=9g$ e $I_S(H)=8g$. Todos los primos de $S$ son congruentes entre sí módulo $M=\lceil(\log n)^{2/3}\rceil$.

## 2. Muchas parejas de progresiones con pasos fijos

Sean $L=\log n$, $\ell=\log L$, $E=\exp(\ell^{13})$, $\Delta=n/E^4$. En particular $\log E=o(\sqrt L)$. Por el teorema de los números primos, alguna clase $r$ módulo $M$ contiene un conjunto $A$ de $\gg n/(ML)$ primos en el intervalo indicado. Aplicamos el [teorema 1.2 de Kelley y Meka](https://arxiv.org/pdf/2302.05537v6#page=2) a $A\subseteq[n]$. Para densidad al menos $2^{-d}$ garantiza $n^2 2^{-O(d^{12})}$ ternas ordenadas $x+y=2z$. Aquí $d=O(\ell)$, de modo que, tras eliminar a lo sumo $n$ ternas constantes y ordenar los extremos, quedan al menos $n^2/E$ progresiones $(p,p-h,p-2h)$ con $h>0$.

Cauchy aplicado a los grados de $p$ da al menos $n^3/E^2$ ternas $(p,h_1,h_2)$ que soportan dos progresiones. Descartamos las ternas en que dos entradas de la lista
$$
 \mathcal C=(0,-h_1,-2h_1,-h_2,-2h_2)
$$
disten menos de $\Delta$, incluidas las coincidencias. Para cada uno de los diez pares, fijar $p$ y uno de los pasos deja $O(1+\Delta)$ opciones para el paso con coeficiente no nulo en la diferencia. Se pierden $O(n^2(1+\Delta))=o(n^3/E^2)$ ternas. Hay a lo sumo $n^2$ parejas de pasos, así que para alguna pareja fija quedan al menos $n/(2E^2)$ bases $p$ con $p+c\in A$ para todo $c\in\mathcal C$. Los pasos son múltiplos de $M$ y $0<h_j\le n/80$.

## 3. Selección de una esfera

Sean $k=\lfloor\sqrt L\rfloor$ y $B$ el mayor impar que no supera $(\Delta/(1000M))^{1/k}$. Ponemos $N=B^k$ y $W=MN$. Puesto que $\log B=(1+o(1))\sqrt L$ y $k/B=o(1)$, se tiene $W\sim\Delta/1000$ y $W\le\Delta/1000$. La aplicación
$$
 D(v)=\sum_{j=0}^{k-1}v_jB^j
$$
es lineal sobre los enteros. Sobre el cubo de cifras equilibradas $|v_j|\le (B-1)/2$ es una biyección con los enteros de $[-(N-1)/2,(N-1)/2]$. Esto se sigue reduciendo sucesivamente módulo $B$ y contando.

Para cada base $p$ de la sección anterior y cada vector con $|v_j|\le\lfloor B/20\rfloor$ formamos $a=p-MD(v)$. Los vectores admisibles son al menos $N12^{-k}$ para $B$ grande y $|MD(v)|<W/10$. Solo hay $O(n/M)$ posibles $a$ pues $a\equiv r\bmod M$. Para algún $a$ se obtienen $\gg W E^{-2}12^{-k}$ bases distintas. Restringimos a un valor común $s=\|v\|_2^2$ entre a lo sumo $1+kB^2$ opciones. El número de bases restantes es al menos
$$
 \gg \frac{W12^{-k}}{E^2(1+kB^2)}
   =n\exp\big(-(\log 12+2+o(1))\sqrt L\big).
$$
Elegimos $g$ de ellas, $p_i=a+MD(v_i)$. Escribimos $a_c=a+c$. El conjunto $S$ consta de los $p_i+c$ para $1\le i\le g$ y $c\in\mathcal C$. Son distintos porque los cinco centros $a_c$ distan al menos $\Delta$ y cada una de las cinco familias está a distancia inferior a $W/10$ de su centro.

## 4. Dos ciclos por base

Sea $t_1,t_2$ cualquier pareja de etiquetas distintas módulo $M$ y elíjase $z_j\in[n/10,n/10+M]$ entero de residuo $t_j$. Por cada $i$ y cada $j=1,2$ escribimos $x=z_j+MD(v_i)$ y tomamos
$$
 X_{ij}=\{x,x+h_j\},\qquad Y_{ij}=\{x+p_i-h_j,x+p_i\}.
$$
Los primeros puntos están en $[0{,}09n,0{,}13n]$, los segundos en $[0{,}68n,0{,}74n]$ para $n$ grande. En cada mitad son distintos por la separación entre las dos etiquetas, la inyectividad de $D$, y la separación de los desplazamientos por $h_j\ge\Delta$ frente al ancho $O(W)$.

Una diferencia de $S$ exige que los dos extremos pertenezcan al mismo tipo $j$ porque sus residuos han de diferir en $r$. Dentro de ese tipo, la diferencia de un punto alto de índice $b$ y uno bajo de índice $i$ es
$$
 a_c+M D(2v_b-v_i),\qquad c\in\{0,-h_j,-2h_j\}.
$$
No puede corresponder a otra familia de $S$, por la separación de los centros. Si coincide con $a_c+M D(v_d)$, las cifras son equilibradas, por lo que $2v_b=v_i+v_d$. La igualdad de las tres normas fuerza $v_i=v_b=v_d$ por convexidad estricta del cuadrado de la norma. Solo quedan, en cada bloque, los dos ciclos de cuatro vértices y sus colores, dados por las matrices
$$
 \begin{pmatrix}p_i-h_j&p_i\\p_i-2h_j&p_i-h_j\end{pmatrix}
 \quad(j=1,2).
$$

## 5. Cuentas exactas

Añadimos $g$ puntos distintos en $[0{,}45n,0{,}55n]$. Son aislados para $S$ porque su distancia a cualquier punto de $[n]$ es inferior a $0{,}60n$. Hay espacio pues $g=o(n)$.

Una clase por primo alto contiene a lo sumo dos puntos de $[n]$, y si son dos su diferencia es el primo. Si $\nu$ es el máximo número de pares disjuntos con diferencias en $S$ distintas entre sí, entonces $I_S(H)=\min(|H|,|S|+\nu)$. Para la cota superior se asigna cada acierto a un solo primo. Los primos con dos aciertos asignados forman tales pares. Para la inferior se eligen las clases de los pares y se asigna cada primo restante a un punto aún libre mientras lo haya.

En un ciclo, usar dos pares disjuntos de distinto color requiere el color $p_i$. Los dos ciclos del mismo índice comparten ese color, por lo que dan a lo sumo tres pares en total. Se alcanzan tres con $p_i,p_i-2h_1$ en el primero y $p_i-h_2$ en el segundo. Así $\nu=3g$ e $I_S(H)=8g$. Para el recubrimiento fraccionario, cada arista recibe media unidad de masa en su clase. Cada punto de ciclo recibe una unidad, cada color usa a lo sumo una unidad y por índice sobran dos medias unidades en los colores $p_i-2h_1,p_i-2h_2$. Se destinan al punto adicional correspondiente. Esto da $F_S(H)=9g$.

La elección de $H$ es libre. Esta proposición no identifica estos puntos con los huecos de la criba del problema de Erdős.
