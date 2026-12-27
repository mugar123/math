# Decimocuarta ronda · Cuántos huecos deja un centro exterior

**26 de diciembre de 2026.** El caso exterior significa que muchas de las clases pasan por el mismo entero $b$ situado fuera de $[0,n]$. Se ha determinado el orden del número de posiciones sin cubrir en varias franjas de distancia. Este resultado depende de la posición del centro y de la masa de los primos que no lo respetan. La cota general $\limsup\varepsilon_n\le1/e$ se mantiene. Las dos preguntas de [Erdős 688](https://www.erdosproblems.com/688) siguen abiertas.

## 1. Qué cuenta la prueba

Sea $\mathcal P$ un conjunto de primos hasta $n$, con una clase $c_p$ por primo. Llamamos $h$ al número de huecos entre 1 y $n$ y escribimos
$$
 V=\prod_{p\in\mathcal P}(1-1/p),\qquad L=\log n.
$$
Para clases elegidas al azar independientemente con distribución uniforme, la esperanza de $h$ sería $nV$. Aquí cada clase se puede elegir a propósito. La pregunta es cuándo podemos garantizar que $h$ está entre dos múltiplos positivos de $nV$.

Sea $a=-b$ si $b<0$ y $a=b-n-1$ si $b>n$. Las distancias de las posiciones al centro forman exactamente el intervalo $(a,a+n]$. Para un corte $Z$ se dejan libres todos los primos de $\mathcal P$ hasta $Z$. Se mide la masa de los cambios en el resto mediante
$$
 \tau=\sum_{\substack{p\in\mathcal P,\ p>Z\\c_p\not\equiv b\bmod p}}\frac1p.
$$
Las constantes implícitas en cada estimación son uniformes para la elección de las clases y de la familia de primos, con las dependencias señaladas. Las demostraciones asintóticas son escritas, bajo los teoremas de distribución citados. La parte de Lean se precisa en el apartado 4.

## 2. Resultados según la altura

**Exponente absoluto.** [C‑23](research/packets/cribasigno/alcance.md) proporciona un $\sigma>0$ absoluto. Con $Z=n^\sigma$ y $n^{1+\eta}\le a\le n^{40/21-\eta}$, para $\eta>0$ fijo en la zona no vacía, se cumple $h\asymp_\eta nV$ si $\tau/V$ es suficientemente pequeña. En [la prueba](research/packets/cribasigno/informe.md) hay una fórmula que retiene el factor $\log K/L$ en otras regiones. La [revisión independiente](research/reviews/exteriorlejano/informe.md) depende del teorema 2.3 de [Alweiss y Luo](https://arxiv.org/abs/1707.05437v1), cuya demostración figura como esbozo. Se documentó la versión con su teorema 2.2, atribuido a Kumchev, que llega hasta $100/53-\eta$.

**Exponente explícito.** Para $1<A<12/7$ y $2n\le a\le n^A$, tomamos $Z=n^s$ con $0<s<S(A)$ fijo. El [resultado de C-28](research/packets/ordenexterior/alcance.md) es
$$
 c_{A,s}\,nV\frac{\log(a/n)}{L}-2n\tau\le h\le CnV,\qquad
 S(A)=\begin{cases}
 1/2-A/4&1<A<5/3,\\
 1/2-11A/40&5/3\le A<12/7 .
 \end{cases}
$$
Por ejemplo, con $A=3/2$ cabe todo $s<1/8$ positivo. Para concluir que $h$ tiene orden $nV$ se exige $a\ge n^{1+\eta}$ con $\eta>0$ fijo y masa excepcional suficientemente pequeña respecto de $V$. La [lectura independiente de C-25 y C-28](research/reviews/mezclaalta/informe.md) usó la formulación de Thorner. Se cotejó después el [corolario del teorema 1 en la fuente primaria](research/prior_work/timofeev.md). Las dos estimaciones no usan el teorema 2.3 de Alweiss y Luo.

**Hacia el extremo $20/11$.** [C-29](research/packets/modulosaltos/informe.md) estudia $12/7\le A<20/11$ con la segunda expresión de $S(A)$. Separa el módulo en dos partes. En la primera conserva la masa real de los primos de la progresión. En la segunda utiliza una estimación relativa a esa masa. La [nota bibliográfica](research/prior_work/timofeev.md) identifica la errata de notación del teorema 2 y la interpretación empleada. La [revisión independiente](research/reviews/especiales/informe.md) no encontró objeción bajo la forma citada de ese teorema y las otras premisas indicadas. Los [dos pasos añadidos](research/packets/modulosaltos/alcance.md) detallan la uniformidad al subir el orden y el paso a subfamilias.

## 3. Modelo hasta un cuarto

Sea $\rho$ la función de Dickman, $\rho(u)=1/L$ e $y=n^{1/u}$. Se seleccionan todos los primos de $(y,n]$, con una clase libre para cada uno excepto en el intervalo indicado.

| Distancia inicial $a$ | Primos que deben pasar por $b$ | Huecos garantizados |
|---|---|---|
| $0\le a\le n L^B$, $B\ge0$ fijo | $n^{0{,}251}<p\le n/4$ | Al menos $(1/3-o_B(1))n/L$ |
| $nL\le a\le n^A$, $1<A<12/7$ | $n^s<p\le n/4$, $0<s<S(A)$ | Al menos una constante por $n(\log L)/(Lu)$ |
| $n^{1+\eta}\le a\le n^A$, mismos $A,s$ | $n^s<p\le n/y^\lambda$ para cierto $\lambda>0$ | Entre dos constantes por $n/u$ |
| $n^{1+\eta}\le a\le n^{40/21-\eta}$ | $n^\sigma<p\le n/y^\lambda$ para ciertos $\sigma,\lambda>0$ | Entre dos constantes por $n/u$ bajo la referencia de C‑23 |

La [prueba del primer renglón](research/packets/extproximo/alcance.md) cuenta candidatos a la vez para todos los primos bajos que cambiaron de clase. Intercambia el mayor factor primo para localizar suficientes productos en la ventana necesaria. El [revisor](research/reviews/ventanaext/informe.md) detectó una ambigüedad bibliográfica en la copia recibida. La fórmula (1.5) del artículo de Gorodetsky identificado en la nota basta en ese paso. El segundo renglón tiene una [prueba directa](research/packets/extaltura/alcance.md). El factor $\log L/u$ tiende a infinito. El caso $b\in[0,n]$ se trata en la [síntesis del modelo interior](CENTRO_CUARTO.md).

## 4. Qué verifica Lean

* [SieveBand](SieveBand.lean) demuestra la fórmula del polinomio superior de Bonferroni de orden par y acota la cola. [SieveExpand](SieveExpand.lean) recoge los errores de los productos sobre bandas de primos.
* [SieveTransfer](SieveTransfer.lean) formaliza la comparación $YU-P(U-I)\le PI$. Aquí $P$ indica que el número es primo, $Y\le P$ puede ser negativo, $I$ indica la evitación de todas las clases estudiadas y $U\ge I$ es no negativo. Se sustituye $U-I$ por su cota y se suma en los intervalos.
* [OutsideRows](OutsideRows.lean) y [OutsideResidue](OutsideResidue.lean) formalizan las dos orientaciones y el único residuo no nulo prohibido al primo $\ell$ cuando la distancia es $k\ell$ y el primo de la clase desplazada no divide a $k$.
* [OutsideProducts](OutsideProducts.lean) y [OutsideCharge](OutsideCharge.lean) prueban que las parejas admitidas identifican posiciones distintas y que las excepciones cuestan como máximo $2n\tau$.
* [OutsideSieve](OutsideSieve.lean) y [OutsideBalance](OutsideBalance.lean) conectan estos resultados. Con la lista de cofactores de la estructura `Cofactors` y las cotas por cofactor de `Budget`, si el saldo por cada $k$ es al menos $R/k$, se obtiene
$$
 h\ge R\sum_{k\in\mathcal K}\frac1k-2n\tau .
$$
En particular, un lado derecho estrictamente positivo da una posición concreta en el sentido de una conclusión existencial. La evaluación asintótica de las sumas y los teoremas externos siguen siendo hipótesis, y la declaración no es un puente formal al problema completo.

La [pasada serial](research/lean/273-serial.log) reprodujo los 273 módulos y confirmó las dependencias de 128 declaraciones seleccionadas. Se ejecutaron las 106 celdas del [cuaderno](Erdos688.ipynb), incluidas las 52 de código. Las secciones 50 a 52 ilustran el signo del minorante, los dos sentidos del intervalo y el promedio al completar las clases que faltan.


## 5. Comprobación reproducible

La [auditoría completa](AUDITORIA.md) de esta ronda revisó 1415 teoremas públicos en 273 módulos. Los únicos axiomas usados fueron los tres habituales de Mathlib, indicados para cada teorema en el informe. El programa de la raíz `verificar.sh` concluyó con código cero, incluidos los 73 paquetes de cálculo registrados y el cotejo de 31 revisiones con sus copias congeladas. La entrega conserva el estado de trabajo del inicio de la ronda siguiente. En particular B-109 ya figura entre los controles, mientras que los resultados todavía en estudio sobre el segundo término y el cambio de umbral no forman parte del dictamen de la ronda 14.

