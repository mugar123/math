# Ciclos inducidos por la traza de paseos cerrados

Ronda 7. Esta prueba combina el paseo reversible sugerido por Unión con un recuento espectral de colisiones. Evita toda hipótesis de expansión. Se preservan las etiquetas distintas, los contactos distintos, la concordancia y la ausencia de incidencias adicionales entre las etiquetas y los contactos elegidos.

## 1. Resultado

En las hipótesis de [ciclos §1](ciclos.md), sea $L=\log n$ y $m\ge2$ entero, posiblemente creciente. Con una constante suficientemente grande $C$ podemos tomar simultáneamente
$$
 \boxed{h=\lceil L\rceil,\qquad K=\lceil C m L^3\rceil,\qquad
 \text{$m$ caminos paralelos de longitud exactamente $h$}.}
$$
Se requiere $K\le n^{1-2v}$ para disponer de los tramos necesarios. La constante depende solo de los parámetros fijos y las cotas inferiores de masa recíproca. En particular para dos caminos se obtiene un ciclo de $2\lceil L\rceil$ parejas y una identidad entera
$$
 \sum_{i=1}^{2\lceil L\rceil} k_i p_i q_i=0,\qquad
 0<|k_i|\ll L^3
$$
con todos los factores primos distintos. Para $m$ fijo los contactos caben en un intervalo de longitud $O(n^{2v}L^4)$.

## 2. Matrices marcadas

Usamos la poda de [ciclos §2](ciclos.md) y la transición de [paseo §1](paseo.md). Los estados son las ventanas supervivientes $V$, con grados $d_V\ge c\alpha K$ y $\alpha\gg 1/L$. En cada contacto $x$ hay $N_x\ge cT^2$ ventanas supervivientes y menos de $2T$ primos de $S$. La matriz estocástica $P$ elige un contacto uniforme en $V$ y luego una ventana incidente $U$ mediante la matriz simétrica $Q_x$ con entradas $\le 2/N_x$ y soporte en parejas disjuntas. Denotamos por $B_x$ la parte de esa transición que usa el contacto $x$, así
$$P=\sum_x B_x,\qquad B_x(V,U)=Q_x(V,U)/d_V$$
si ambos estados inciden en $x$, y cero en otro caso. Tanto $P$ como cada $B_x$ son autoadjuntas con los pesos $d_V$. Sus entradas son no negativas. La ventana siguiente es distinta y el contacto entre dos ventanas que se comunican está determinado de manera única.

Para cada primo $r\in S$, $D_r$ denota el proyector diagonal sobre las ventanas cuya pareja contiene $r$. Definimos
$$
 F_r=(I-D_r)\left(\sum_{x\in R_r}B_x\right)(I-D_r).
$$
Esta matriz marca los pasos cuyo contacto recibe $r$ pero ninguna de sus dos parejas lo contiene. También es autoadjunta. Escribamos $b=1/(c\alpha K)$. Si $\mathbf1$ es el vector constante, se tienen las cotas entrada a entrada
$$
 \begin{split}
 \sum_x B_x^2\mathbf1&\le b\mathbf1,\\
 \sum_r F_r^2\mathbf1&\le 2Tb\mathbf1,\\
 \sum_r D_rP^2D_r\mathbf1&\ll (b/T)\mathbf1.
 \end{split}\tag{1}
$$
En la primera usamos $B_x\mathbf1\le b\mathbf1$ y sumamos. En la segunda, si la ventana inicial no lleva $r$, tiene a lo sumo un punto de $R_r$ por unicidad de la intersección triple. Así $F_r\mathbf1\le b\mathbf1$ y $\sum_r F_r\mathbf1\le2T\mathbf1$. En la última, partiendo de una ventana que lleva $r$, el paso siguiente llega a una ventana que no lo lleva. Desde ella para volver a usar $r$ hay un único contacto posible como máximo, y en él hay menos de $2T$ parejas que llevan $r$, cada una de probabilidad condicional $\le2/(cT^2)$. En la ventana inicial solo hay dos elecciones de $r$. Esto prueba (1).

Todas las matrices sumadas a la izquierda de (1) son semidefinidas positivas en el espacio con pesos $d_V$. Las cotas de suma de filas acotan sus normas de operador en ese espacio por el radio espectral. Para cualquiera de esas matrices $G$ y cualquier potencia par $P^{2k}$ se sigue
$$
 0\le\operatorname{tr}(GP^{2k})\le\|G\|_{\rm op}\operatorname{tr}(P^{2k}). \tag{2}
$$

## 3. Tres tipos de colisión

Sea $a=2h$. Consideramos trayectorias cerradas de $a$ pasos con peso igual al producto de las probabilidades de transición, sumando sobre todos los estados de inicio. El peso total es $\operatorname{tr}(P^a)$. No hay factor de probabilidad inicial. Esta medida es invariante por rotación de los pasos. Usamos una base real ortonormal de vectores propios de $P$ en el espacio ponderado, con autovalores $\lambda_s$. Las entradas en esa base de las otras matrices autoadjuntas son simétricas.

**Contacto repetido.** Para dos pasos distintos, el peso que usa el mismo contacto es
$$
 \sum_x\operatorname{tr}(B_xP^i B_xP^{a-2-i})
 \le\sum_x\operatorname{tr}(B_x^2P^{a-2})\le b\operatorname{tr}(P^{a-2})
$$
para $0\le i\le a-2$. En efecto cada sumando espectral tiene la forma $|(B_x)_{st}|^2\lambda_s^i\lambda_t^{a-2-i}$. Al pasar a valores absolutos, la desigualdad media geométrica-aritmética ponderada entre los exponentes extremos $0,a-2$ y la simetría dan el primer paso. El último usa (1) y (2).

**Primo repetido en las parejas.** En ventanas consecutivas es imposible. A distancia $2\le i\le a-2$ el peso de colisión es a lo sumo
$$
 \sum_r\operatorname{tr}(D_rP^iD_rP^{a-i})
 \le \sum_r\operatorname{tr}(D_rP^2D_rP^{a-2})
 \ll (b/T)\operatorname{tr}(P^{a-2}).
$$
Es el mismo argumento, esta vez entre exponentes extremos $2,a-2$. Incluye la repetición de una ventana. No se cuenta como repetición escribir el estado inicial una segunda vez para cerrar el paseo.

**Incidencia adicional.** Si no hay primo repetido en las parejas, toda incidencia adicional corresponde a una pareja que lleva $r$ y a un paso no adyacente marcado por $F_r$. El peso está acotado por
$$
 \sum_r\operatorname{tr}(D_rP^i F_rP^{a-1-i}),
 \qquad 1\le i\le a-2.
$$
Tras pasar a valores absolutos en la base propia, por simetría y convexidad entre los exponentes $1,a-2$ se acota por
$$
 \sum_{r,s,t}|(D_r)_{st}(F_r)_{st}|\,|\lambda_s|\,|\lambda_t|^{a-2}.
$$
Cauchy da como cota
$$
 \left(\sum_r\operatorname{tr}(D_rP^2D_rP^{a-2})\right)^{1/2}
 \left(\sum_r\operatorname{tr}(F_r^2P^{a-2})\right)^{1/2}
 \ll b\operatorname{tr}(P^{a-2}).
$$
Aquí se compensan exactamente los factores $T^{-1}$ y $T$ de (1).

Sumando sobre posiciones del paseo, la fracción de peso de ciclos que incumplen alguna de las condiciones es a lo sumo
$$
 C_0 h^2 b\,\frac{\operatorname{tr}(P^{2h-2})}{\operatorname{tr}(P^{2h})}
 \ll \frac{L^3}{K}. \tag{3}
$$
En efecto, si $N$ es el número de estados, Hölder da para el cociente la cota $(N/\operatorname{tr}(P^{2h}))^{1/h}\le N^{1/h}=O(1)$ porque $1$ es autovalor, $N\ll n/K$ y $h\ge L$. La prueba acepta autovalores negativos y componentes desconectadas.

## 4. De dos a muchos caminos

Separamos cada trayectoria cerrada en dos caminos de longitud $h$ entre ventanas $V,U$, recorriendo la segunda mitad al revés. Condicionados los extremos, son independientes y siguen la misma ley de puente de $V$ a $U$. En efecto, por reversibilidad el factor $d_V/d_U$ que aparece al invertir la segunda mitad depende solo de los extremos. Por (3) hay dos extremos para los que la probabilidad condicional de un ciclo defectuoso es $\le C_1 L^3/K$. Son ventanas distintas con parejas disjuntas si esa cota es menor que uno.

Tomamos $2m$ puentes independientes con esos extremos. Llamamos malo a un par de índices si sus caminos concatenados, invirtiendo el segundo, dan un ciclo defectuoso. El número esperado de pares malos es a lo sumo $\binom{2m}{2} C_1 L^3/K<m$ al elegir $C$ grande. En una realización con menos de $m$ pares malos eliminamos un índice por cada uno de ellos. Restan al menos $m$ caminos dos a dos compatibles. Como toda infracción de las condiciones de [ciclos §1](ciclos.md) se ve ya en uno o dos caminos, se cumplen a la vez todas las conclusiones.

## 5. Alcance

Se requieren las congruencias exactas para que las diferencias entre contactos de una ventana sean múltiplos de su producto de primos. El recuento de colisiones usa la unicidad y la poda, de modo que por sí solo no contradice un modelo combinatorio. La conclusión aritmética añade muchas ecuaciones entre productos de primos con coeficientes pequeños y extremos comunes. La existencia abstracta de esas ecuaciones no implica una imposibilidad de cobertura.
