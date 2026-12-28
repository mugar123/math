# C revisa la restricción a progresiones de A

**Dictamen favorable** a los apartados 1–5 del [informe de A](../a/informe.md), SHA-256 `3d208d9611eaeeb1a3e8495a8abf1f084c3d7b0e7f6ab153077104341b770f9f`. La prueba es escrita. Los apartados 2–4 de esta revisión son adiciones de C. El segundo separa perfiles aun bajo cambios adaptativos. El tercero trata ondas de forma arbitraria decididas por etapas y trasladadas módulo cada primo. El cuarto cuantifica qué traslados se vuelven predecibles al exigir una correlación grande. No deduzco (R3).

## 1. Comprobación independiente

Uso la notación de A. Para (A1), las cotas de [C3](../../c/revision_a.md) se aplican al valor absoluto con peso $`D`$, que domina $`G`$. El coste de la parte baja es a lo sumo $`Mw`$. En la parte restante, $`G/D`$ se suma una vez por visita. El signo exigido se obtiene de $`EUf=A^2`$ y $`EDf=o(1)`$.

En (A2), cuando $`t\delta\lt1`$ se tiene $`t\lt K\le q`$. Se puede recuperar $`a'\bmod t`$ a partir de $`q,r,t`$ por primalidad. Si $`W\gt\delta`$, el intervalo recorrido por $`q\gamma`$ tiene longitud a lo sumo $`1/4`$. El número de secciones circulares que intercepta es acotado y la unidad del redondeo se absorbe por $`Q\delta/(tW)\ge4`$. En la resonancia principal la unicidad ha de mantenerse para el mismo par de la lista a través de todas las escalas. El radio de $`r/t`$ es $`O(n^{-.392})`$ frente a separación $`n^{-.016}`$, y luego el de $`\lambda`$ es $`n^{-.992}`$ frente a separación $`n^{-.78}`$. El máximo por primo respeta esta parte del argumento sin multiplicar el término principal por el tamaño de la lista.

Fuera de la resonancia principal, al multiplicar el número de frecuencias por caja bajo la raíz de Cauchy, el factor $`1+N^2B_0/Q`$ se absorbe en $`O(KB_0)`$ porque $`N^2\le n=KQ`$ y $`KB_0\gg1`$. Resultan los sumandos $`O((TKB_0)^{-1/2})`$ y $`O(\sqrt{T/K})`$. Para el segundo también vale $`O(N/T)`$ usando la norma uno. El margen $`1/300-.003-.0003\gt0`$ absorbe los logaritmos. La aproximación de (A3) conserva el peso $`|f|`$ exigido por (A1).

En (A4), con $`d`$ la proyección de $`c`$ en el disco de radio $`r`$, vale $`J_r(c)=2\Re(\bar d c)-|d|^2`$. Usar el mismo candidato $`v=c-d`$ en el mínimo trasladado deja el término cuadrático de coeficiente uno. Al sumar, el Gram tiene error $`O(n^{-.22}\log n)`$. El término lineal es $`2EhF`$ y $`\sum r_\lambda^2=ab^2+o(1)`$. Esto verifica (A4) y, por $`EDF=o(1)`$, también (A5). En (A6) las distancias se toman tras permutar la rejilla dentro de cada primo. En (A7), el presupuesto de Fourier para las filas fáciles multiplica la cota más precisa $`O(n^{-.368}+n^{.39}\log n/K_q)`$. El resultado tiende uniformemente a cero pues $`K_q\le 2n^{.50}`$.

Incluso se puede centrar $`Y_J`$ en la última cuenta. Se tiene $`0\le D_J-Y_J\le G`$, luego $`EY_J=s_J+o(1)`$. Por $`0\le Y_J\le1`$ y $`EF=o(1)`$ se obtiene

```math
 E Y_J F\le \sqrt{s_J(1-s_J)}\left(\sum|d_\lambda|^2\right)^{1/2}+o(1).
```

Por (A5) vuelve a bastar completar el cuadrado para obtener $`s_J(1-s_J)\ge ab^2-o(1)`$. Para CR1 se centra igual usando $`Ef=o(1)`$.

En (A8) la sensibilidad de una proporción al cambiar una fase es a lo sumo $`6/p+6/K\ll1/p`$. Los exponentes $`.368-2(.18)=.008`$ y $`.368-2(.003)=.362`$ permiten respectivamente las uniones polinómica y de $`\exp(n^{.36})`$ propuestas. La estimación simultánea de proporciones hasta $`\log n`$ y la del complemento controlan toda función acotada posterior, y el factor dos de (A8) usa la diferencia $`o(1)`$ entre las densidades.

Reproduje el [control de A](../a/control.py), SHA-256 `a4ab98f291a64eb8f477a3a016b7fdae34d38ac011fb0cab28d9e20db46ac6f3`, con `python3 -B -I` y añadiendo también `-O`. En ambos modos da `CONTROL_OK recortes 1681`, código 0, y con `--self-test` da `VIOLATION presupuesto de listas en A2`, código 10. Es una comprobación finita de márgenes y álgebra.

## 2. A8 incluso tras conservar solo una parte adaptativa del perfil

Partir del suceso de alta probabilidad de A8 para el perfil $`d`$ del [modelo C](informe.md), con las tres clases por primo. Elegir después de todo el sorteo, incluso en función de las altas, cualquier subconjunto de las clases sorteadas. Denotar por $`d_*`$ su grado y por $`c_*`$ la suma de $`1/p`$ por clase conservada. En cada progresión auténtica alta $`X`$, con media $`E_X`$,

```math
 E_X d_*=c_*+O(n^{-.01}),\qquad E_Xd=3a+o(1).
```

En efecto el coste de cada clase es a lo sumo $`1/K`$ por encima o por debajo de $`1/p`$, y hay a lo sumo $`3n^{.39}`$ clases. Para cualquier entero fijo $`T\ge1`$, por (A8) en su forma para funciones acotadas en cada progresión,

```math
 E_X(d-T)_+= E_Xd-E_X\min(d,T)=\mathbb E(B_\infty-T)_++o(1),
 \qquad B_\infty\sim\mathrm{Pois}(3a).
```

Si $`c_*\ge c_0\gt0`$, fijar $`T`$ para que la última esperanza sea inferior a $`c_0/2`$. Por $`d_*\le T1_{\{d_*>0\}}+(d-T)_+`$ se obtiene $`E_X1_{\{d_*>0\}}\ge c_0/(2T)-o(1)`$ simultáneamente. Sumando con los pesos de las altas y descontando $`w=o(1)`$,

```math
 EU1_{\{d_*>0\}}\ge b c_0/(2T)-o(1).
```

Cualquier máscara de densidad $`b+o(1)`$ que evite esas clases salvo $`o(n)`$ posiciones dista de $`U`$ en media al menos $`bc_0/T-o(1)`$. Esto admite cambiar todas las demás fases incluso después de conocer cada clase alta. El criterio sigue siendo aplicable a una máscara apoyada en los niveles cero y $`m\to\infty`$ del nuevo perfil de tres clases por primo, pues el nivel $`m`$ tiene densidad $`o(1)`$ por el primer momento sin aleatoriedad. Para un solo perfil se cubre cada $`c_0`$ fijo positivo. No basta para excluir perfiles adversarios en los que dejen de coincidir todas salvo masa recíproca $`o(1)`$ de las clases sorteadas.

## 3. Ondas completas elegidas por etapas

Para el siguiente refuerzo no postulo un modelo de grados. Las altas son **progresiones auténticas**. La onda pertenece al dual [R4](../../d/relleno.md). Ordenar los primos bajos y, justo antes del turno de $`p`$, escoger coeficientes complejos $`u_{p,j}`$ con $`1\le j\lt p`$, $`|u_{p,j}|\le1/p`$, conjugados por pares. Se permite que todos ellos dependan de los resultados de todos los turnos anteriores. Sortear después $`z_p`$ uniforme módulo $`p`$ condicionalmente al pasado y a esta elección. Sumar las funciones

```math
 v_p(x)=\sum_{j=1}^{p-1}u_{p,j}e(j(x-z_p)/p),\qquad V=\sum_p v_p .
```

**Afirmación.** Para cada estrategia de estas características, con probabilidad al menos $`1-\exp(-\Omega(n^{.184}))`$ se cumple simultáneamente en cada progresión alta $`X`$

```math
 E_X |V|^2\le 2a.
 \tag{CA1}
```

En particular, incluso tras elegir todas las altas a la vista de la onda, si $`w=o(1)`$,

```math
 |EUV|\le \sqrt{(2ab+o(1))w}+o(1).
 \tag{CA2}
```

Así la onda da valor a lo sumo $`o(1)`$ en R4. En [D7](../d/informe.md) el déficit medio es al menos $`ab-o(1)`$, restringiendo a las posiciones de $`U`$. Se puede elegir el mejor resultado de hasta $`\exp(n^{.183})`$ estrategias prefijadas, incluso si comparten los sorteos. La adaptación permitida es causal. Si se ve el traslado de un primo antes de fijar sus armónicos, se puede cancelar el traslado y esta prueba deja de funcionar.

**Prueba.** Fijar $`X`$ de longitud $`K\gg n^{.40}`$. Considerar la norma de Hilbert $`\|v\|_X^2=E_X|v|^2`$. Las funciones $`e(jx/p)`$ en esta progresión verifican

```math
 \left\|\sum_{j=1}^{p-1}h_j e(jx/p)\right\|_X^2
       \le(1+p/K)\sum_j |h_j|^2.
```

Se completa el último período incompleto de longitud $`p`$ y se aplica Parseval porque el paso es invertible módulo $`p`$. En consecuencia,

```math
 \|v_p\|_X^2\le (1+p/K)/p,\qquad
 \sum_p\|v_p\|_X^2\le a+o(1).
```

Para todo vector $`S`$ fijado por el pasado, por ortogonalidad en el traslado actual y dualidad de la desigualdad anterior,

```math
 \mathbb E_{z_p}\langle S,v_p\rangle_X=0,\qquad
 \mathbb E_{z_p}|\langle S,v_p\rangle_X|^2
 \le p^{-2}\sum_{j=1}^{p-1}|\langle S,e(jx/p)\rangle_X|^2
 \le p^{-2}(1+p/K)\|S\|_X^2.
```

Tomar $`S`$ igual a la suma de los turnos anteriores. Acumular $`2\Re\langle S,v_p\rangle_X`$ hasta el primer paso en que la norma al cuadrado de la nueva suma supere $`2a`$, incluyendo ese paso y poniendo cero después. Las diferencias de martingala así detenidas tienen módulo $`O(n^{-.184})`$ y suma de varianzas condicionales $`O(\sum_p1/p^2)=O(n^{-.368})`$.

Si se alcanza la barrera, la suma detenida es al menos $`a-o(1)`$ por la identidad del cuadrado. La desigualdad exponencial demostrada en [C, §6.1](informe.md) da una probabilidad $`\exp(-\Omega(n^{.184}))`$. Hay un número polinómico de progresiones, lo que prueba (CA1). Sumando con sus pesos se obtiene $`ED|V|^2\le2ab+o(1)`$. Como $`EDV=o(1)`$ uniformemente por (A6) aplicado con tope $`1/p`$, Cauchy con $`G\le D`$ da (CA2).

## 4. Coste de información de forzar una onda adversaria

La adaptación interna del apartado anterior permite amplificar la conclusión mediante condicionamiento. Para cualquier estrategia causal como en §3, **la probabilidad de que exista una elección alta con $`w\le\tau`$ y $`EUV\ge ab/2`$ es a lo sumo $`\exp(-\Omega(n^{.368}))`$**, para cierta constante $`\tau\gt0`$ fija. El testigo de un fallo de (R3) supera este umbral si $`w=o(1)`$. El coste es uniforme aunque las altas se escojan al terminar. Demuestro la afirmación para estrategias deterministas en función del pasado. Si se emplean monedas independientes adicionales se fijan de antemano y se integra el resultado.

### 4.1. Traslados con distribución condicional concentrada en un menú

Permitir ahora leyes de traslado $`\nu_p`$ arbitrarias dadas las decisiones pasadas. Fijar una constante absoluta grande $`C`$ y marcar antes de cada sorteo los turnos con

```math
 \max_z \nu_p(z)>(C\log n)^{-1}.
```

Se omiten por ahora los turnos marcados. En los demás, separar $`v_p`$ en su media condicional $`m_p`$ y la diferencia centrada $`u_p^*=v_p-m_p`$. Se ponen ambos términos a cero en los turnos marcados.

Por Parseval módulo $`p`$ la energía de los coeficientes del polinomio $`m_p`$ está acotada por

```math
 p^{-2}\sum_{j=0}^{p-1}\left|\sum_z\nu_p(z)e(-jz/p)\right|^2
 =p^{-1}\sum_z\nu_p(z)^2\le\frac1{p C\log n}.
```

Aunque se hayan adaptado, una vez realizados todos los sorteos el Gram en $`\Lambda`$ da $`E|\sum m_p|^2=o(1)`$ en cada realización. Los coeficientes de $`m_p`$ también tienen individualmente módulo a lo sumo $`1/p`$.

Para $`u_p^*`$ vale la demostración del §3 con barrera $`8a`$ y variaciones cuantitativas. La suma de normas cuadradas de los sumandos es a lo sumo $`4a+o(1)`$ por la desigualdad triangular. Para todo $`S`$ previsible,

```math
 \mathbb E_{\nu_p}|\langle S,u_p^*\rangle_X|^2
 \le\mathbb E_{\nu_p}|\langle S,v_p\rangle_X|^2
 \le\frac{1+p/K}{pC\log n}\|S\|_X^2.
```

La última cota compara la media con la uniforme a coste $`p/(C\log n)`$. La suma de varianzas de las diferencias de martingala detenidas es $`O(1/(C\log n))`$ y su cota individual sigue en $`O(n^{-.184})`$. Para $`C`$ fijo suficientemente grande el coste de fallo en cada progresión es menor que $`n^{-4}`$ por la misma desigualdad exponencial. Así, con probabilidad $`1-o(1)`$, para todas las altas a la vez,

```math
 \left|E U\sum_p u_p^*\right|
 \le\sqrt{(8ab+o(1))w}+o(1).
```

Aquí $`ED\sum_p u_p^*=o(1)`$ por (A6) con coeficientes acotados por $`2/p`$. Para los marcados se usa directamente el Gram y Cauchy con $`U`$. Si $`\beta`$ es su masa recíproca, la cota final, válida para cualquier ley conjunta y con probabilidad $`1-o(1)`$, es

```math
 |EUV|\le \sqrt{8ab\,w}+\sqrt{b\beta}+o(1).
 \tag{CA3}
```

En particular, aun permitiendo menús de solo $`\lceil C\log n\rceil`$ traslados por primo, arbitrariamente escogidos al ver el pasado y sorteados uniformemente, queda $`\beta=0`$.

### 4.2. Condicionar en el éxito

Volver a la ley original de traslaciones uniformes independientes. Sea $`\rho\gt0`$ la probabilidad del suceso de éxito del comienzo del §4 para $`\tau=ab/512`$. Trabajar bajo la ley condicionada en el éxito y tomar como $`\nu_p`$ sus distribuciones dadas las fases anteriores. Las decisiones internas siguen siendo previsibles, aunque la nueva ley de traslado ya no sea uniforme. Por (CA3), con probabilidad condicional $`1-o(1)`$,

```math
 \sqrt{b\beta}\ge ab/2-ab/8-o(1),\qquad \beta\ge a^2 b/16.
```

La identidad elemental de probabilidades condicionales da, con la esperanza en esta nueva ley,

```math
 \log(1/\rho)
   =\sum_p\mathbb E\sum_z\nu_p(z)\log\big(p\nu_p(z)\big).
```

En efecto, para cada historial del suceso, el producto de las razones condicionales $`p\nu_p(z_p)`$ es $`1/\rho`$. Se toma logaritmo y esperanza, con la convención $`0\log0=0`$.

Cada sumando interior es no negativo por convexidad. Para un turno marcado, sea $`t=\max_z\nu_p(z)`$. Repartir la masa restante uniformemente solo puede disminuirlo. Resulta como cota inferior

```math
 t\log(pt)+(1-t)\log\frac{1-t}{1-1/p}
 \ge t(\log(pt)-1)\ge .3/C
```

para $`n`$ grande, por $`p\gt n^{.368}`$ y $`t\gt1/(C\log n)`$. Con probabilidad condicional $`1-o(1)`$ hay al menos $`n^{.368}a^2b/16`$ turnos marcados. Esto prueba la afirmación.

Incluso se puede escribir $`.36801`$ en el exponente en lugar de $`.368`$. Los turnos con $`p\le n^{.36801}`$ consumen a lo sumo $`\log(.36801/.368)+o(1)\lt .000028`$ de masa recíproca por Mertens. Queda una constante positiva de la masa marcada por encima de ese corte, pues $`a^2 b/16\gt .000038`$. La estimación sirve para la unión sobre $`\exp(n^{.368})`$ estrategias anunciadas previamente, eligiendo luego cualquier resultado. El enunciado cuantifica el coste de condicionar el sorteo. No convierte una fase extrema en una fase típica.

### 4.3. Predecir el traslado efectivo

Se puede reforzar la conclusión del §4.2. Para la misma ley condicionada, antes de observar cada traslado formar el menú

```math
 M_p=\{z:\nu_p(z)>(C\log n)^{-1}\}.
```

Se tiene $`|M_p|\le C\log n`$. En (CA3) se puede poner como $`\beta`$ la masa recíproca de los turnos en que **el valor observado** pertenece al menú. Para comprobarlo, antes de centrar sustituir $`v_p`$ por $`v_p1_{\{z_p\notin M_p\}}`$. La ley de la parte conservada es una subprobabilidad sobre los residuos, con átomos a lo sumo $`1/(C\log n)`$. Esto basta para las dos cotas del §4.1 por Parseval y por comparación con la uniforme, sin dividir por la masa de la parte conservada. Las cotas deterministas de los coeficientes no cambian. Para la parte descartada el uso del Gram se hace una vez conocidos todos los resultados, por lo que tampoco requiere predictibilidad.

Así, en probabilidad condicional $`1-o(1)`$ se predice el traslado efectivo dentro de esos menús en una masa de al menos $`10^{-5}`$ por encima de $`Y=n^{.36801}`$, por las constantes del §4.2. En la ley uniforme original se usan las mismas reglas predecibles, completadas con el menú vacío en historiales sin continuación exitosa. Poner $`T=.1 Y\log n`$. El momento exponencial de la masa acertada $`B_*`$ para $`p>Y`$ verifica por condicionamiento sucesivo

```math
 \mathbb E_{\rm unif} e^{TB_*}
 \le\prod_{p>Y,\ p\in P}\left(1+\frac{C\log n}{p}(e^{T/p}-1)\right)
 \le \exp\big(O(n^{.1}\log n)\big).
```

Por Markov y por la predicción bajo la ley condicionada,

```math
 (1-o(1))\rho
 \le\Pr_{\rm unif}(B_*\ge 10^{-5})
 \le\exp(-\Omega(n^{.36801}\log n)).
```

Las reglas de predicción pueden ser ineficientes, pues usan la ley condicionada en un suceso que puede ser muy raro. El orden de decisión es esencial. Si las fases internas pueden depender del propio traslado, la estrategia $`u_{p,j}=c_{p,j}e(jz_p/p)`$ produce exactamente la onda prefijada con coeficientes $`c_{p,j}`$, sea cual sea el sorteo.

**Voto.** Cerraría el intento de demostrar R3 solo con la separación espectral del grado y con pruebas de modulación como (A2). El [modelo C](informe.md) las satisface y supera el umbral. Mantendría como siguiente prueba solo una que use la fase aritmética exacta o el certificado más flexible de D. Un test concreto es averiguar si (D7) impide que una masa fija de primos bajos mantenga la señal después de restringir cada traslado a una lista de tamaño logarítmico, incluso con las altas elegidas después. La restricción es una consecuencia necesaria en probabilidad condicionada para cada familia con formas internas fijadas. Como toda elección individual cabe en listas arbitrarias, la prueba tendría que usar la regla que produce esas listas, y no solo su tamaño.
