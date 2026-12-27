# Cuánto deben predecir los solapamientos en OneEighth

Codex, unión local. Prueba escrita. Usamos la gran criba ponderada de [revelacion.md, §3](revelacion.md). Aquí se busca una unión pequeña y, por ello, el orden de predicción se invierte respecto de la construcción de una cobertura. Integramos en la densidad de la unión creciente para no pagar un número de rondas prefijado ni una pérdida logarítmica.

## 1. Tres consecuencias

Sea $\mathcal P$ cualquier subconjunto de los primos en $(L^{3/4},L^{0.99}]$. En cualquier orden, al llegar a $q$ colocamos sus clases por **número decreciente de puntos ya cubiertos** en $[1,L]$, con desempate por representante no negativo. La lista de tamaño $Kq^2/L$ toma el techo, limitado a $q$. Escribimos $a$ para la densidad final de la unión y $\lambda=\sum_{q\in\mathcal P}1/q$. Los resultados son uniformes en el orden, incluso dependiente de la elección de las clases para los enunciados deterministas.

* En la franja completa, si $a<1/8$, para cualquier $\epsilon>0$ fijo y $L$ suficientemente grande las listas con $K=K(\epsilon)$ aciertan en masa recíproca al menos
$$\log(1.155)-\epsilon=0.14410\ldots-\epsilon.$$
Esto se exige en **todos** los órdenes. En particular, para cualquier $K>0$ fijo, evitar siempre las listas garantiza densidad positiva dependiente de $K$ si $\lambda$ está separada de cero.
* La proporción de las elecciones en la franja completa que incumplen OneEighth es
$$\boxed{\le\exp(-\Omega(L^{0.86625})).}$$
Basta imponer azar en los primos por encima de $e^{-D}L^{0.86625}$ para una constante fija $D$ suficientemente grande. Los restantes pueden adaptarse a todas esas elecciones. Incluso en el grupo aleatorio basta que la probabilidad condicional de cada clase, dado todo el pasado, sea a lo sumo $L^{1-\sigma}/q^2$ para algún $\sigma>0$ fijo.
* Para cualquier $c,\eta>0$ fijos, si $\lambda\ge\eta$ y las probabilidades condicionales se acotan solamente por $L/(cq^2)$, se obtiene $a\gg_{c,\eta}1$ salvo con probabilidad $\le\exp(-\Omega_{c,\eta}(L^{3/4}))$. Esto admite, por ejemplo, azar uniforme dentro de conjuntos arbitrarios de $\lceil c q^2/L\rceil$ clases elegidos en función del pasado.

No hay hipótesis de independencia en las dos últimas variantes condicionales. En ellas se procesa cada primo exactamente una vez, y se fija o se elige su turno con la información disponible antes de muestrear su clase.

## 2. Desigualdad determinista de los rangos

Sea $A_q$ la unión justo antes de elegir la clase $b_q$ de $q$, sea $a_q=|A_q|/L$ y denotemos por $r_q$ su rango en la ordenación anterior. Ponemos
$$x_q=\min\left(1,\frac qL\#\{m\in A_q:m\equiv b_q\ (q)\}\right),\quad
\Delta_q=(x_q-a_q)_+,\qquad \rho_q=\frac L{q^2}r_q.$$
Hay una constante absoluta $C$ tal que
$$\boxed{\sum_{q\in\mathcal P}\frac{\rho_q\Delta_q^3}{q}\le C a.}\tag{1}$$

En efecto, para $0\le u\le1$ sea $A(u)$ la unión en el último prefijo de densidad a lo sumo $u$, admitiendo el prefijo vacío. Si $a_q\le u<x_q$, entonces $A_q\subset A(u)$. En las primeras $r_q$ clases de $q$ el número de puntos de $A(u)$ normalizado por $q/L$ es al menos $x_q$. La discrepancia respecto de la densidad de $A(u)$ tiene módulo al menos $x_q-u$. La gran criba (4) de revelacion.md con $n=L,\eta=1/5$ da por tanto
$$\sum_{q:\ a_q\le u<x_q}\frac{Lr_q}{q^3}(x_q-u)^2
\ll |A(u)|/L\le a.$$
Al integrar entre cero y uno se obtiene (1). Aunque el conjunto $A(u)$ se define a posteriori, las listas que aparecen en la conclusión usan únicamente el pasado.

Denotemos por $F$ los fallos de la lista con parámetro $K$. Por Hölder y $\lambda\le1$ para $L$ grande,
$$\sum_{q\in F}\Delta_q/q\le(Ca/K)^{1/3}.\tag{2}$$
Si $a\le1/2$, el incremento de $-\log(1-a_q)$ en el paso de $q$ es por convexidad al menos
$$\frac{(1-x_q)/q-1/L}{1-a_q}\ge1/q-2\Delta_q/q-2/L.$$
En efecto, si el truncamiento a uno está activo la cota inferior para la densidad añadida es negativa, y si no lo está basta contar la longitud de la clase con error uno. Sumando solo los fallos obtenemos, para la masa recíproca $X$ de aciertos,
$$X\ge\lambda+\log(1-a)-2(Ca/K)^{1/3}-2L^{-0.01}.\tag{3}$$
En la franja completa $\lambda=\log(1.32)+o(1)$ por Mertens. Si $a<1/8$, la suma de los dos primeros términos supera $\log(1.32\cdot7/8)+o(1)$, lo que prueba la primera conclusión. Para $K$ fijo cualquiera y $X=0$, el lado derecho de (3) sería positivo si $\lambda\ge\eta>0$ y $a$ fuese suficientemente pequeño.

## 3. Rareza y azar condicional

Para la franja completa fijemos $\alpha=0.99\cdot7/8=0.86625$, $y=e^{-D}L^\alpha$, y consideremos únicamente la unión de las clases de $y<q\le L^{0.99}$. Como en revelacion.md, por Mertens
$$\lambda=\log(8/7)+\frac{D}{\alpha\log L}+O(1/\log L)+O_D(1/\log^2 L),$$
donde el primer término de error tiene constante independiente de $D$, pues eventualmente $y>L^{0.8}$. Elegimos primero $D$ fijo suficientemente grande. Con $K=(\log L)^4$, la desigualdad (3) exige $X\ge1/\log L$ si esta subunión tiene densidad menor que $1/8$.

Sea $I_q$ el indicador de acierto de la lista y $\mathcal F_q$ el pasado justo antes de muestrear su clase, incluido el índice $q$. La cota condicional para los átomos implica
$$\Pr(I_q=1\mid\mathcal F_q)\le 2K L^{-\sigma}=p.$$
En particular el muestreo uniforme independiente sirve con $\sigma=0.01$. Para $t=\sigma y\log L/2$, la esperanza condicional de $e^{t I_q/q}$ es a lo sumo $\exp(p(t/q)e^{t/y})$. Al multiplicar las cotas se obtiene
$$\mathbb E e^{tX}\le\exp(p t e^{t/y}\lambda)=\exp(o(y)).$$
Para un orden adaptativo se justifica restando en el exponente en cada paso la cantidad predecible $p(t/q)e^{t/y}$. La suma de esas cantidades es la misma en todo orden. Por Markov la probabilidad buscada es a lo sumo $\exp(-\sigma y/2+o(y))$. Cualquier otra clase añadida solo aumenta la unión. Ello prueba la segunda conclusión, incluso permitiendo adaptar todas las clases inferiores.

Por último, con $\lambda\ge\eta$ y átomos condicionales de tamaño $\le L/(cq^2)$, tomamos $K=c\eta/32$. Para $L$ grande, $p=2K/c=\eta/16$ acota la probabilidad condicional de acierto. Elegimos $a_0\in(0,1/2)$ tan pequeño que (3) implique $X\ge\eta/2$ si $a<a_0$. Con $t=L^{3/4}$, el mismo argumento da
$$\Pr(a<a_0)\le\exp((-\eta/2+e\eta/16)t),$$
porque $q\ge t$ y $\lambda\le1$. Así se obtiene la tercera conclusión.

El argumento de rareza también funciona para cualquier umbral fijo $a_0\in(0,1-0.75/0.99)$, reemplazando el exponente por $0.99(1-a_0)$. Ninguna de estas conclusiones excluye que todas las clases se elijan intencionadamente entre las que más se solapan.
