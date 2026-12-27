# Erdős 688 · Cuarta ronda

**22 de diciembre de 2026** · [Resumen](README.md) · [Tercera ronda](RONDA_03.md) · [LeanMarathon](LEANMARATHON.md) · [Auditoría de Lean](AUDITORIA.md) · [Cuaderno](Erdos688.ipynb)

**El problema sigue abierto.** Para cada primo $n^c<p\le n$ se elige una clase módulo $p$. El supremo de los cortes que permiten cubrir $[1,n]$ se denota por $\varepsilon_n$. La cota superior general verificada en el proyecto se mantiene en $\limsup\varepsilon_n\le 1/e$. El objetivo intermedio es $0.36$. Ninguno de los resultados de esta ronda determina si $\varepsilon_n$ tiende a cero.

| Pregunta | Resultado | Evidencia |
|---|---|---|
| ¿Cómo se repartirían los solapamientos cerca de $1/e$? | Por debajo de la raíz, dos grupos de masa positiva tendrían casi la misma redundancia normalizada en media cuadrática. | [Lean](OverlapAgreement.lean) |
| ¿Podrían concentrarse todos en muy pocos enteros? | Dos franjas explícitas a ambos lados de la raíz necesitarían más de $n^{0.7927}$ posiciones comunes con más de $K$ aciertos de cada una, para todo $K$ fijo. | [Lean](JointBands.lean) |
| ¿Qué restricciones hay en intervalos más cortos que los primos? | En casi todas las ventanas consideradas, los aciertos comunes tienen que ocupar casi todas las clases de muchos módulos a la vez. | [Prueba escrita](concentracion/ronda3/cuarto.md) |
| ¿Cuánto da la construcción con centro hasta $n/6$? | El parámetro suficiente sube de $1.05$ a $1.1167$. Para el centro medio se mantiene la obstrucción por encima de $1.139202$. | [Prueba escrita y certificado](concentracion/ronda3/cadenas.md) · [obstrucción](concentracion/ronda3/coste.md) |
| ¿Sirve mover el centro? | Con un centro cualquiera hasta $n/J$ para $1\le J\le y$, sigue siendo necesario $\kappa<1.23942$. | [Prueba escrita y pesos racionales](concentracion/ronda3/doble.md) |

## 1. Qué implica que casi toda la capacidad se aproveche

En cada longitud permitimos que cambien las clases y el corte. Suponemos $n\to\infty$, $c_n\to1/e$ y que quedan $o(n)$ huecos. Son hipótesis sobre una posible sucesión. No sabemos si existe. El resultado vale también para cualquier subsucesión de longitudes.

Para un grupo de primos $S$, sean $d_S(m)$ el número de aciertos, $s=\sum_{p\in S}1/p$ y $g_S(m)=(d_S(m)-1)_+$. La pérdida total $W=\sum_m g_P(m)$ usa todos los primos admisibles $P$. Al restar el número de posiciones cubiertas del total de incidencias y aplicar Mertens, [OverlapLimit](OverlapLimit.lean) prueba $W=o(n)$.

El detalle que permite comparar dos grupos, incluso si se solapan, es descontar el primo repetido en cada par de aciertos. Para cada $m$,

$$0\le d_S d_T-d_{S\cap T}-g_Sg_T\le g_P.$$

Si ambos grados son positivos la diferencia es $g_{S\cup T}$. En otro caso se anula. Para primos distintos $p,q$ el número de aciertos simultáneos se desvía de $n/(pq)$ en a lo sumo uno. [OverlapKernel](OverlapKernel.lean) y [OverlapMoment](OverlapMoment.lean) combinan estas cuentas. Al desarrollar un cuadrado, los tres términos diagonales restantes contribuyen en total con signo favorable. Para $s,t>0$, [OverlapSync](OverlapSync.lean) da

$$\sum_{m=1}^n\left(\frac{g_S(m)}s-\frac{g_T(m)}t\right)^2\le
\left(\frac{|S|}s+\frac{|T|}t\right)^2+\frac{2W}{st}.$$

Si $S,T$ están bajo la raíz y $s,t\ge\delta>0$, dividir por $n$ da un lado derecho que tiende a cero, pues $\pi(\sqrt n)=o(\sqrt n)$. [redundancy_agreement](OverlapAgreement.lean) lo prueba en Lean aunque se elijan los dos grupos después de conocer la configuración. Esta conclusión se refiere a los aciertos en exceso del primero. No asegura que coincidan las posiciones de grado uno.

## 2. Cuántas posiciones necesitarían dos franjas a la vez

Sea $H$ el conjunto de posiciones donde $d_S>K$ y $d_T>K$. Para $S$ de primos mayores que $n^{0.36}$, tres primos distintos de $S$ pueden coincidir en un solo punto como máximo. [JointPower](JointPower.lean) usa la identidad $(d-1)_+^3=(d-1)_++d(d-1)(d-2)$ y tres aplicaciones de Cauchy. Si $D=\sum_{p\in S\cap T}1/p^2$ y
$$0\le z\le n(st-D)-|S||T|-(K+1)W,$$
[finite_shared](JointSupport.lean) da
$$z^6\le |H|\,(|S|^3+W)^2\,(nt^2+|T|^2)^3.$$

Tomemos $S$ hasta $n^x$ y $T$ hasta $n^b$, con $1/3\le x$, $1/2\le b$, $x+b<1$ y $s,t\ge\delta>0$. Bajo las hipótesis de la sección 1, [JointScale](JointScale.lean) y [JointLimit](JointLimit.lean) permiten tomar $z=\delta^2n/2$ para $n$ grande, uniformemente en todas las elecciones que cumplan $(K+1)W\le\delta^2n/6$. Así
$$\boxed{|H|\ge\frac{(\delta^2/2)^6}{500}\,n^{6(1-x-b)}.}$$
También se permite un $K$ creciente si cumple esa condición. Para cada $K$ fijo ocurre automáticamente. [JointBands](JointBands.lean) demuestra la masa de cada franja, absorbe la constante y obtiene los dos ejemplos siguientes. Los extremos de las franjas son exponentes. El extremo inferior se excluye.

| Franja de $S$ | Franja de $T$ | Exponente de la fórmula | Cota estricta verificada |
|---|---|---|---|
| $(0.36788,0.36795]$ | $(0.5,0.515]$ | $0.7023$ | $|H|>n^{0.702}$ |
| $(0.36788,0.367881]$ | $(0.5,0.500001]$ | $0.792708$ | $|H|>n^{0.7927}$ |

El segundo ejemplo se acerca al límite $3-6/e$ de este argumento. La primera franja es muy estrecha y el resultado es asintótico. No proporciona un umbral de $n$ de tamaño práctico. Una potencia menor que uno sigue siendo compatible con $W=o(n)$.

## 3. Restricciones adicionales por escrito

Las notas enlazadas de esta sección se revisaron matemáticamente. Los programas comprueban cálculos concretos. Los documentos se guardan junto a los de la tercera ronda para conservar los enlaces entre las pruebas.

* [Dispersión](concentracion/ronda3/dispersion.md) prueba que persiste una cota para el segundo momento de los primos grandes al borrar cualquier conjunto de hasta $n^\gamma$ puntos, con $\gamma<6(1-b-x)$. [La extensión por bloques](concentracion/ronda3/dispersion_bloques.md) mejora el exponente límite de $0.7023$ a $0.7191$ en el primer ejemplo. Usa el argumento de [espejo](concentracion/ronda3/espejo.md).
* [Cuarto momento](concentracion/ronda3/cuarto.md) estudia ventanas de longitud $n^{0.3678}$ en filas de primos de la franja $(0.36788,0.3679]$. Cerca de $1/e$, las posiciones de grado creciente, aunque escasas, deben ocupar casi todas las clases de cada módulo hasta $n^{0.087}$ en casi todas las ventanas. La [revisión](concentracion/ronda3/revisiones/cuarto.md) comprueba la suma sobre pasos y [ventanas.py](concentracion/ronda3/ventanas.py) verifica los exponentes.
* [Fracciones](concentracion/ronda3/fracciones.md) limita la masa de las clases candidatas que se obtienen de hasta $n^{0.00002}$ centros para $\sqrt n<q\le n^{0.515}$. No exige que todas las clases elegidas estén en esa lista. [Rareza](concentracion/ronda3/entropia.md) limita la proporción de las elecciones extensibles. Ser poco frecuente no impide existir.
* [Curvas](concentracion/ronda3/curvas.md) obtiene una unión de densidad positiva bajo hipótesis de curvatura. [Predicción](concentracion/ronda3/prediccion.md) restringe la posición de las clases en listas ordenadas por solapamiento si se incumple la cota del octavo. Falta demostrar $L/8$ para todas las clases de los primos $L^{3/4}<p\le L^{0.99}$, condición suficiente para $0.36$ por [FixedUnion](FixedUnion.lean).

## 4. Construir una cobertura cuando se fija un centro

Sea $\rho$ la función de Dickman, $u=\rho^{-1}(\kappa/\log n)$, $y=n^{1/u}$ y $b=\lceil n/2\rceil$. La construcción fija la clase de $b$ para cada primo $y<p\le n/6$. Al aumentar $\kappa$ aumenta el exponente garantizado. Para cada $\kappa$ fijo ese exponente tiende a cero.

**Resultado de la prueba escrita.** Con $\kappa=1.1167$ obtenemos para $n$ suficientemente grande
$$\varepsilon_n\ge\frac1{\rho^{-1}(1.1167/\log n)}.$$
El resultado precisa el parámetro dentro de la misma escala de orden $\log\log\log n/\log\log n$. No es una cota inferior constante. No se afirma prioridad en la literatura.

La construcción deja por cubrir distancias cuyos factores primos son todos $\le y$ y las distancias descubiertas al retirar algunos primos del centro. En [cadenas](concentracion/ronda3/cadenas.md) un primo puede atender hasta seis obligaciones a la vez. Se cuentan ambos lados del centro y se descuentan los primos libres que se consumen al formar parejas. Los restantes primos por encima de $n/2$ cubren los puntos pendientes de uno en uno.

| Malla | Registros | $\kappa$ | Margen de primos libres en unidades de $n/\log n$ |
|---|---|---|---|
| [84](concentracion/ronda3/cad84.json) | 377 | $1.116$ | $110851357/2232224000000$ |
| [120](concentracion/ronda3/cad120.json) | 532 | $1.1167$ | $213567935687/6700638000000000>1/32000$ |

**Qué cubre cada comprobación.**

1. [verificar_cadenas.py](concentracion/ronda3/verificar_cadenas.py) y [auditar_cadenas.py](concentracion/ronda3/auditar_cadenas.py) comprueban por separado las capacidades por celda, las formas lineales, los tipos de residuos módulo 30 y los márgenes con aritmética exacta. La pérdida del paso a rectángulos se toma inferior a $1/50000$. El [optimizador](concentracion/ronda3/cadenalp.py) solo propone candidatos. Se incluye también el [ensayo anterior con 60 celdas](concentracion/ronda3/centro60.md).
2. Las notas [modelo de lisos](concentracion/ronda3/lisosU3.md) y [uniformidad de orden fijo](concentracion/ronda3/lisosUk.md) argumentan la uniformidad que hace falta para contar varias distancias lisas simultáneas. Usan resultados de [Teräväinen, versión 2](https://arxiv.org/abs/2610.03707v2). El paso a lisos se demuestra en las notas, sin atribuirlo a ese artículo. Se incluyen dos revisiones internas, [del modelo](concentracion/ronda3/revisiones/lisosU3.md) y [del paso a orden fijo](concentracion/ronda3/revisiones/lisosUk.md).
3. [Transferencia](concentracion/ronda3/transferencia.md) usa estas estimaciones hasta el orden seis, corrige los pesos de divisibilidad, controla la discrepancia de grados y aplica el teorema de coloración de Pippenger y Spencer. Su sección 7 detalla las dependencias externas. El argumento analítico y el emparejamiento no están formalizados en Lean. Una revisión independiente debería prestar especial atención al descenso del tipo II y al tratamiento del posible carácter excepcional.

Para acotar lo que estas construcciones pueden conseguir, [doble.md](concentracion/ronda3/doble.md) permite que cambien libremente el centro $b\in[0,n]$ y $1\le J\le y$ en el corte $n/J$. Con pesos distintos para distancias pares e impares y 6787 tramos, [doble.py](concentracion/ronda3/doble.py) y su [revisión](concentracion/ronda3/revisiones/doble.md) dan la condición necesaria
$$\kappa\le4499094293730186489/3630000037812500000 < 1.23942.$$
Es una restricción de la familia con centro. Los residuos totalmente libres quedan fuera de su alcance.

## 5. Control y siguiente cuestión

El [cuaderno](Erdos688.ipynb) contiene 40 celdas. Las secciones 17 a 19 reproducen los nuevos cálculos. Desde la carpeta del proyecto, `bash verificar.sh` ejecuta la construcción de Lean, la [auditoría](AUDITORIA.md) de teoremas públicos y los verificadores de tablas. La auditoría no certifica los documentos analíticos.

Al cerrar esta ronda Kanvas registró 47 de 50 entregas aceptadas. El 94 % corresponde al tablero en ese momento. Las cuestiones matemáticas B-01, H-01 y C-01 conservan su estado abierto. El orquestador gestionó YOLO y la aceptación tras revisar las entregas. En las rondas tercera y cuarta trabajaron Codex y tres agentes GPT-6.3-Astra.

La pregunta inmediata es si un mismo conjunto de solapamientos, compartido por tantas franjas y repartido en tantas progresiones, puede tener densidad tendente a cero. Si se excluyen todas las sucesiones de coberturas con cortes que tiendan a $1/e$, se obtiene una mejora estricta de esa constante. Alcanzar $0.36$ exige además un margen cuantitativo suficiente.
