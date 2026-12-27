# La gran criba para coincidencias con dos primos del mismo centro

**Agente de concentración, segunda ronda de B-01 y H-01.** Se obtienen dos exclusiones para $c=9/25$. Los centros son enteros, admiten repeticiones, pueden depender de $n$ y tienen valor absoluto a lo sumo $Kn$ para cualquier constante fija $K$. Un centro $b$ explica el residuo de $p$ si $a_p\equiv b\pmod p$. Cada primo restringido debe tener algún centro que explique su residuo. Los demás primos admiten residuos arbitrarios.

| Primos restringidos | Número de centros | Huecos en $[1,n]$ para todo $n$ suficientemente grande |
|---|---:|---:|
| $n^{0.36}<p\le n^{0.64}$ | 13 | $>0.00002n$ |
| $n^{0.36}<p\le n^{0.495}$ | 7 | $>0.0004n$ |

La prueba es escrita. La [revisión independiente](REVISION.md) acredita también los márgenes más fuertes de 0,000025n y 0,00052n, respectivamente, con un cálculo por series distinto de la cuadratura original. [certificado_centros.py](certificado_centros.py) comprueba las desigualdades locales y los márgenes con aritmética racional. No se presupone que los centros sean pequeños respecto a $n$, ni que los colores tengan densidades límite. El umbral para $n$ puede depender de $K$.

## 1. Qué permite estimar la gran criba

Para cada $p$ restringido elegimos uno de sus centros y llamamos color a su índice. Fuera del conjunto $Z$ de centros, un color nunca aporta tres primos incidentes en la misma posición $m$ una vez que $n$ es grande, porque el producto de tres sería mayor que $n^{1.08}>|m-b|$. Si dos primos comparten color $b$, sus coincidencias se escriben

$$|m-b|=p r u,\qquad u\ge1.$$

Esta factorización permite contar un tercer primo en promedio sobre sus posibles módulos, incluso si su residuo es arbitrario. El punto decisivo es que el producto de los dos primeros primos está dentro de una convolución de dos secuencias largas y acotadas. Se aplicará la gran criba al tercer primo, siempre menor que $n^{1/2-\delta}$ para un $\delta>0$ fijo.

**Lema.** Sea $L$ una banda de primos entre $n^c$ y $n^z$ con $z<1/2$ fijo, y $j_m$ el número de incidencias desde $L$. Sea $Y_m$ el número de pares de primos distintos incidentes en $m$ del mismo color, con sus componentes en dos bandas prescritas, disjuntas o idénticas. Cada banda de un componente está contenida en $L$ o es disjunta de $L$. En el caso de bandas idénticas los pares son no ordenados. Se exige que el primer componente sea $\le\sqrt n$ y que ambos componentes pertenezcan al tramo restringido. Sea $a\in\{0,1,2\}$ el número de componentes pertenecientes a $L$. Entonces

$$\sum_{m\notin Z}Y_m(j_m-a)
\le\left(\sum_{q\in L}\frac1q\right)\sum_{m\notin Z}Y_m+o(n). \tag{1}$$

Aquí y en lo que sigue las posiciones $m$ pertenecen a $[1,n]$. El error es uniforme para un número fijo de colores y $K$ fijo.

### 1.1. La cota bilineal necesaria

Sean $A$ y $B$ dos secuencias complejas acotadas por una constante y soportadas en $[1,M]$ y $[1,N]$. Para cada primo $q\sim Q$ (esto es, $Q<q\le2Q$) elijamos un residuo $v_q\not\equiv0\pmod q$. Se puede sumar sobre cualquier subconjunto $\mathcal Q$ de esos primos. Entonces

$$\begin{aligned}
&\sum_{q\in\mathcal Q}\left|
\sum_{ab\equiv v_q\ (q)} A_a B_b
-\frac1{q-1}\sum_{q\nmid ab}A_a B_b\right|\\
&\hspace{12mm}\ll \frac{\log(2Q)}{Q}
\sqrt{(M+Q^2)(N+Q^2)MN}.
\end{aligned} \tag{2}$$

En efecto, la ortogonalidad de caracteres multiplicativos módulo $q$ expresa la diferencia como suma sobre los caracteres no principales, dividida por $q-1$. El factor por $v_q$ tiene módulo uno. Aplicamos Cauchy en $(q,\chi)$ a los dos factores, y a cada uno la cota

$$\sum_{q\in\mathcal Q}\sum_{\chi\ne\chi_0}
\left|\sum_{a\le M} A_a\chi(a)\right|^2
\ll (M+Q^2)\log(2Q)\sum_{a\le M}|A_a|^2.$$

Para recordar una prueba, escribimos $e(t)=\exp(2\pi i t)$. Para cada carácter no principal de módulo primo, la suma de Gauss $\tau(\bar\chi)=\sum_{h=1}^{q-1}\bar\chi(h)e(h/q)$ tiene módulo $\sqrt q$ por ortogonalidad, y $\sum_{h=1}^{q-1}\bar\chi(h)e(ha/q)=\chi(a)\tau(\bar\chi)$, incluso para $q\mid a$. Así, por ortogonalidad en $\chi$ la suma para un primo queda acotada por

$$\frac{q-1}{q}\sum_{h=1}^{q-1}\left|\sum_a A_a e(ha/q)\right|^2.$$

Las fracciones $h/q$ de todos los primos están separadas módulo uno por al menos $1/(4Q^2)$. Para la matriz $E_{\theta,a}=e(a\theta)$ de esas frecuencias, la suma de valores absolutos de cada fila de $EE^*$ es $O(M+Q^2\log(2Q))$. En la diagonal hay $M$, y fuera de ella se usa la suma geométrica, acotada por $1/(2\|\theta-\theta'\|)$, y la separación. La misma cota para las columnas y Cauchy acotan la norma de $EE^*$, dando la estimación anterior y (2).

En la aplicación $MN\ll_K n$, $M,N\ll_K n^{1-c}$ y $n^c/2\le Q\le n^z$. Por tanto (2) es

$$\ll_K \log n\,(n/Q+\sqrt{Mn}+\sqrt{Nn}+Q\sqrt n)\ll_K n^{1-\epsilon}\log n$$

con $\epsilon=\min(c/2,1/2-z)>0$. Se pueden sumar $O((\log n)^A)$ cotas así, con $A$ fijo, conservando el error $o(n)$.

### 1.2. Aplicación a (1)

Trabajamos primero con pares ordenados, separando el centro fijo $b$ y el signo de $m-b$. La variable $|m-b|$ recorre un intervalo $[V,W]$ de enteros positivos con $W\le(K+1)n$. En esta sección $W$ denota solo el extremo de ese intervalo. Si el intervalo es vacío, se omite. Escribimos $|m-b|=p t$ con $t=r u$. Los coeficientes del primer factor son los indicadores de los primos del primer componente con el color fijado. El coeficiente del segundo es el número de primos $r$ del segundo componente de ese color que dividen $t$. Es a lo sumo dos, porque $t\le(K+1)n$ y $r>n^c$.

En el lado izquierdo de (1) el tercer primo $q\in L$ difiere de $p$ y $r$. Si $a_q\equiv b\pmod q$, la triple coincidencia fuera de $b$ es imposible por $3c>1$. Para los demás $q$ se pide

$$p t\equiv \pm(a_q-b)\pmod q,$$

con residuo no nulo. En particular $q\nmid pt$, así que no aparece ninguna diagonal $q=p$ o $q=r$.

Para quitar la restricción $V\le p t\le W$, dividimos el intervalo posible de $p$ en $O(\log^2 n)$ bandas disjuntas con extremos $P_0,P_1$ y $P_1/P_0\le1+1/\log n$. En cada una ampliamos el intervalo de $t$ a $[V/P_1,W/P_0]$, con $t$ entero positivo. Esto solo aumenta el recuento. El total de peso sobrante, antes de exigir la congruencia del tercer primo, es

$$\ll_K \sum_p\left(1+\frac{n}{p\log n}\right)=o(n)$$

por Mertens y la cota elemental para la cantidad de primos. Se ha usado la cota uniforme dos para el coeficiente de $t$. Ahora $M=P_1$, $N=W/P_0$ satisfacen las condiciones tras (2). Descomponemos también $q$ en bandas diádicas. La cota (2) permite sustituir todas las congruencias por el término principal con error total $o(n)$.

Por positividad, el término principal se acota por el peso total de los rectángulos multiplicado por $\sum_{q\in L}1/(q-1)=\sum_{q\in L}1/q+o(1)$. El peso total es $O(n)$ por el número acotado de divisores primos mayores que $n^c$ de cada distancia. Además del sobrante anterior, solo se han añadido posibles términos $p=r$, de peso a lo sumo $O_K(\sum_{p>n^c} n/p^2)=o(n)$, y posiciones iguales a otros centros, en número acotado y de peso acotado por centro distinto de $b$. Al quitar estos términos queda la suma de $Y_m$ con pares ordenados. Se suman colores y signos, y se divide por dos para las bandas idénticas. Queda probado (1).

## 2. Trece centros

Ponemos $x=0.422$ y escogemos una constante $D>\sqrt{K+1}$. Dividimos los primos en tres tramos

$$L=(n^c,n^x],\qquad M=(n^x,\sqrt n],\qquad R=(D\sqrt n,n^{0.64}].$$

Las letras de tramos denotan conjuntos de primos. Dejar fuera $(\sqrt n,D\sqrt n]$ cuesta $o(1)$ en recíprocos. Fuera de $Z$, cada color aporta a lo sumo dos primos en total y a lo sumo uno de $R$, pues dos de $R$ tendrían producto superior a $(K+1)n$. En una posición escribimos $j,k,r$ para los grados en $L,M,R$ y $i,l,m,u,v$ para el número de colores que aportan exactamente un par de tipo $LL,LM,MM,LR,MR$, en ese orden. En esta sección $m$ dentro de una fórmula local cuenta colores de tipo $MM$.

Para cada posición fuera de $Z$ se verifica

$$\begin{aligned}
&50\left(j(k+r)-\binom j2\right)+(425-125j)i+(125-50j)(l+m)\\
&\qquad +(58-50j)u+(8-50j)v\le125(j+k+r-1)_+ . \tag{3}
\end{aligned}$$

El programa comprueba (3) en las $\binom{21}8=203490$ distribuciones de los trece colores entre nueve tipos, incluyendo el inactivo y los tres simples. La comprobación no usa coma flotante.

Sea $\lambda=\log(x/c)$, $\mu=\log(0.5/x)$. Dividimos (3) por 125 y sumamos sobre las posiciones exteriores a $Z$. Para el término $j(k+r)$ conservamos solo los pares con producto $\le n$. El teorema chino del resto y Mertens dan la cota inferior, tras dividir por $n$,

$$F=\int_c^x\log\frac{1-y}{x}\,\frac{dy}{y}+o(1).$$

En efecto, el número de pares elegibles es $O(n/\log n)$, así que las posiciones omitidas y el redondeo de los cocientes cuestan $o(n)$. El término $\binom j2$ es $\lambda^2 n/2+o(n)$ en suma porque $|L|^2=o(n)$. De manera análoga para las bandas pequeñas se obtiene, con $\lambda_a,\mu_a$ las sumas de recíprocos de $L,M$ de cada color $a$,

$$\frac1n\sum_{\text{posiciones}\notin Z}(i,l,m)
=\sum_{a=1}^{13}(\lambda_a^2/2,\lambda_a\mu_a,\mu_a^2/2)+o(1).$$

Aplicamos (1) a los cinco tipos. Como el número de componentes en $L$ es $2,1,0,1,0$, respectivamente, los coeficientes inferiores tras sumar y dividir por 125 son

$$A=7/5-\lambda,\quad B=3/5-2\lambda/5,\quad C=1-2\lambda/5,\quad
8/125-2\lambda/5,\quad 8/125-2\lambda/5.$$

Los dos últimos son positivos porque $\lambda<4/25$. Se descartan sus aportaciones. Los primeros tres definen la forma positiva $A y^2+2B y z+C z^2$, pues $A,C>0$ y $AC>B^2$. Para evitar redondeos se pueden bajar los tres coeficientes sustituyendo $\lambda$ por su cota superior racional. Con esos coeficientes se aplica Jensen sobre los trece colores y se usan $\sum_a\lambda_a=\lambda+o(1)$, $\sum_a\mu_a=\mu+o(1)$.

Sea ahora $W=\sum_{m=1}^n(t_m-1)_+$ la redundancia de **todos** los primos, y $U$ la cantidad de huecos. Por lo anterior,

$$\frac Wn\ge
\frac25\left(\int_c^x\log\frac{1-y}{x}\,\frac{dy}{y}-\frac{\lambda^2}2\right)
+\frac{A\lambda^2+2B\lambda\mu+C\mu^2}{26}+o(1).$$

El certificado racional da para el término principal un margen mayor que $0.0000239$ sobre $\omega=\log(1/c)-1$. Como $W/n=\omega+U/n+o(1)$, esto prueba la primera afirmación.

## 3. Siete centros en una franja más pequeña

Solo imponemos centros en $L=(n^c,n^{0.495}]$. En cada posición fuera de $Z$ escribimos $j$ para su grado en $L$, $s$ para el número de pares del mismo color en $L$ y $h$ para el número de incidencias de primos $>\sqrt n$. No hay restricción en los residuos de estos últimos. Tenemos $j\le14$ y $(j-7)_+\le s\le\lfloor j/2\rfloor$. La siguiente desigualdad se comprueba para los posibles $j,s$ con $h=0$ y después usando $j\le14$ para el término lineal en $h$ cuando $j\ge1$. Para $j=0$ el lado izquierdo es cero.

$$4\binom j2+jh+(10-4(j-2))s\le14(j+h-1)_+.$$

Como antes, en $jh$ conservamos solo los pares de producto $\le n$. Escribimos $z=0.495$, $\nu=\log(z/c)$, y usamos (1) con $Y=s$ y $a=2$. El recuento por colores da $\sum_{m\notin Z}s\ge(\nu^2/14+o(1))n$. Por tanto,

$$\frac Wn\ge \frac{\nu^2}7+
\frac1{14}\int_c^z\log\frac{1-y}{1/2}\,\frac{dy}{y}
+\frac{(5-2\nu)\nu^2}{98}+o(1).$$

El término principal supera $\omega$ en más de $0.000518$. Queda probada la segunda afirmación.

## 4. Alcance y reproducción

La estimación (1) requiere dos incidencias procedentes de un mismo centro. Para residuos totalmente independientes las coincidencias de un par siempre se pueden escribir con un centro obtenido por el teorema chino del resto, pero suele cambiar de un par al siguiente. Sumar entonces los errores de (2) dejaría de dar $o(n)$. La conclusión no establece una cota uniforme de B-01 ni resuelve H-01.

Desde el directorio Erdos688 se ejecuta

~~~sh
python3 -B concentracion/ronda2/certificado_centros.py
~~~

El script usa únicamente la biblioteca estándar de Python y las funciones de sumas inferiores y logaritmos racionales del archivo local [margenes.py](margenes.py).
