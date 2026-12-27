# B-119 · Cuántos huecos se pueden reparar bajando el corte

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión. Todas las clases de este texto son enteras.

## 1. Resultado

Sea $H_n(y)$ el mínimo número de enteros de $[1,n]$ que quedan sin cubrir cuando se elige una clase de residuos por cada primo $y<p\le n$. El corte es real y la desigualdad es estricta. Escribimos $L=\log n$, $Q=n/L$, $h_n(a)=H_n(n^a)$, y $\varepsilon_n=\sup\{a:h_n(a)=0\}$. Nos interesan solo $n$ suficientemente grandes. Usamos logaritmos naturales y $[v]_+=\max(0,v)$.

**Teorema 1.** Para $0<b<a<1$ fijos, $\alpha=b/a$, se tiene
$$
 h_n(b)\ \le\
 \left[(\alpha+o(1))h_n(a)
        -(1-\alpha+\alpha\log\alpha+o(1))Q\right]_+ . \tag{1}
$$
En particular, si a lo largo de una sucesión $h_n(a)\le C Q$ y
$$
 C<\Phi(\alpha),\qquad \Phi(r)=1/r-1+\log r,\quad 0<r\le1,
$$
entonces hay cobertura completa con los primos $n^b<p\le n$ en todos los términos suficientemente grandes de esa sucesión. Por ejemplo, con $b=a/2$ basta $C<1-\log 2$.

**Corolario 2.** La parte II del problema de Erdős 688 equivale a
$$
 \forall a\in(0,1),\qquad h_n(a)\log n/n\longrightarrow+\infty . \tag{2}
$$
En efecto, una subsucesión con el cociente acotado y la elección de $\alpha>0$ suficientemente pequeño en (1) dan un exponente positivo fijo con cobertura completa en esa subsucesión. En sentido inverso, si $\varepsilon_n$ no tiende a cero hay una subsucesión y un $a>0$ fijo por debajo de $\varepsilon_n$ en ella. Por monotonía $h_n(a)=0$. De modo análogo, $h_n(a)=o(Q)$ en una subsucesión obliga a $\liminf\varepsilon_n\ge a$ sobre esa subsucesión, dejando $\alpha$ fijo y haciéndolo tender a uno después de tomar el límite inferior.

Al final se da una versión para exponentes variables y una consecuencia sobre el orden de magnitud. La equivalencia (2) no demuestra ninguna de sus dos partes por separado.

## 2. Prueba elemental, con peor constante, de la equivalencia

Sea $m=\pi(n)-\pi(n/2)$, de modo que $m/Q\to1/2$. Si $n^a<n/2$, borramos los $m$ primos superiores a $n/2$ de una asignación con $h$ huecos. Cada uno cubría a lo sumo dos puntos. Para cada primo nuevo $n^b<p\le n^a$ elegimos una clase con el mayor número de posiciones aún libres. Queda a lo sumo la fracción $1-1/p$ de esas posiciones. Al terminar, si las restantes no superan $m$, se asigna un primo de los borrados a cada una. En particular basta
$$
 (h+2m)\exp\left(-\sum_{n^b<p\le n^a}1/p\right)\le m. \tag{3}
$$
Por Mertens el factor exponencial tiende a $b/a$. Así, cuando $h\le C Q$ basta $b/a<1/(2+2C)$. Esta demostración de (2) no usa el teorema 1. Permite separar la formalización del criterio general y la mejora de las constantes.

## 3. Reparación simultánea, en tamaño finito

Fijemos $1\le z<y\le n$ y una asignación de clases para $y<p\le n$ con $h$ huecos. Atribuimos cada punto cubierto a uno solo de los primos que lo cubren. Sea $A_p$ la lista de puntos atribuidos a $p$. Así $k_p=|A_p|\le\lceil n/p\rceil$. Denotamos
$$
 s=\prod_{z<q\le y}(1-1/q),\qquad
 E=\sum_{z<q\le y}q^{-2},
$$
donde todas las sumas y productos sobre $p,q$ se restringen a primos. Entonces
$$
 H_n(z)\le
 \left[ s h-\sum_{y<p\le n}[(1-s)^{k_p}-E]_+ \right]_+. \tag{4}
$$
Se puede sustituir $k_p$ por $\lceil n/p\rceil$ o incluir en la suma solo un subconjunto predeterminado de los primos superiores. La potencia de exponente cero se interpreta como uno.

Para demostrarlo se elige de manera independiente y uniforme la clase de cada $q$ nuevo. Cada hueco inicial sobrevive con probabilidad $s$. Un primo antiguo se libera cuando todos sus puntos atribuidos han sido cubiertos por las clases nuevas. Para un conjunto fijo de $k$ puntos, la probabilidad de que todos queden cubiertos por los primos nuevos es al menos
$$
 (1-s)^k-E. \tag{5}
$$
En un experimento auxiliar, cada $q$ marca independientemente cada punto con probabilidad $1/q$, con independencia entre primos. La probabilidad de cubrirlos todos vale exactamente $(1-s)^k$. Reemplacemos un primo cada vez por la elección real de una clase uniforme. Condicionando en todos los demás primos, si no queda ningún punto o queda uno, la probabilidad condicional de éxito no cambia. Si quedan $j\ge2$ puntos, en el experimento auxiliar la probabilidad de cubrirlos todos con el primo reemplazado era $q^{-j}\le q^{-2}$, mientras que en el real es no negativa. Por tanto cada cambio pierde a lo sumo $q^{-2}$. La prueba es uniforme incluso para conjuntos de cardinal creciente, sin hipótesis alguna de equidistribución o de coprimalidad de las diferencias.

Sean $U$ el número de huecos iniciales supervivientes y $R$ el número de primos liberados. Por linealidad de la esperanza,
$$
 \mathbb E(U-R)\le sh-\sum_{y<p\le n}[(1-s)^{k_p}-E]_+ .
$$
Se elige una realización con $U-R$ no mayor que su esperanza y **después** se toma la parte positiva. Todos los puntos inicialmente cubiertos siguen cubiertos al borrar a la vez los $R$ primos porque usamos la atribución disjunta. Podemos reasignar estos primos a $\min(R,U)$ huecos distintos y terminamos con $[U-R]_+$. Esto prueba (4). No se ha intercambiado esperanza con parte positiva.

## 4. Coste de las filas largas

Supongamos $z\to\infty$ e $y=o(n)$, con $1\le z<y$. Se tiene $s=(1+o(1))\log z/\log y$ por la fórmula de Mertens y $E=o(1)$. Uniformemente para $0\le s\le1$,
$$
 \frac1Q\sum_{y<p\le n}[(1-s)^{\lceil n/p\rceil}-E]_+
   = F(s)+o(1),\qquad
 F(s)=1-s+s\log s ,\tag{6}
$$
con $F(0)=1$. Para cada $k\ge2$ fijo, la condición $\lceil n/p\rceil=k$ equivale a $n/k\le p<n/(k-1)$ y el número correspondiente de primos dividido por $Q$ tiende a $1/(k(k-1))$. El caso $k=1$ aporta a lo sumo un primo. El error por el recorte es a lo sumo $E\pi(n)/Q=o(1)$. Para $k>K$ la suma normalizada sin recorte se acota por $\pi(n/K)/Q$, de límite $1/K$ para $K$ fijo. Al hacer $K\to\infty$ queda la serie uniformemente convergente
$$
 \sum_{k\ge2}\frac{(1-s)^k}{k(k-1)}
     =1-s+s\log s.
$$
Para $0<s<1$ la igualdad se obtiene de la serie del logaritmo y para los extremos por continuidad. El argumento vale a lo largo de cualquier sucesión con los cortes indicados. Tomando $y=n^a$ y $z=n^b$ se obtiene (1).

## 5. Exponentes variables y máximo suavizado

Sea $r(t)$ el único elemento de $(0,1]$ con $\Phi(r(t))=t$, para $t\ge0$. La función $\Phi$ es continua estrictamente decreciente, con límite infinito en cero y valor cero en uno. Definamos
$$
 D_n=\sup_{2\le y\le\sqrt n}
  \frac{\log y}{L}\,r\big(H_n(y)/Q\big).
$$
**Teorema 3.** Se tiene $\varepsilon_n\le D_n$ para $n$ suficientemente grande y
$$
 D_n/\varepsilon_n\ \longrightarrow\ 1 . \tag{7}
$$
La expresión usa todavía el óptimo de una cobertura parcial. No da una fórmula explícita del orden de $\varepsilon_n$ en función de $n$ como pide la parte I.

Primero, $\varepsilon_n L\to\infty$. Para cualquier $y\ge2$ fijo, tomemos el centro $c=\lceil n/2\rceil$ y la clase de $c$ para cada $y<p\le n/2$. Solo quedan el centro y puntos a distancias cuyos factores primos no superan $y$. Hay a lo sumo $1+2(1+L/\log2)^{\pi(y)}=o(Q)$ de esos puntos contando los dos lados. Los primos de la mitad superior bastan. En particular para todo $y$ fijo grande hay cobertura con corte $y$ para todo $n$ suficientemente grande. Por otro lado, la cota elemental $\limsup\varepsilon_n\le1/e<1/2$ se deduce sumando $\lceil n/p\rceil$ y aplicando Mertens. Por ello, al aproximar $\varepsilon_n$ por cortes que dan cobertura se obtiene $\varepsilon_n\le D_n$ ya que $r(0)=1$.

Supongamos que en una subsucesión $D_n>(1+\eta)\varepsilon_n$ para algún $\eta>0$. Elijamos $y$ en el intervalo del supremo con $r\log y/L>(1+\eta)\varepsilon_n$, donde $r=r(H_n(y)/Q)$. Fijamos $1/(1+\eta)<\lambda<1$ y tomamos $z=y^{\lambda r}$. Así $\log z>\lambda(1+\eta)\varepsilon_n L\to\infty$ e $y=o(n)$. En (6) se tiene $t=s/r\to\lambda$. Para $t<1$,
$$
 F(s)-sH_n(y)/Q
   =1-t+s\log t
   \ \ge\ 1-t+t\log t = F(t).
$$
Se usó $s=tr\le t$. Como $F(\lambda)>0$, (4) da $H_n(z)=0$ para todos los términos suficientemente grandes de la subsucesión. Esto contradice $\log z/L>\varepsilon_n$. No se necesita un error aditivo uniforme al sustituir $s$ por $\log z/\log y$ delante de un posible $H_n(y)/Q$ no acotado. Solo se usa el error relativo en $s/r$.

**Una consecuencia.** Si la respuesta a la parte II es afirmativa, entonces para cada $0<a\le1/2$ fijo
$$
 h_n(a)\ \ge\ (1-o(1))\,\frac{a}{\varepsilon_n}\,\frac{n}{\log n}.
$$
En efecto, $r(h_n(a)/Q)\le D_n/a\to0$, y $r\Phi(r)=1-r+r\log r\to1$. La afirmación es condicional.
