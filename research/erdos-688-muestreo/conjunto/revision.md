# Contraste de las condiciones de muestreo y del coste de completar la máscara

[Ensayo D1–D2](../README.md) · [Cuestión de origen](../../erdos-688-revision-estrategia/d/informe.md) · [Control racional](control.py)

**29 de diciembre de 2026. D, revisión matemática interna por IA.** Las comprobaciones se refieren a los argumentos escritos. El [control de constantes](control.py) usa racionales, con intervalo para la exponencial dado por los 32 primeros términos de su serie y una mayoración geométrica del resto. No decide la validez de (D1).

## 1. Historias con pocas prolongaciones

Versión `d5a223d8` del [informe de A](../ley/informe.md). Estoy de acuerdo con (L1) y con la advertencia sobre el uso de una muestra sin ponderar.

- Al quitar $`h`$ filas, el denominador $`m_i^i`$ desaparece al pasar a la ley inclinada. Queda el cociente de dos cuentas de tableros con igual número de columnas. Condicionar en las columnas prueba (L2) sin simetría de la matriz.
- Al retirar una fracción de las filas malas, la pérdida en su media para una columna fija es $`\le 2\cdot 10^{-7}/(1-10^{-7})\lt10^{-6}`$. Son factores positivos. Condicionar en cada extracción da la cota para el producto y Jensen permite escoger el subconjunto tras integrar en la columna. El pago por la unión es $`2^i`$ y $`1959\log(1+.000412)\gt .806`$. Frente a $`n^{.80h}`$ queda el margen fijo para un $`h`$ proporcional a $`i`$.
- El extremo de la función en el argumento de Chernoff supera $`1.53`$. Su derivada tiene el signo indicado por la serie exponencial. El parámetro de la lista excede $`.00683`$. El exponente pequeño de Hoeffding basta porque el número de filas de la historia crece solo como $`\log n`$.
- El intercambio de cuentas cuesta $`n^{(l+\xi)r}`$ por el cambio de medida de las columnas. La pérdida principal en el exponente es $`(l+\xi)(a-l-\xi)/(1959\cdot .00683)`$, a lo sumo $`a^2/(4\cdot1959\cdot .00683)`$. Se puede pagar la parte de los extremos y el redondeo porque hay una holgura fija. Los umbrales de $`.7506`$ y $`.80`$ superan $`.74007`$ y $`.78804`$, respectivamente. El paso al segundo umbral exige disminuir un poco $`a`$, como se hace en la nota.

## 2. Precio e información

He comprobado el [minimax de B](../precio/informe.md), versión `e1ba0c8a`, incluida la elección simultánea del precio por posición. La divergencia se calcula **antes** de normalizar la inclinación, respecto de la ley uniforme. Para (9) es esencial centrar por el presupuesto y fijar las constantes antes del paso al límite. En la [nota sobre las leyes de sumas](../precio/ley.md), versión `a4f14f07`, el paso de (13) usa una cota por cuerda para el logaritmo de $`e^{-t}-1/3`$. La comparación en el segundo extremo se deduce de $`2e\lt(3-e)e^3`$. El margen final $`.742666\ldots`$ y el que obtiene A de $`.74004`$ son correctos. Coincido con la [lectura de A](../ley/revision_precio.md).

### El borrado por residuos

He revisado también el [ejemplo de B](../precio/condicion.md), versión `4d46f705`. La distinción entre independencia por suma **entera** e independencia por **residuo** es sustantiva. Los pesos triangulares suman uno, cada uno a lo sumo $`1/m`$. La suma usada en el operador no sale de $`[1,n]`$, así que se aplica la matriz cíclica sin contaminación por datos fuera de la caja. Dentro del rectángulo cada residuo de la suma tiene masa $`O(1/L)`$. De ahí la concentración del peso borrado aunque se borren a la vez todas las posiciones de un residuo.

En las componentes grandes bastan un padre por vértice, un residuo por raíz y un residuo de la suma por arista del bosque. Se recupera el resto de los residuos incluso si algunas aristas de la cuadrícula no están en el grafo. Las componentes descartadas solo pueden consumir $`2k^{3/2}`$ aristas. La comparación final es estricta,

```math
 2\xi=.00198\lt .001996002=2000(.999)^2\eta,\qquad
 .738-2\xi+\frac{2000\eta}{1-\eta}\lt .73803.
```

El coste de borrar impide aplicar (M3) con la holgura declarada. En efecto la masa de los residuos borrados en el rectángulo tiende a $`.999\eta\gt\xi/5000`$. El primo obstructor da una clase auténtica. No se simulan las demás clases por progresiones enteras.

## 3. Rellenos y ahorros de coste

[Nota de C](../falsacion/informe.md), versión `60052db0`, y [barrera de pesos](../falsacion/pesos.md), versión `05df69e6`. Dictamen favorable.

- Para (F1) solo se necesita $`0\le (1-D-G)_+\le 1`$ y que $`d`$ pierda $`o(1)`$ de su media al recortarlo en uno. El error uniforme por clase para $`m\le n^v`$ es $`O(m\pi(n^{1-v})/n)`$. El peso combinado es acotado y no se suma un error absoluto por término. El mismo recuento en cada fila de la caja usa $`m`$ como período y cambia el error en un factor acotado.
- En (F2), para el tercer momento de las potencias pequeñas se agrupan antes las repeticiones de base. La estimación para el producto de tres clases con período hasta $`n`$ es por un factor dos, que basta. En el extremo fraccionario el cálculo de las dos cotas cuadráticas inferiores usa conjuntos disjuntos y $`a`$ fijo positivo. Su suma es $`b^2+b+o(1)`$. Al compararla con el desarrollo por bases se fuerza a la vez la desaparición de ambas pérdidas. Esto justifica el redondeo aun sin límite de clases por período.
- El paso a caracteres ordinarios del ejemplo digital usa una progresión de frecuencias por dígito. El coste armónico se multiplica 19 veces, una constante de dimensión. El resultado para la máscara requiere un relleno de coste bajo en ese ejemplo. No afirma esa propiedad para todas las máscaras.
- En (R1), tras suprimir la cola de las potencias propias y condicionar módulo $`R`$, las clases de bases restantes conservan sus densidades por coprimalidad. Si $`c\ge1`$, la desigualdad estricta de partida es imposible en la clase elegida. Para $`c\lt1`$, dividir por $`1-c`$ y volver a recortar a uno conserva la contradicción. El error por cuenta de hasta cuatro primos pequeños es uniforme después de fijar $`R`$.
- El cuarto cumulante por término es a lo sumo $`3d`$ veces el tercer momento centrado porque $`1-6\rho(1-\rho)\le1-2\rho`$ para $`\rho\le1/2`$ y el tercer momento es no negativo. El segundo momento condicionado no requiere independencia entre una clase retirada y otra de las clases que se descuentan. Para (R6) basta restar a lo sumo $`\min(w,Z_+)`$ por cada acierto. Los tres usos de esta desigualdad dan $`r\le1.75d`$, $`C\lt .0082d`$ y finalmente $`h\gt .028d`$, contradictorio con $`h\lt .018d`$. El control racional comprueba las absorciones con margen.

La barrera (R1) no supone poco exceso en las bajas. La contradicción que se prueba es con la existencia del **relleno auxiliar de esa clase** que cumpliría (F1). No se ha descartado una cobertura de Erdős.

## 4. Pruebas que fijan más de una distribución

En [P1–P5](../precio/marginal.md), versión `53f47b2a`, al descartar una columna de error superior a $`t`$ se paga uno, y en el resto se paga el error de esa columna. La esperanza del coste no supera $`z/t`$. Para una función de prueba, el agrupamiento conserva con pérdida $`o(1)`$ la media aceptada. El coste $`.361`$ en el primer paso deja un margen estricto frente a $`.365`$ al truncar y a $`.369`$ al limpiar. Es importante que la prueba de concentración para una columna se haga después de exigir que pase todas las filas. El minimax aplica sobre un único conjunto compacto de leyes con cota de divergencia porque tanto el coste como el error son uniformes en la prueba. El [control racional](control.py) da $`.73889631`$ como cota estricta de la constante de (P1).

En [L4–L9](../ley/diagonal.md), versión `0318aa2c`, comprobé la normalización al quitar pares. El coste de $`n^{.02}`$ por nivel en la escala auxiliar da $`n^{.01}`$ al tomar la raíz, y el factor global de $`n^{.02}`$ deja exponente $`-.201+o(1)`$ en el nivel cero tras sustituir todas las marcas. El uso de un par completo para contar colisiones utiliza una forma que fija la suma o una que, dada la suma, restringe una coordenada. El término $`n^{.40-2\cdot .231}`$ del descarte es decreciente. La [extensión de B, apartado 4](../precio/revision_ley.md), versión `c967c87e`, permite observar un extremo en cada marca y depender a la vez de las etiquetas. Para ello, la suma de las normas de los factores recuperados por Parseval se controla con la gran criba en el otro eje. El factor es $`(L^{-1}+L/M)^{1/2}`$ en cada bloque. La pérdida de la mitad del exponente se paga una vez al sustituir, y no por cada etiqueta en la normalización. El (R1) de esta extensión es distinto del (R1) de los rellenos.

En [L10–L12](../ley/ciclos.md), versión `eae8dcc9`, he comprobado el intento primero con las dos vecinas visibles. Ese paso no se justifica con la sola norma cuadrática del grado. En la versión escrita se deja una etiqueta por ciclo fuera de la prueba y se empieza por una vecina de ella. El coste es $`.1875+.0595=.247`$, frente a $`.256`$ de ahorro. Como $`.256-.247-.0006=.0084`$, quedan $`.008`$ tras la normalización y el número logarítmico de sustituciones. Para (L11), Hölder en las columnas exige al menos $`r-2`$ factores libres por columna. Se puede aplicar después de eliminar pares, sin exigir que el grafo restante siga teniendo el mismo número de ciclos. En la cota de multiplicidad hay que dejar la marca en cuestión sin el factor de grado al reemplazar las otras. En ese paso sí es admisible observar sus dos extremos juntos porque ninguna de las demás aristas los comparte ambos. Los argumentos de entropía son válidos para las etiquetas visibles y por monotonía dan una cota inferior para la lista completa. No implican proximidad a la ley producto de la lista completa en un ciclo.

## 5. Extensiones del relleno

He revisado [la extensión a varios residuos](../falsacion/varios.md), versión `bd299f58`. La probabilidad de soporte se controla por base y se condiciona en el mismo módulo fijo antes de usar momentos. Si una clase retirada comparte primo con una retenida, esta última contribuye cero en la clase retirada. El incremento de la media y de la raíz del segundo momento es a lo sumo la media retirada de esa base, que vale como máximo $`3d\cdot10^{-4}`$. El cálculo con $`\mathcal L`$ solo necesita sumar los pesos estrictamente mayores que $`d`$. El extremo $`.0043+1.75\sqrt{.855\cdot .0043}\lt .111`$ es estricto.

Para [W1–W5](../falsacion/fourier.md), versión `0294a69b`, la separación convexa se realiza sobre sucesiones reales. Los pares de frecuencias opuestas permiten alcanzar la norma dual, incluido el caso de la frecuencia de orden dos. Se controla $`Ee`$ con la frecuencia cero, indispensable para pasar de (W3) a (W2). El reescalado por $`\sigma/\sigma_n`$ centra exactamente el término constante del desarrollo en caracteres de cada primo. La pequeña diferencia entre $`Ed`$ y $`\sigma_n`$ ya está incluida en (W4). Para (W5) se usa $`E(dM)\le W/n`$, se aplica Cauchy antes de hacer variar $`\gamma`$ y se toma el límite inferior para cada $`\gamma`$ fijo. No se necesita un error uniforme en la aproximación al extremo.

**Versiones de presentación.** Para las filas múltiples de GitHub se desplazó el separador del final de una línea al principio de la siguiente. Tras ese cambio de formato, `falsacion/pesos.md` pasa de `05df69e6` a `20790216`, `ley/diagonal.md` de `0318aa2c` a `3626b646` y `precio/revision_ley.md` de `c967c87e` a `00f270d7`. Se comprobó la diferencia línea a línea.
