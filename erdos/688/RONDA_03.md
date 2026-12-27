# Erdős 688 · Tercera ronda

**22 de diciembre de 2026** · [Resumen](README.md) · [Segunda ronda](RONDA_02.md) · [LeanMarathon](LEANMARATHON.md) · [Auditoría de Lean](AUDITORIA.md) · [Cuaderno](Erdos688.ipynb)

**El caso general sigue abierto.** Para cada primo $n^c<p\le n$ se elige una clase módulo $p$. Sea $\varepsilon_n$ el supremo de los cortes $c$ que permiten cubrir todos los enteros de $[1,n]$. La cota superior incondicional verificada en el proyecto sigue siendo $\limsup\varepsilon_n\le1/e$. Las dos preguntas originales piden estimar $\varepsilon_n$ y decidir si tiende a cero.

| Avance | Resultado | Estado |
|---|---|---|
| Concentración a $c=0.36$ | Una cobertura exige más de $n^{0.723}$ posiciones críticas con $5\le d<n^{0.139}$ | [Lean](CriticalMiddle.lean) para todo $n$ suficientemente grande |
| Tamaño de una unión local | $L^{3/4}/(128(2\log L)^{2/3})$ | [Lean](TripleUnion.lean). La meta sigue siendo $L/8$ |
| Valor exacto | $\varepsilon_{71}=\log 3/\log 71$ | [Lean](Exact71.lean) y [recuento independiente](concentracion/ronda3/verificar.py) |
| Clases de un centro hasta $n/4$ | Umbral $\kappa=1$ con el punto de igualdad pendiente | [Suficiencia escrita](concentracion/ronda3/innovacion.md) y [necesidad en Lean](CenterParity.lean) bajo la ley de los lisos |
| Clases de un centro hasta $n/6$ | Se alcanza $\kappa=1.05$ y se exige $\kappa<1.139202$ | [Construcción](concentracion/ronda3/sexto.md) y [cota superior](concentracion/ronda3/coste.md) escritas, con dos cálculos exactos independientes en cada caso |

El parámetro $\kappa$ pertenece a la construcción inferior, definida en la sección 4. Aumentarlo manteniéndolo fijo no resuelve la cuestión del límite cero. Los resultados escritos son argumentos de trabajo revisados internamente. Su prioridad y su aceptación por la comunidad no se han establecido.

## 1. Qué exigiría una cobertura a 0,36

Llamamos $t=t(m)$ al número de aciertos de todos los primos en $m$, $d=d(m)$ al de los que no superan $\sqrt n$ y $j=j(m)$ al de los que no superan $n^{0.42}$. Escribimos $k=d-j$. El coste de un acierto redundante es una unidad, de modo que cualquier cobertura tendría $\sum_m(t-1)_+\le (\log(25/9)-1+o(1))n$. Los pares entre dos clases de primos pequeños se cuentan por el teorema chino del resto, con un error de a lo sumo uno por pareja.

[WeightedPairs.lean](WeightedPairs.lean) y [CriticalLoad.lean](CriticalLoad.lean) asignan a cada posición la cantidad
$$
A(m)=\big(j(j-1)+4jk-6(t-1)_+\big)_+.
$$
Una posición es **crítica** si $A(m)>0$. Ello exige $j\ge2$ y $d\ge5$. La masa total de $A$ sería al menos $0.0013n$ para $n$ suficientemente grande. El margen viene de
$$
s^2+4su-6(\log(25/9)-1)>0.0013,\qquad s=\log(7/6),\quad u=\log(25/21).
$$
También se cumple $A\le4dj$ y $2A\le3(d-4)_+(d-1)_+$. Por ello interesa saber en cuántas posiciones se puede acumular $dj$.

### Cómo se limita la concentración

1. [TripleRow.lean](TripleRow.lean) y [TripleMass.lean](TripleMass.lean) descomponen los aciertos en filas de un primo $q$. En cada fila se estudian clases de otros primos en los índices de esa fila. Dos de estos primos no dividen una misma diferencia no nula de índices, pues el producto de los tres supera $n$.
2. En los tramos densos, [FanSparse.lean](FanSparse.lean) aplica dos veces Roth para obtener [un patrón de seis índices](concentracion/ronda3/patron-roth.md) estrictamente posteriores a un origen marcado. Si un tercer primo $r$ acierta en ese origen, los pasos se agrupan por su residuo módulo $r$. [FanFiber.lean](FanFiber.lean) recupera los datos de cada paso sin contarlo dos veces y [SixPattern.lean](SixPattern.lean) acota su número por una potencia $7/4$ del tamaño de las proyecciones.
3. [FanEnergy.lean](FanEnergy.lean), [FanTotals.lean](FanTotals.lean), [FanLower.lean](FanLower.lean) y [FanRow.lean](FanRow.lean) suman sobre los residuos por recuento de diferencias y acotan la contribución de cada fila. [FanScales.lean](FanScales.lean) fija las escalas $H=\lceil n^{3/550}\rceil$, $W=\lceil n^{76/550}\rceil$, $K=H^4W$ y $R=H^5W^4$.
4. [FanMass.lean](FanMass.lean) obtiene uniformemente $\sum_{m\in U}j^2=o(n)$ y $\sum_{m\in U}dj=o(n)$ si $|U|\le n^b$ para $b<199/275$. De $\sum d^2\le2n$ se sigue que para $\theta>38/275$ las posiciones con $d\ge n^\theta$ no pueden aportar una proporción fija de $A$.

Para $M_\theta=\{m:A(m)>0,\ d<n^\theta\}$ y $E_4(S)=\sum_{m\in S}(d-4)_+(d-1)_+$, [CriticalMiddle.lean](CriticalMiddle.lean) da simultáneamente
$$
|M_\theta|>n^b,\qquad
\sum_{m\in M_\theta} A(m)\ge0.001299n,\qquad E_4(M_\theta)\ge0.000866n
$$
para cualquier $b<199/275$ y $\theta>38/275$ fijos. El teorema `critical_139` usa $b=0.723$, $\theta=0.139$. **El paso pendiente** en `limsup_le_of_critical_bound` es probar, por ejemplo, $E_4(M_{0.139})\le0.000865n$ para toda cobertura eventual. Ese enunciado aún es una hipótesis.

También se mantiene un resultado de mayor masa para un tramo más ancho. [APModerate.lean](APModerate.lean) fuerza $E_4\ge0.0019149n$ en $5\le d<n^\theta$ para cualquier $\theta>261/1400$. [APMass.lean](APMass.lean) controla el exceso en conjuntos de tamaño $n^b$ para $b<439/700$. La [nota de proyecciones](concentracion/ronda3/fibras.md) distingue la prueba Lean de los exponentes escritos que utilizan resultados externos.

### Restricciones adicionales con prueba escrita

* [Alta multiplicidad](concentracion/ronda3/alta.md) excluye las raíces de un polinomio entero común de grado a lo sumo cinco y altura $\le n^{0.004}$ para primos hasta $n^{0.64}$, incluso con una excepción de masa recíproca $10^{-5}$. [Revisión independiente](concentracion/ronda3/revisiones/pesos.md).
* [Soporte](concentracion/ronda3/soporte.md), [fibras](concentracion/ronda3/fibras.md) y [cinco aciertos](concentracion/ronda3/cinco.md) prueban, entre otras variantes, más de $n^{0.7287}$ puntos con cinco aciertos hasta $\sqrt n$ si quedan como máximo $4\cdot10^{-6}n$ huecos. Al admitir primos hasta $n^{0.515}$ se obtiene más de $n^{0.7313}$ puntos con cinco aciertos si quedan como máximo $15\cdot10^{-6}n$ huecos.
* [Franjas parciales](concentracion/ronda3/bandas.md) conserva más de $n^{0.714}$ puntos con tres aciertos aun suprimiendo hasta el 24 % de cada fila hasta $n^{3/7}$, si el indicador de la parte suprimida tiene norma de Fourier $\le n^{0.071}$ en la fila. [Revisión de los 1.588 vértices](concentracion/ronda3/revisiones/bandas.md).

## 2. Uniones de progresiones en un intervalo corto

Sea $V\subseteq[1,L]$ la unión de una clase arbitraria por primo $L^{3/4}<q\le L^{0.99}$. [FixedUnion.lean](FixedUnion.lean) ya reduce la meta $0.36$ a que $|V|\ge L/8$ para todo $L$ suficientemente grande y toda elección.

[LongUnion.lean](LongUnion.lean) obtiene primero la potencia $11/16$ con [diez posiciones](concentracion/ronda3/siete-doceavos.md). Los argumentos de [abanicos](concentracion/ronda3/abanicos.md) y [siete décimas](concentracion/ronda3/siete.md) superan el resultado escrito anterior. El avance principal usa [tres posiciones](concentracion/ronda3/tres.md) y [recuento por congruencias](concentracion/ronda3/espejo.md). Si $P$ primos elegidos cumplen $qr>L$ para cada pareja distinta y $4Kq<L$ para cada uno, [TripleIncidence.lean](TripleIncidence.lean) da, para la unión de tamaño $N$,
$$K^3P^2\le N^2(P+N).$$
Al escoger los primos de la primera franja diádica, [TripleUnion.lean](TripleUnion.lean) demuestra la cota de la tabla y en particular $|V|\ge L^b$ para todo $b<3/4$ fijo y $L$ suficientemente grande. La [mejora logarítmica escrita](concentracion/ronda3/logaritmo.md) da $|V|\gg L^{3/4}/\sqrt{\log L}$. El cociente entre esa cota y $L$ todavía tiende a cero.

El [argumento de fase común](concentracion/ronda3/fases.md) sí da $L/8$ para más del 74 % de los $\theta$ de cada intervalo de longitud al menos $L^{-0.009}$ cuando se desplazan las clases iniciales por $\lfloor\theta q\rfloor$. La [revisión](concentracion/ronda3/revisiones/fases.md) detalla por qué no se obtiene la constante para toda elección inicial fija.

## 3. Restricciones simultáneas sobre las clases

[BandLoss.lean](BandLoss.lean) prueba uniformemente en $0.36\le c\le0.40$ que, con $U$ huecos,
$$
\sum_{n^c<p\le n}\lceil n/p\rceil +U
\ge n+\frac{n^{2-3c}}{15\log n}.
$$
El término adicional es sublineal. La constante mejora en un factor $51.2$ la de la ronda anterior en $c=0.36$.

[Las listas de residuos](concentracion/ronda3/listas.md) y [la predicción por rondas](concentracion/ronda3/revelacion.md) usan la criba grande para estudiar si las clases de grupos diferentes son compatibles. Para $c=0.36$ y $U\le10^{-5}n$, desde cualquier grupo conocido cuya suma de inversos de los primos sea al menos $0.022$, las listas permiten identificar opciones para todos los demás salvo una masa menor que $0.022$ en un número acotado de rondas. Su longitud es $O(\max(1,q^2/n))$ por primo. Sigue siendo necesario identificar los módulos que se revelan y la alternativa correcta. Para los primos $q>n^{0.97}$ la proporción de elecciones uniformes independientes que admiten alguna continuación es a lo sumo $\exp(-\Omega(n^{0.97857}))$. Una elección excepcional podría existir. Véanse las revisiones de [listas](concentracion/ronda3/revisiones/listas.md) y [predicción](concentracion/ronda3/revisiones/revelacion.md).

El resultado de [treinta centros](concentracion/ronda3/treinta.md) trata el lado grande de la raíz, dejando libres todos los primos pequeños. A $c=0.36$ y con a lo sumo $10^{-5}n$ huecos, treinta centros racionales $A/B$ con $B\le n^{0.00002}$ y $|A|\le n^{1.00002}$ no pueden explicar las clases de todos los primos de $(n^{0.5001},n^{0.9999}]$, incluso omitiendo primos de masa recíproca $0.0003$. Si se usan hasta $n^{0.00003}$ centros se exigirían $\gg n^{0.99994}$ posiciones con al menos 29 aciertos de los primos explicados. [Revisión independiente](concentracion/ronda3/revisiones/treinta.md).

## 4. Construcciones con un centro

Un entero positivo es $y$-liso si todos sus factores primos son $\le y$. Sea $\rho$ la función de Dickman, $L=\log n$, $y=n^{1/\rho^{-1}(\kappa/L)}$ y $b=\lceil n/2\rceil$. La clase de $b$ para cada primo mayor que $y$ cubre todos los puntos salvo las distancias lisas no nulas. El parámetro $\kappa$ mide su número en unidades de $n/L$. Al dejar libres los primos mayores que $n/J$ podemos emparejar o agrupar huecos, a cambio de cubrir también las posiciones que antes atendían esos primos.

| Clases fijadas en el centro | Construcción escrita | Obstrucción |
|---|---|---|
| Hasta $n/2$ | [Parejas](concentracion/ronda3/parejas.md) para $0<\kappa<(\sqrt{17}-1)/4$ | [CenterLimit.lean](CenterLimit.lean) y [CenterSmooth.lean](CenterSmooth.lean) excluyen valores estrictamente superiores bajo la ley de distribución |
| Hasta $n/4$ | [Ternas](concentracion/ronda3/ternas.md), [margen](concentracion/ronda3/margen.md), [octavo](concentracion/ronda3/octavo.md) y [aristas mixtas](concentracion/ronda3/innovacion.md) alcanzan todo $0<\kappa<1$ fijo | [CenterParity.lean](CenterParity.lean) excluye $\kappa>1$ bajo `SmoothLaw` |
| Hasta $n/6$ | [Reparto de 341 registros](concentracion/ronda3/sexto.md) con $\kappa=21/20$ | [CenterCuts.lean](CenterCuts.lean) da $\kappa\le7/6$ bajo `SmoothLaw`. [Pesos por tramos](concentracion/ronda3/coste.md) dan $\kappa\le1230338104/1079999993$ por escrito |

Las dos primeras filas no deciden la igualdad en el umbral. Las pruebas escritas de existencia usan la distribución de los lisos, estimaciones para primos y un emparejamiento de hipergrafos. En particular la tercera da
$$\varepsilon_n\ge\frac1{\rho^{-1}(1.05/\log n)}$$
para todo $n$ suficientemente grande según ese argumento. Los certificados racionales comprueban las capacidades y los márgenes de los repartos. La transferencia analítica y la existencia del emparejamiento en los enteros requieren las pruebas escritas. [CenterMoves.lean](CenterMoves.lean) y [CenterConstruction.lean](CenterConstruction.lean) formalizan la lógica de la construcción y una implicación para $0.8032$ con hipótesis explícitas. Revisiones de [parejas](concentracion/ronda3/revisiones/centro.md), [ternas](concentracion/ronda3/revisiones/umbral.md), [aristas mixtas](concentracion/ronda3/revisiones/innovacion.md), [un sexto](concentracion/ronda3/revisiones/sexto.md) y [pesos](concentracion/ronda3/revisiones/coste.md).

[El límite por paridad](concentracion/ronda3/impares.md) extiende [la barrera anterior](concentracion/ronda3/barrera.md) al caso en que el centro entero $b\in[0,n]$ y $1\le J\le y$ dependen de $n$. Una cobertura exigiría $\kappa\le 2-2\log2+\mathcal H(b/n)+o(1)\le2-\log2+o(1)$.

En el centro medio, [CenterUniform.lean](CenterUniform.lean) demuestra la obstrucción $\kappa>2-\log 2$ para $1\le J\le y(n)$ bajo la hipótesis `SmoothLaw`. También deduce de esa hipótesis el crecimiento de $y(n)$ cuando $\kappa>0$.

### Una comprobación finita de la necesidad de mover las clases

Para $n=71$ se permiten los primos mayores que 2. Con centro 36, si los primos hasta $z$ mantienen la clase del centro existe cobertura exactamente para $z<29$. Se pueden mover 29 y 31 y usar los primos mayores que 35. Fijar también 29 deja solo 11 plazas útiles para 12 huecos. Si se elimina 3, descontar los solapamientos con 5 descarta todas las coberturas. [CenterExample.lean](CenterExample.lean) y [Exact71.lean](Exact71.lean) comprueban ambas afirmaciones.

## 5. Reproducción y alcance

Ejecutar `bash verificar.sh` desde la carpeta del proyecto para compilar, tratar los avisos como errores, comprobar las dependencias axiomáticas y repetir los certificados numéricos. La [auditoría](AUDITORIA.md) relaciona cada declaración pública con su fuente. El [cuaderno](Erdos688.ipynb) es autónomo para los ejemplos, los dos certificados de un sexto y el lema inicial de Lean. Los teoremas asintóticos requieren el proyecto completo. La segunda comprobación del certificado de pesos usa NumPy si está disponible.

El orquestador integró las contribuciones de tres agentes GPT-6.3 Astra. El tablero Kanvas registra la revisión de cada entrega. El porcentaje de fichas verificadas no mide qué parte de la conjetura se ha demostrado.
