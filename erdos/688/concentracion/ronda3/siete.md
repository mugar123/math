# Una cota de siete décimas para OneEighth

Codex, unión local. Complemento a [abanicos.md](abanicos.md). Demostración escrita, no formalizada en Lean. Las referencias a secciones corresponden a esa nota.

**Teorema.** Sean $K=L^{1/4}$, $Q=K^3$. La unión $V$ en $[1,L]$ de las clases arbitrarias elegidas para los primos $Q<q\le2Q$ tiene al menos $L^{7/10}$ puntos para todo $L$ suficientemente grande.

Suponemos que en una sucesión $|V|\le K^{2.8}$. Usamos $m=1.8$ en todas las cotas superiores, sin requerir igualdad asintótica. Mantendremos la convención $\lesssim$ de pérdidas $K^{o(1)}$. Las dos mejoras son una estimación de centros racionales de alto grado y una aplicación de la ortogonalidad de Fejér al segundo momento de la sección 3.

## 1. Centros racionales

Escribimos $h_*=0.0115$ y $\sigma=1.5-h_*=1.4885$. Sea $1\le H\le K^{h_*}$ y $c$ entero positivo con $H/2\le c\le 2H$. Para cada entero $w$ con $L/4\le w/c\le3L/4$ consideramos el grado

$$d_c(w)=\#\{q:w\equiv c b_q\pmod q\}.$$

Afirmamos que, uniformemente en esos parámetros,

$$\sum_{d_c(w)>K^\sigma H^2}d_c(w)
< K Q H\cdot K^{-0.0005} H^{-2}. \tag{A}$$

Supongamos lo contrario. Pongamos $e=K^{-0.0005}H^{-2}$ y $D=K^\sigma H^2$. Agrupemos los centros $x=w/c$ en intervalos semiabiertos de longitud $Q$. Cada intervalo contiene $O(QH)$ incidencias $(w,q)$, incluso sin restricción de grado, por la separación $q/c$ en cada fila.

Fijamos $I=\{0,2,3,6\}$. Para $i\in I$ definimos

$$d_i=1+ic,\qquad t_i=1+c d_i,\qquad s=c\prod_{j\in I}d_j,\qquad
t'_i=\frac{s t_i}{t_i-1}=t_i\prod_{j\ne i}d_j.$$

Los ocho parámetros son enteros positivos congruentes con 1 módulo $c$. En particular $t_i t'_i\ll H^6$ pues $t_0\ll H$, $t'_0\ll H^5$ y para $i\ne0$ se tiene $t_i\ll H^2$, $t'_i\ll H^4$.

Por cada incidencia $(w,q)$ tomamos el único entero $1\le u\le c$ tal que $w+u q\equiv0\pmod c$ y ponemos $A=u q/c$. Se tiene $0<A\le2Q$. Para $t=1,t_i,t'_i$, el punto $x+t A$ pertenece a $V$. Es entero y de la clase $b_q$ porque $q>c$. Además $2Q\max(t_i,t'_i)=O(QH^5)=o(L)$, de modo que está en el intervalo original. Dentro de un intervalo fijo de longitud $Q$, el valor de $A$ recupera $q,u$ por factorización. Las congruencias de $w$ módulo $q$ y módulo $c$ fijan $w$ en un intervalo de longitud $cQ<cq$. Así $A$ recupera la incidencia completa.

Para $t$ de la lista, todos los puntos $x+t A$ de un intervalo se encuentran en su extensión a la derecha por $2tQ$. Al sumar sobre intervalos el número de puntos de $V$ en dichas extensiones, contando también el intervalo, se obtiene $O(t K^{1+m})$. Eliminamos los intervalos en que tal número supera $C t K^m/e$ para algún $t$ de la lista. Su número es $O(eK/C)$, así que, fijando $C$ suficientemente grande, se pierde a lo sumo la mitad de las incidencias de grado mayor que $D$ bajo la suposición contraria a (A).

En alguno de los $O(K)$ intervalos restantes hay por lo menos $\gg e Q H D$ ternas $(x,A,B)$, donde $A,B$ corresponden a dos primos distintos de un mismo centro de grado superior a $D$. Sea $P_0$ el número de ternas allí. Escribamos $M=C K^m/e$, de modo que $x+A$ tiene a lo sumo $M$ valores y cada par

$$(x+t_i A,\ x+t'_i B)$$

toma a lo sumo $O(M^2 H^6)$ valores. Ese par determina $\nu=x+A+sB$ por la identidad $1/t_i+s/t'_i=1$.

Eliminemos las ternas cuyo par, para algún $i$, aparece menos de $\lambda=c_1 P_0/(M^2 H^6)$ veces. Con $c_1$ pequeño, queda al menos la mitad de las ternas. Elijamos una fibra de $\nu$ en que sobreviva al menos la mitad de sus $N$ ternas, con $N>0$. En la fibra el valor de $x+A$ determina $B$, y este recupera el centro y el segundo primo. Por tanto $N\le M$. Las ordenadas $A$ son diferentes, pues $A$ recupera la primera incidencia y entonces $\nu$ fija $B$. Entre las ternas supervivientes cada proyección $x+t_i A$ toma a lo sumo $N/\lambda$ valores, puesto que determina el par dentro de la fibra.

Aplicamos la desigualdad de las cuatro proyecciones de Katz y Tao, [teorema 3.2](https://arxiv.org/abs/math/0102135), con exponente $4/7$ para el cardinal inferior. Los parámetros $t_i$ se obtienen por una transformación afín de $0,2,3,6$, por lo que la constante es absoluta, independiente de $c$. Para detallar la equivalencia, si $X=x+(1+c)A$ e $Y=c^2 A$, se tienen las proyecciones $X+iY$. Sobre el par $(X+6Y,X)$ las proyecciones de pendientes $0,1,2,\infty$ son, salvo factores no nulos, $X+6Y,X+3Y,X+2Y,X$. La diferencia es $6Y$, que es inyectiva. Se pueden despejar todos los denominadores. Se concluye

$$N^{4/7}\ll N/\lambda,\qquad
P_0\ll M^{17/7}H^6.$$

Junto con la cota inferior de $P_0$ esto exige

$$K^\sigma\ll K^{17m/7-3} H^3 e^{-24/7}
\le K^{17m/7-3+(69/7)h_*+(24/7)0.0005}=K^{1.4865}.$$

La desigualdad contradice $\sigma=1.4885$, y prueba (A).

## 2. Selección inicial y colisiones degeneradas

En la sección 2 usamos (A) con $H=c=1$ para poder exigir $d(x)\le K^\sigma$ en todas las ternas. Se conservan las cotas

$$K^{5.2}\lesssim P\ll K^{4+\sigma},\qquad T\asymp PK^2.$$

En la sección 4, para las alturas diádicas $H\le K^{h_*}$, en vez del recorte de (1) usamos (A). Precisamos la elección del centro. Para una recta no vertical dada por $b y-a x=\mathrm{constante}$, $b>0$, $\gcd(a,b)=1$, establecemos

$$c=\max(|b-a|,|a|)\in[H/2,4H].$$

Si $c=|b-a|$ elegimos el centro $w/c=x+b u q/(b-a)$. Si $c=|a|$ elegimos $w/c=x+b v r/a$. El segundo también es constante en la recta para $\nu$ fijo pues $z=\nu+x-y$ y por tanto $bz-(b-a)x=b\nu-(by-ax)$. En los dos casos $w$ es entero y el cociente que multiplica a $u q$ o $v r$ tiene valor absoluto a lo sumo dos. Reducimos $c_0$ en la sección 2 de modo que $w/c\in[L/4,3L/4]$. La prueba de (A) vale literalmente para $c\le4H$ cambiando las constantes implícitas. No se modifica la potencia de $K$.

Para un centro $w$ y un primo que lo alcanza en la primera elección, las posibles parejas $(x,u)$ son $O(K/H)$, como en la sección 4, porque $w$ fija $(b-a)x+b u q$ y los coeficientes $b-a,b$ son coprimos. En la segunda elección se usa $(x,v)$ y $a,b$. Así la proporción de quíntuplas que perdemos para cada dirección al descartar los centros de grado mayor que $K^\sigma H^2$ es

$$\ll \frac{K Q H e\,(K/H) d K}{X d^2 K^2}
\ll (\log K)^{O(1)} K^{-0.0005} H^{-2}.$$

La suma es $o(1)$ para todas estas direcciones. Con $\nu$ fijo y $x,u,q$ conocidos se recuperan $v,r$, y viceversa. La longitud máxima en una dirección restante de esa franja es $O(K^{1+\sigma} H)$. La vertical tiene longitud $O(dK)\ll K^{1+\sigma}$ y la pendiente uno $O(K)$.

Para $K^{h_*}<H\le K^{0.4}$ se usa la sección 4 sin cambios, dando longitud $\lesssim K^{2.5}\le K^{1+\sigma} H$. Para $H>K^{0.4}$ basta $K^{2.8}\le K^{1+\sigma}H$. La parte del recuento de colisiones asociada al término lineal $N A$ de Szemerédi–Trotter es entonces $\lesssim T K^\sigma$.

## 3. Segundo momento por ortogonalidad de Fejér

En la sección 3 elegimos los pesos suaves más concretamente. Con $J=\lceil 10 K\rceil$, sea

$$D(t)=\frac{C_2}{J^5}\left|\sum_{j=1}^J e(jt)\right|^6.$$

Es no negativa y sus coeficientes son no negativos, soportados en $|u|<3J$, acotados superiormente por $C_2$ y al menos uno para $|u|\le K$ si $C_2$ es una constante grande. Para la última afirmación se pueden fijar cinco de los seis índices en $[0.45J,0.55J]$ y despejar el restante en $[1,J]$. Tiene la cota $D(t)\ll K(1+K\|t\|)^{-6}$. Sea $a_0=\int D\ll1$.

Por las mismas estimaciones puntuales, en el arco $\|B\theta\|<1/(4Q)$ el segundo momento es $O(P^2)$ y fuera de él $|F|\lesssim K^{5.5}$. Para mejorar el resto usamos

$$|F(\theta)|\le\sum_x\left(\sum_{q\ni x}D(Bq\theta)\right)^2\le C_3 P + 2 G(\theta),\quad
G(\theta)=\sum_x\left|\sum_{q\ni x}(D(Bq\theta)-a_0)\right|^2,$$

sumando solo los puntos seleccionados y sus primos incidentes. La primera desigualdad usa la no negatividad de $D$, y la segunda $\sum d(x)^2\ll P$. Para dos primos distintos las frecuencias no nulas $B j q$ y $B k r$ con $|j|,|k|<3J$ nunca coinciden, porque $3J<Q$. Por Parseval y el soporte de Fourier,

$$\int G\ll K\sum_x d(x)\ll K^5.$$

En los puntos fuera del arco pequeño con $|F|>2 C_3P$ tenemos $|F|\le4 G$. Aplicamos allí la cota puntual a uno de los dos factores, y en los demás puntos la cota $2C_3P$. Obtenemos en lugar de (2)

$$\sum N_\nu^2\lesssim P^2+K^{10.5}\lesssim T K^{2+\sigma}.$$

La última desigualdad usa $K^{5.2}\lesssim P\ll K^{4+\sigma}$, con $5.2+4+\sigma>10.5$. Por tanto la parte de colisiones con probabilidad $O(K^{-2})$ cuesta $\lesssim T K^\sigma$ y la correspondiente a $H N^{3/2}$ cuesta $\lesssim T K^{\sigma/2}$. La sección anterior controla el resto.

## 4. Contradicción

El número de colisiones tras el recorte es $\lesssim T K^\sigma$ para la elección de las etiquetas en la sección 5. Con $m=1.8$ y $\beta=0.596965$, esa sección da, haciendo tender $\rho$ a cero,

$$0.6=6-3m\le\sigma(1-\beta)=0.5999175975<0.6.$$

Por contradicción se obtiene la afirmación. Esta conclusión depende de la desigualdad de proyecciones demostrada, no de la conjetura de Kakeya aritmética. No alcanza la garantía $L/8$.
