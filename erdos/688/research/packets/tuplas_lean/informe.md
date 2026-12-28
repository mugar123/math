# B-369 · Una cota de diámetro que bastaría para mejorar el exponente

Producción de Codex, lote 282, 28 de diciembre de 2026 UTC. Base e14be0d5f659826c8cf14ba55e3c81ed70f05ceb, rama r20/tuplas_lean en 3b66c143cfb2fb90f07b13f2d4bfadf7cc9a8291. Versiones del estado, prioridad y catálogo 164/15/347. El texto se entrega para revisión independiente.

## 1. Resultado

Un conjunto finito $A$ de enteros es admisible cuando omite al menos una clase de restos módulo cada primo. Escribamos $E=\limsup_n\varepsilon_n$ para el exponente del [#688](https://www.erdosproblems.com/688). Se prueba la implicación
$$
\begin{gathered}
  |A|\log M\le 1.02\,M\quad
  \text{para todo }A\subseteq[1,M]\text{ admisible y todo }M\text{ suficientemente grande}\\
  \Longrightarrow\quad
  E\le \exp\left(-1-\frac{1}{1021}\log\frac{375}{368}\right)
   <0.367873<1/e .
\end{gathered}                                                     \tag{1}
$$
También se prueba que basta suponer que, para todo $k$ suficientemente grande, cada conjunto admisible de $k$ enteros tiene diámetro al menos $0.99\,k\log k$. Es una versión más débil de la asintótica preguntada en el [#1204](https://www.erdosproblems.com/1204). Por contraposición, $E\ge0.367873$ exigiría violaciones estrictas de esa cota de diámetro para tamaños arbitrariamente grandes.

**Ambas premisas están abiertas.** La [prueba escrita de B-367](../primos_cofactores/informe.md) obtiene una ganancia mayor e intervalos completos de tamaños. Para (1) damos otra demostración. La idea de imponer un primo grande y un cofactor liso se inspira en [Ke Yu](https://doi.org/10.5281/zenodo.25472547), §3, como en B-367. Aquí no se necesita evaluar una integral con la función de Dickman ni usar el teorema de ese trabajo. Dos momentos y una inducción finita evitan el paso al límite en la distribución de los cofactores.

## 2. Un recuento uniforme de traslaciones

Fijemos $L=\log M$, $Y=M^{1/25}$, $P=\{p\le Y:p\text{ primo}\}$ y $0\le x\le M$ entero. Para $S\subseteq P$ y $t\ge1$ entero definimos
$$
 B(t,S)=\{h\in[1,M]\cap\mathbb Z:
    x+M+h=tk,\quad p\mid k,\ p\le M^{3/5}\ \Longrightarrow\ p\in S\}.
$$
Aquí $k$ es un entero positivo y la condición se exige a cada primo $p$. Escribimos
$$
 r_S=\prod_{p\in S}\left(1-\frac1p\right),\quad
 m_S=\sum_{p\in S}\frac{\log p}{p-1},\quad
 V_S=\sum_{p\in S}p\left(\frac{\log p}{p-1}\right)^2 .
$$
El objetivo de esta parte es
$$
                r_P L\, |B(1,P)|\ge1.021\, M.                    \tag{2}
$$
El umbral de $M$ no depende de $x$. El producto $r_P$ compensa la criba que aún hay que efectuar para los primos pequeños.

Para entender los coeficientes, si la valoración de $p$ toma el valor $j$ con probabilidad $(1-1/p)p^{-j}$ para $j\ge0$, la contribución a la media del logaritmo es $(\log p)/(p-1)$ y a la varianza es $p((\log p)/(p-1))^2$. Esta interpretación no supone independencia de divisibilidades en el intervalo. Usaremos la identidad algebraica correspondiente para el polinomio
$$
 Q(L,X,V)=L^2+LX-11((X-L/25)^2+V),\qquad
 q(t,S)=Q(L,\log t+m_S,V_S).
$$
Si $p\in P\setminus S$ y $S'=S\cup\{p\}$, se tiene
$$
 \begin{aligned}
 p\,q(t,S')&=(p-1)\,q(t,S)+q(tp,S'),\\
 p\,r_{S'}&=(p-1)\,r_S,\\
 |B(t,S')|&\ge |B(t,S)|+|B(tp,S')|.
 \end{aligned}                                                    \tag{3}
$$
La primera igualdad se comprueba al desarrollar el cuadrado en [TupleQuadratic](../../../TupleQuadratic.lean). La última se sigue de dos inclusiones disjuntas en [TupleBlocks](../../../TupleBlocks.lean). En el primer grupo $p$ no divide al cociente y en el segundo sí. Conservar $p$ en $S'$ permite sus potencias superiores.

## 3. La minoración que sobrevive a cada paso

Afirmo que, para todo $M$ suficientemente grande y simultáneamente para $x,t,S$ como en §2,
$$
             0.999\, M\, q(t,S)
             \ \le\ t L^3\, r_S\, |B(t,S)|.                      \tag{4}
$$
Siempre que $\log t\ge 2L/5$, el lado izquierdo es no positivo. En efecto, el valor de $Q(L,X,0)$ para $X=2L/5$ es $-16L^2/625$. Es decreciente desde ahí y $V_S\ge0$.

**Caso $S=\varnothing$.** Para $\log t<2L/5$ pongamos $W=M/t>M^{3/5}$ y $a=(x+M)/t\in[W,2W]$. Todo primo $a<p\le a+W$ produce el desplazamiento $h=tp-x-M\in B(t,\varnothing)$, sin repeticiones. Se obtiene uniformemente
$$
 |B(t,\varnothing)|\ge\pi(a+W)-\pi(a)\ge0.999\, W/\log W.           \tag{5}
$$
Para la última desigualdad se aplica el teorema de los números primos con coeficientes $0.9999$ y $1.0001$ en los extremos alto y bajo, respectivamente. Con $\log W\ge30000$ y $\log 3\le2$ se tiene $0.9998\log(a+W)\le0.9999\log W$. Se resta usando $a\le2W$. Las [cotas inferiores](../../../MassLower.lean) y [superiores](../../../Capacity.lean) proceden de la equivalencia asintótica de Mathlib para la función contadora con parte entera. Por otro lado,
$$
  (\log W)q(t,\varnothing)
       \le(L-\log t)(L^2+L\log t)
       =L^3-L(\log t)^2\le L^3.
$$
Así (5) implica (4). Véase [TupleWindow](../../../TupleWindow.lean).

**Inducción.** Una vez establecido (4) para $S$ y todo $t$, se demuestra para $S'$ por inducción en $\max(M-t,0)$. Si $t\ge M$ sirve el caso no positivo. Si $t<M$, entonces $tp>t$. Se suman (4) para $(t,S)$ multiplicada por $p-1$ y (4) para $(tp,S')$. Por (3) se obtiene (4) para $(t,S')$ multiplicada por $p$, lo que cierra las dos inducciones. [TupleStep](../../../TupleStep.lean) lleva a cabo el argumento con el mismo umbral para todos los parámetros.

**Evaluación.** Las cotas de [PrimeMass](../../../PrimeMass.lean) y [PrimeMassFactorial](../../../PrimeMassFactorial.lean) sobre la suma de $\log p/p$ y el resto de las potencias dan
$$
 L/25-3\le m_P\le L/25+5,\qquad V_P\le(L/25+1)m_P .
$$
En la segunda desigualdad se usa $p(\log p)/(p-1)=\log p+(\log p)/(p-1)\le L/25+1$ para cada sumando. Se sigue
$$
 0.999\,q(1,P)
 \ge0.999\left(L^2+L(L/25-3)-11\big(25+(L/25+1)(L/25+5)\big)\right)
 \ge1.021\,L^2
$$
para $L\ge100000$. La diferencia de los dos últimos polinomios tiene los tres coeficientes positivos en la variable $L-100000$, como comprueba además el programa. [TupleMoments](../../../TupleMoments.lean) y (4) dan (2). El umbral para la función contadora de primos sigue siendo asintótico.

## 4. Completar la criba en el conjunto libre

Fijemos una clase de restos para cada primo $M^{3/5}<p\le M$ y sea $R$ el conjunto de puntos de $[1,M]$ que no pertenecen a ninguna de ellas. Se suma (2) sobre $x\in R$ y se invierte el orden. Para algún **mismo** $h\in[1,M]$ el conjunto
$$
      X=\{x\in R:p\nmid x+M+h\text{ si }Y<p\le M^{3/5}\}
$$
satisface $r_PL\,|X|\ge1.021\,|R|$. Ya omite el resto $-M-h$ para cada primo del tramo intermedio. Ahora para cada $p\le Y$ se quita la clase menos poblada del conjunto que quede. Se conserva al menos la proporción $1-1/p$ en cada paso. El resultado $A\subseteq X$ cumple
$$
                 |A|L\ge r_P|X|L\ge1.021\,|R| .                   \tag{6}
$$
Omite una clase para cada primo que no exceda $M$. Para $p>M$ omite el cero. Por tanto es admisible. [TupleSieve](../../../TupleSieve.lean) se encarga de los primos pequeños, [TupleShift](../../../TupleShift.lean) de la traslación y [TupleTransfer](../../../TupleTransfer.lean) de la unión de las condiciones. La construcción también funciona si $R=\varnothing$.

Al aplicar la premisa de (1) a (6) resulta $|R|\le(1020/1021)M$. Esto demuestra la condición uniforme de [RowFractionBands](../../../RowFractionBands.lean) con $\delta=1/1021$ en $(M^{3/5},M]$.

## 5. El diámetro y el corte

Si la premisa de cardinal falla para $M$ arbitrariamente grande, con $k=|A|$ tenemos $k>M/\log M\to\infty$ y $\log k\ge\log M-\log\log M\ge0.999\log M$. Como $0.99\cdot0.999\cdot1.02>1$, el diámetro exigido por la otra premisa superaría $M$. Es imposible para $A\subseteq[1,M]$. [TupleDiameter](../../../TupleDiameter.lean) usa intervalos naturales $[a,b]$ y la condición $0.99 k\log k\le b-a$. Trasladar los conjuntos finitos preserva la admisibilidad y el diámetro.

Para terminar, se aplica [RowFraction.limit](../../../RowFractionCut.lean) de B-356 con $u=46/125$, $v=3/8$ y $\delta=1/1021$. Se cumplen $1/e<u<v=(3/5)/(1+3/5)$ y $v/u=375/368$. Como $\log(375/368)\ge7/375$ y $\exp d\ge1+d$, la cota estricta de (1) se comprueba usando $2.718281828<e<2.718281829$. [TupleGap](../../../TupleGap.lean) contiene la implicación de cada premisa y el enunciado por contraposición.

## 6. Reproducción y límites

Las fuentes iniciales están fijadas en el [catálogo](../../../docs/research/priority-state.json), ficha B-369 y relevo de autor. Se usaron las definiciones del [problema](../../../RealBridge.lean) y de las [franjas](../../../Bands.lean), la reducción formalizada en [B-356](../umbral_general_lean/alcance.md) y la motivación del §2 de [B-367](../primos_cofactores/informe.md). Los coeficientes del presente argumento se obtienen directamente.

El [programa](verificar.py) usa aritmética exacta. Para probar la partición de (3) con casos no vacíos se permite cualquier lista de los primeros primos hasta $M^{3/5}$. Se ensayan 63 ventanas, 360 particiones, 60 comparaciones de la doble suma y 540 casos de la identidad cuadrática. El código calcula los márgenes de los polinomios y acota $e$ con la serie hasta orden doce y una cola geométrica. Ejecución desde la raíz con Python 3, con y sin la opción de optimización. Se esperan los códigos 0 y 10 respectivamente.

    python3 research/packets/tuplas_lean/verificar.py
    python3 research/packets/tuplas_lean/verificar.py --self-test

La primera ejecución da CONTROL_OK y la segunda detecta nueve alteraciones. Los cálculos de ejemplos pequeños no son parte de la deducción asintótica. Las fuentes de Lean declaran sus dependencias axiomáticas con `#print axioms`.

La prueba no identifica el exponente óptimo ni demuestra una mejora general de $1/e$. La dificultad para aplicar (1) a todas las tuplas se expone en [B-368, §7](../cocientes_simultaneos/informe.md). Una vía que deja abierta esta deducción consiste en acotar la densidad de (6) solo para familias cuyo recuento siga alto tras muchas divisiones con el mismo traslado.
