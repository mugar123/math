# Cruce en el umbral de raíz cuadrada, sin pérdidas en el número de ventanas

Refuerzo de [cruces](cruces.md) tras su revisión por Proyecciones. Los ingredientes adicionales son su idea de conservar las abscisas repetidas y promediar con peso en el grado de cada componente, y [Binyamini–Cluckers–Novikov, arXiv:2302.04209v2, Theorem 1](https://arxiv.org/abs/2302.04209v2) para componentes de grado grande. Usamos el determinante de incidencias parciales de [pendientes, §2](../ronda5/pendientes.md).

## 1. Estimación de colas

En la situación de [cruces, §1](cruces.md), supongamos ahora que las ventanas disjuntas en cada columna tienen longitud entre $K$ y $2K$, con $n^b\le K\le n^{u-\epsilon}$ para $b,\epsilon>0$ fijos. Para una lista $B\subseteq S$ de $s\ge1$ primos y un umbral entero $L\ge1$ con
$$
 C\sqrt{sK}\le L\le s
$$
marcamos en cada punto de cada ventana a lo sumo $L/4$ etiquetas de $B$ que aciertan allí y no son ninguno de los dos primos de la pareja de la ventana. Entonces para $C$ suficientemente grande en función de $b,u,v,\epsilon$, el número total $F$ de ventanas con al menos $L$ marcas satisface
$$
 \boxed{F\ll K (s/L)^2.}\tag{1}
$$
La lista y todas las marcas pueden elegirse conociendo todos los datos. No hay factores $n^\epsilon$ ni logarítmicos en (1). En particular, para una lista de tamaño $O(KD)$ con $D\to\infty$, si $D=o(K^2)$ y se marcan a lo sumo $O(D)$ etiquetas por punto, solo $O(KD)$ ventanas pueden contener más de $C'K\sqrt D$ etiquetas de la lista, con $C'$ suficientemente grande. Es trivial si el umbral supera el tamaño de la lista.

## 2. Selección de una componente

Sea $A=s/L\ge1$. Un módulo tiene a lo sumo $A$ ventanas excepcionales, pues cada primo de la lista ajeno al par acierta a lo sumo una vez en toda la columna. Conservamos todas las ventanas excepcionales y elegimos exactamente $L$ de sus marcas. Levantamos los primeros $K$ puntos de cada ventana mediante $(X,Y)=(M_e,z_e+jM_e)$, $0\le j<K$, como en [cruces, §2](cruces.md). Todos los $FK$ puntos son distintos, incluyendo los de igual abscisa por disjunción de las ventanas. Cada uno tiene esas $L$ marcas con pendientes entre $-2K$ y $2K$.

Si falla (1), pasamos a una subsucesión con $F/(K A^2)\to\infty$. El determinante de pendientes con $R=\lceil C_0 K A\rceil$ y $N=(R+1)(R+2)/2$ es nulo en cualquier muestra de $N$ puntos. En efecto el término positivo dividido por $\log n$ es al menos $uL^2/(5Ks)$ y el sustraído es $O(L/R)=O(L^2/(C_0 K s))$. Primero se fija $C_0$ grande y luego $C$ grande, de modo que quede una cota inferior mayor que la constante de altura en pendientes (2). Hay $FK\gg R^2$ puntos, con cociente tendiendo a infinito. Tomamos por tanto una curva de grado $\le R$ que contiene todos los puntos.

Las componentes verticales ocasionan la pérdida de a lo sumo $RA=O(K A^2)=o(F)$ ventanas, que eliminamos. Aplicamos el recuento por Bézout de [cruces, §3](cruces.md) a los pares de puntos **dentro de cada una de las ventanas levantadas**. Para un desplazamiento fijo $T_\ell(X,Y)=(X,Y+\ell X)$, un primer punto determina el segundo, incluso si hay otras ventanas de igual abscisa. Por tanto siguen siendo $\le2K R^2=o(FK^2)$ los pares donde las componentes asignadas no son trasladadas exactas. Se sigue como allí que $\gg FK$ puntos pertenecen a componentes de grado $\le2R/K$.

Como la suma de grados es $\le R$, alguna de esas componentes irreducibles sobre $\mathbb C$ de grado $d\ll A$ contiene un número $M$ de puntos asignados con
$$
 M\gg FKd/R,\qquad M/(K A d)\to\infty.\tag{2}
$$
No descartamos ninguna repetición de abscisa. Tenemos $M>d^2$, así que por interpolación y Bézout la ecuación de la componente es proporcional a una ecuación primitiva entera, de logaritmo de altura $O(d^3\log n)$, como se demuestra en cruces §4.

**El grado es acotado.** En efecto, por el teorema de Binyamini–Cluckers–Novikov, en altura $n^2$ basta la cota $O(d^2 n^{4/d}(\log n)^{O(1)})$ para esos puntos enteros. Si $d\ge d_0>8/b$ esto es $o(K A d)$ por $d\ll A$ y $K\ge n^b$, contradiciendo (2). Así $d<d_0$ independientemente de $C$. Esta aplicación usa la dependencia cuadrática en el grado y la existencia de $K/2$ copias trasladadas de la componente.

## 3. Criba de pares de coordenadas

Para cada pendiente $|\ell|\le 2K$ se eliminan los primos para los cuales la ecuación de la componente $G(X,a_r+\ell X)$ se anula idénticamente módulo $r$. Salvo el caso de una recta con esa pendiente, son $O_{b,u}(1)$ primos por el argumento del resultante de [cruces, §4](cruces.md) con $d$ acotado. En el caso lineal se eliminan solo las marcas realizadas con esa pendiente exacta, de coste $\le L/4$ por punto por ser todas del mismo centro. Como $L/K\ge C^2$, el coste de los demás $O_{b,u}(K)$ primos es también $\le L/4$ al elegir $C$ suficientemente grande.

La fracción $\beta_r$ de los $M$ puntos marcados válidamente en $r$ corresponde a lo sumo a $5Kd$ pares de residuos $(X,Y)\bmod r$, una vez que la pendiente y $X$ fijan $Y$. Para cualesquiera dos puntos distintos elegimos una coordenada en que difieren. Todo primo en que coincidan las dos coordenadas divide esa diferencia no nula. Cauchy y suma sobre pares ordenados distintos dan entonces
$$
 \sum_r\left(\frac{\beta_r^2}{5Kd}-\frac{\beta_r}M\right)\log r\le 2\log n.
$$
Usando $L/2\le\sum\beta_r\le L$, el término positivo dividido por $\log n$ es $\ge uL^2/(20Kds)$ y el sustraído $O(L/M)=o(L^2/(Kds))$ por (2). Esto es imposible para $C$ suficientemente grande. Todas las restricciones sobre $C$ son independientes de $n,s,L$. Queda probado (1).

## 4. Aplicación a centros concordantes

En [cruces, §6](cruces.md) se puede elegir $D\to\infty$ con $D=o(K^2)$. Para toda lista de tamaño $O(KD)$, después de cualquier historia, la probabilidad de acertar en la etiqueta de la nueva ventana es ahora
$$ O(D^{-1}+D^{-1/2})=O(D^{-1/2}). $$
En efecto, cada ventana vecina tiene probabilidad $O(1/(K D^2))$ y solo $O(KD)$ están en la excepción de (1). En las demás la fracción de marcas de la lista es $O(D^{-1/2})$. No se exige que los centros tengan grados acotados superiormente, pues las $D$ marcas por centro se eligen con libertad.
