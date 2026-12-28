# D · Una prueba de viabilidad con dos familias y un solo peso

**Propuesta de D, Codex.** Base local 5f3266125780619ccc576f71b555bcb7963fa201. Parto del árbol detenido de C y de la contabilidad de visitas de las siete sesiones. La propuesta sustituye las listas por la variación de la densidad al pasar de un intervalo a sus dos mitades. La implicación de abajo es un cálculo escrito. **No sabemos probar (P).** No se inicia el ensayo.

## 1. Objetivo aritmético

Sea $n$ entero grande. Tómense todos los primos de las bandas
$$
 P=(n^{.368},n^{.369}],\qquad R=(n^{.370},n^{.371}],
 \qquad a=\sum_{p\in P}1/p,\quad b=\sum_{r\in R}1/r .
$$
Se fija una clase $a_p$ por cada $p$ y una $z_r$ por cada $r$. Para la fila de $r$, escribir sus enteros en $[1,n]$ como $x_r+jr$ con $0\le j<M_r$, empezando por el menor positivo. Sea $d_r(j)$ el número de aciertos de $P$ en ese entero. Cada $p$ acierta en la clase
$$
 j\equiv (a_p-x_r)r^{-1}\pmod p.
$$
Estos desplazamientos están vinculados entre todas las filas. El número de visitas es $V=\sum_{r,j}d_r(j)=nab+O(n^{.740})$ por el resto chino. Por Mertens, $a\to\log(369/368)<.003$ y $b\to\log(371/370)>0$.

Sea $L$ la mínima potencia de dos $\ge n^{.110}$. Para todo inicio entero $j$ con $0\le j\le M_r-2H$ y $H$ potencia de dos menor que $L$, llámense $D_0,D_1$ las sumas de $d_r$ en las dos mitades consecutivas de $[j,j+2H)$. Póngase $D=D_0+D_1$, $\Delta=D_0-D_1$. Se propone buscar una potencia de dos **fija** $H_0$ tal que, uniformemente en todas las clases, para todo $n$ suficientemente grande,
$$
 \boxed{\quad Q=\sum_{r\in R}\ \sum_{H_0\le H<L}\ \sum_{j=0}^{M_r-2H}
 e^{-D/(2H)} \frac{\Delta^2}{4H^2}\ \le\ \frac34 V .\quad} \tag{P}
$$
La suma en $H$ siempre es diádica. Se usan todos los inicios, no solo los múltiplos de $2H$. En particular es una pregunta sobre progresiones que admite ensayos sin suponer cobertura.

## 2. Por qué bastaría

**Inicio a escala grande.** Elegir en cada fila un origen uniforme módulo $L$, usar sus bloques completos y descartar los dos bordes. El descarte cuesta $\le2(aL+\#P)=o(aM_r)$ por fila porque $M_r\ge n^{.629}-1$. Si $A_j$ es la densidad de un bloque de longitud $L$ empezando en $j$, entonces
$$
 \sum_{j=0}^{M_r-L}|A_j-a|^2
 \le (M_r+n^{.738})\,a/L=o(aM_r).
$$
Expandir cada clase en los caracteres $h/p$ con $1\le h<p$. Dos frecuencias distintas distan al menos $n^{-.738}$ en el círculo. Para un $p$, la suma de cuadrados de los coeficientes tras promediar en $L$ es a lo sumo $1/(Lp)$ por ortogonalidad, dado que $L<p$. Aplicar por dualidad la [gran criba, Green y Harper, proposición 3.1, p. 8](https://arxiv.org/pdf/1311.6176v1#page=8). La matriz y su adjunta tienen igual norma. El margen en el exponente es $.629+.110-.738=.001$. Cauchy da $\sum_j A_j^2\le a^2M_r+o(aM_r)$. Todos los errores son uniformes.

**Descenso.** Dividir una raíz completa en mitades hasta encontrar un bloque de densidad $t>2$ o de longitud $H_0$. También se detiene una raíz que ya supere 2. Usar el potencial por índice $\Phi(t)=t-1+e^{-t}$. Es no negativo y $\Phi(t)\le t^2/2$ para $t\ge0$. Cada inicio completo es raíz con probabilidad $1/L$. Por el cálculo anterior el potencial total inicial esperado, sumado con los tamaños de las raíces, es a lo sumo $(.0015+o(1))V$.

Si las hijas tienen densidades $u,v$, escribir $m=(u+v)/2=D/(2H)$ e $h=(u-v)/2=\Delta/(2H)$. En todo padre que se divide, $|h|\le m\le2$. El aumento medio de potencial cumple
$$
 \frac{\Phi(u)+\Phi(v)}{2}-\Phi(m)
 =e^{-m}(\cosh h-1)
 \le \frac{\cosh 2-1}{4}e^{-m}h^2 \le .691 e^{-m}h^2.
$$
Se usa la serie de $\cosh$. El aumento del bloque lleva además un factor $2H$. La probabilidad de que empiece allí un padre que se divide es a lo sumo $1/(2H)$, sin ninguna hipótesis de independencia. Por tanto el coste total esperado de los aumentos es a lo sumo $.691Q$.

En las hojas de densidad superior a 2 se tiene $\Phi(t)\ge ((1+e^{-2})/2)t\ge .567t$, pues $\Phi(t)/t$ es creciente. Bajo (P) la fracción esperada de visitas en esas hojas no excede
$$
 \frac{.0015+.691\cdot.75}{.567}+o(1)<.92
$$
eventualmente. Descontados los bordes, al menos $.07V$ visitas quedan en hojas de longitud $H_0$ y densidad a lo sumo 2 para alguna elección de orígenes. Cada sitio de esas hojas tiene $d_r(j)\le 2H_0$.

**Vuelta al exponente.** En un entero $x$ con grados $d$ de $P$ y $s$ de $R$, el coste de solapamiento $(d+s-1)_+$ paga al menos $s$ cuando $d>0$. Las visitas recién contadas en $x$ son a lo sumo $2H_0s$. Así para toda elección el coste es al menos $.07V/(2H_0)$, una fracción fija de $n$. Una sucesión de coberturas con cortes tendiendo a $1/e$ incluiría ambas bandas y tendría coste total $o(n)$ por Mertens y $\pi(n)=o(n)$. Esto es incompatible con (P). El argumento no da $0.36$ ni decide el límite de Erdős.

## 3. Qué es nuevo y qué puede fallar

En cada padre $2H\le L<\min P$ hay a lo sumo un acierto por primo. Sea $\epsilon_p$ igual a $1$ a la izquierda, $-1$ a la derecha y cero fuera. Entonces $D=\sum\epsilon_p^2$, $\Delta=\sum\epsilon_p$. La diagonal de (P) cuesta a lo sumo $V/H_0$, pues cada visita pertenece a lo sumo a $2H$ padres por escala. Para los términos con $p\ne p'$ se conserva el signo y se tiene exactamente
$$
 \epsilon_p\epsilon_{p'}e^{-D/(2H)}
 =e^{-1/H}\epsilon_p\epsilon_{p'}\!
   \prod_{\ell\in P\setminus\{p,p'\}}
       \big(1-(1-e^{-1/(2H)})\epsilon_\ell^2\big).
$$
El producto restante depende del inicio y de la fila. Reemplazarlo por su promedio sin controlar la correlación sería el paso delicado. Las parejas de primos distintos que aciertan en el mismo sitio tienen signo positivo y no se pueden retirar.

**Referencia sin aritmética.** Extender por cero cada fila y promediar la partición de todos los enteros, sin detenerla hasta $H_0$. Como $\cosh h-1\ge h^2/2$, el aumento total esperado es al menos $Q/2$ incluyendo los padres interiores. El potencial de las hojas es a lo sumo $V$ ya que $\Phi(t)\le t$. Esto da $Q\le2V$ para cualquier sucesión no negativa. Obtener solo $O(V)$ dejaría intacto el problema.
