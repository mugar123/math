# Soporte para siete y ocho primos pequeños mediante proyecciones y momentos

Ronda 7. Combinamos la geometría de proyecciones de la segunda ronda con la presión por momentos de la sexta. El paso nuevo es aplicar las proyecciones **en una fila de primo alto** y sumar con el segundo momento recortado de esas filas. Para siete primos, esa zona adicional hace subir el exponente desde $0,61648$ hasta $0,61946$.

## 1. Resultado

Sea $c=9/25$, una clase por primo $n^c<p\le n$, $U$ el número de huecos y $U\le u_0 n$. Para $n$ suficientemente grande hay más de $n^\gamma$ posiciones de cada tipo, con los exponentes certificados en [certificado.py](certificado.py).

| Tipo | $u_0=0$ | $u_0=0,00002$ |
|---|---:|---:|
| Al menos siete aciertos de primos hasta $\sqrt n$ | 0,61946202 | 0,61927562 |
| Al menos ocho aciertos de primos hasta $\sqrt n$ | 0,59751489 | 0,59741573 |
| Dos bajos y dos altos de exponente $>0,53$ | 0,60196735 | 0,60194788 |
| Dos bajos y dos altos de exponente $>0,54$ | 0,59756320 | 0,59754355 |

En las dos últimas filas cada producto bajo-alto está acotado por $n^z$ con el $z$ de §3 y todos los bajos están por debajo de $n^{z-b}$. Para cinco y seis primos y para los cuadros con $b=1/2$ las cotas de [r6_extremo](../ronda6/r6_extremo.md) con [disjuncion](../ronda6/disjuncion.md) siguen siendo aplicables. Estos resultados no prueban una imposibilidad de cobertura.

## 2. Proyecciones en filas altas

Fijamos
$$
 \beta=0,5969682832,\qquad a=1-\beta.
$$
Es admisible por [RESULTADOS §2](../ronda2/RESULTADOS.md). En efecto $1-4\beta^2+2\beta^3>0$ en el tramo estrictamente decreciente desde $1/2$ hasta $3/5$, por lo que $\beta$ es inferior al inverso de la raíz de Katz y Tao. Usamos tanto el resultado global de esa sección para productos $\le n^D$ como su sistema de proyecciones y Szemerédi para diferencias en filas.

Sean $c<X\le1/2\le Y<0,65$ con $X+Y\le1$. En un conjunto $E$ de posiciones se cuentan incidencias dobles $p,q$ con $p\le n^X$ y $\sqrt n<q\le n^Y$. Si hay al menos $\eta n$ incidencias con $\eta>0$ fijo, entonces
$$
 \boxed{|E|\gg_{\eta,X,Y} n^{3/2-Y-2aX}.}\tag{1}
$$
Para verlo se fija cada $q$ y se numeran en orden sus puntos. La longitud de fila es $\ge\lfloor n^X\rfloor$. Cada $p$ induce una clase verdadera en esos índices. Se repite la prueba de [filas §1](../ronda2/filas.md), que no necesita $q\le\sqrt n$ hasta el uso final de Cauchy. En detalle, al poner $B=\lfloor n^X\rfloor$ hay $O(n/B)$ bloques de largos entre $B$ y $2B$, sumando sobre todas las filas por Mertens. Por bloque hay $O(B)$ incidencias, por lo que $\gg_\eta n/B$ bloques contienen $\gg_\eta B$ de las incidencias indicadas. En cada uno se descartan clases de densidad de $E$ insuficiente y las de largo inferior a la constante de Szemerédi, estas últimas a coste $O_\eta(\pi(B))=o(B)$. Usamos las clases restantes para obtener progresiones de longitud fija dentro de $E$ con $\gg_{\eta,\beta} B$ diferencias distintas, como en RESULTADOS §2. Una diferencia de índices menor que $2B$ no es divisible por dos primos distintos $>n^c$. Por Katz y Tao hay $\gg_{\eta,\beta} B^\beta$ índices de $E$ en el bloque. Si $D_Y$ es el grado de las clases altas hasta $n^Y$, se concluye
$$
 \sum_E D_Y\gg_{\eta,\beta} n^{1-aX}.
$$
Por [altaSinPerdida (3)](../ronda6/altaSinPerdida.md) se tiene $D_Y=G+H$ con $\sum H\ll n^Y$ y $\sum G^2\ll n^{Y+1/2}$. La cola es despreciable porque $Y\le 1-X<1-aX$. Aplicando Cauchy a $G$ queda (1). No se estima el segundo momento sin recortar.

## 3. Dominio combinado

Fijemos un exponente $\gamma$ de la tabla y pongamos
$$
 X_0=(2-\gamma)/3,\qquad D=(1-\gamma)/a,\qquad
 X=\max(X_0,D/2),\quad z=\max(1/2+X_0,D).
$$
Para estas filas $X<1/2$, $z<1$. Sean $j,k$ los grados de los primos de exponentes en $(c,X]$ y $(X,1/2]$. Sea $Z_b$ la cuenta de parejas bajo-alto con exponentes $x\in(c,1/2]$, $y>b$ y
$$
 y\le Y(x)=\max\{z-x,\ 3/2-\gamma-2ax\}. \tag{2}
$$
Aquí $b=1/2$ en las dos primeras filas. En la tabla $Y(x)<0,65$ y $x+Y(x)\le 1$ siempre que $Y(x)\ge b$. De hecho la segunda recta toca $y=1/2$ en $x=D/2$, por lo cual allí y a su izquierda $x+y\le 1/2+D/2<1$. En las dos últimas filas solo interviene la recta $z-x$ para $y>b$, lo que se comprueba por la intersección exacta de ambas en el programa.

Para todo $|E|\le n^\gamma$ se cumple uniformemente
$$
 \sum_E\left(\binom j2+jk+Z_b\right)=o(n). \tag{3}
$$
Para los dos términos bajos aplicamos [filas (2)](../ronda2/filas.md) si gana $D/2$, o [momentobanda (1)](../ronda6/momentobanda.md) y Cauchy con $\sum(j+k)^2\ll n$ si gana $X_0$. Para la recta $z-x$ se aplica [RESULTADOS (1)](../ronda2/RESULTADOS.md) si gana $D$, o [altaSinPerdida (4)](../ronda6/altaSinPerdida.md) si gana $1/2+X_0$. Para la segunda recta usamos (1) sobre rectángulos.

En estas aplicaciones se trabaja **primero estrictamente bajo los cortes**. Por ejemplo, todo rectángulo cerrado de la zona $y<3/2-\gamma-2ax$ y $x+y<1$ tiene extremos superiores $X',Y'$ con $3/2-Y'-2aX'>\gamma$, y una masa lineal de incidencias allí sería incompatible con (1). Se cubre cualquier compacto interior con un número finito de tales rectángulos. La masa de incidencias en las franjas descartadas a lo largo de las fronteras se hace arbitrariamente pequeña en unidades de $n$ por CRT y Mertens, pues en la tabla todos los productos pertinentes están bajo una potencia fija menor que uno. Lo mismo se aplica a los cortes $X$ y $z$. Así se obtiene (3) sin invocar las estimaciones de proyección con densidad decreciente.

## 4. Presión

Escribimos $t$ para el grado conjunto. En las dos primeras filas tomamos $m=6,7$ respectivamente y
$$
 F=\frac{2\binom j2+2jk+Z_{1/2}}m .
$$
Si $j+k\le m$, los primeros términos del numerador son $\le(j+k)(j+k-1)$ y cada alto interviene en a lo sumo $m$ cruces. Así $F\le(t-1)_+$, también cuando no hay bajos. En las últimas dos filas ponemos $F=Z_b$. Si $F>(t-1)_+$ hay dos bajos con dos vecinos altos comunes, por el argumento de [r6_cuadros](../ronda6/r6_cuadros.md), pues $Y(x)$ decrece. En efecto si no existiese tal cuadro, tras el primer bajo, ordenándolos por tamaño creciente, cada bajo tendría a lo sumo un vecino.

Pongamos $\ell=\log(X/c)$, $k_0=\log(1/(2X))$ e
$$
 I=\int_c^{1/2}\max(0,\log(Y(x)/b))\,\frac{dx}{x}.
$$
Por CRT y Mertens, $\sum F/n$ tiende a $(\ell^2+2\ell k_0+I)/m$ en las primeras dos filas y a $I$ en las últimas. El verificador racional comprueba que estos límites superan $\log(1/c)-1+u_0$ por más de $10^{-11}$. Pero $\sum(t-1)_+/n\le\log(1/c)-1+u_0+o(1)$. Si todas las posiciones de la configuración estuviesen en un conjunto $E$ de cardinal $\le n^\gamma$, (3) daría $\sum F\le\sum(t-1)_++o(n)$, contradicción.

## 5. Certificado y extremo

El programa usa $-\log(1-t)=\sum t^i/i$ y $\operatorname{Li}_2(t)=\sum t^i/i^2$ con resto mayorado geométricamente. Integra cada tramo $Y(x)=p-qx$ sobre $[l,r]$ mediante
$$
 \log(r/l)\log(p/b)+\operatorname{Li}_2(ql/p)-\operatorname{Li}_2(qr/p).
$$
Los extremos de los tramos son racionales. Solo se convierte a coma flotante para imprimir tras verificar los signos.

En el límite se puede usar cualquier $\gamma$ estrictamente inferior a la raíz del presupuesto anterior con $\beta=1/\alpha$ por continuidad, tomando $\beta$ ligeramente menor y eligiendo cortes estrictos. Para siete y ocho sin huecos esas raíces son aproximadamente $0,6194620243$ y $0,5975148966$. No afirmamos aquí la potencia exacta de la raíz con un factor logarítmico, pues el lema de proyecciones se usa a densidad fija.
