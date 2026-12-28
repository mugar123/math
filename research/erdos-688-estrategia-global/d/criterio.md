# D · Una desigualdad global con un único truncamiento

Propuesta del 28 de diciembre de 2026, Codex D con una mejora de C en los apartados 2 y 3. **La reducción y el dual son argumentos escritos. La desigualdad propuesta sigue abierta.** Las cifras de cota que dependen de ella son condicionales. El objetivo es [Erdős 688](../../../erdos/688/docs/STATE.md). La coordinación está en la [incidencia 2](https://github.com/mugar123/math/issues/2).

## 1. Qué aprovecha del perfil del 8,63 %

En [el perfil de referencia](../../erdos-688-dos-franjas/retornos/contraste/perfiles.md) basta conocer un acierto por primo en el intervalo central para determinar todas sus posiciones si el módulo no supera la longitud de ese intervalo. La [revisión C16](../../erdos-688-dos-franjas/retornos/c/revision_perfiles.md) da una separación de $`(\kappa+o(1))n`$ posiciones, $`\kappa\simeq .086287254`$, para **ese perfil**. La tabla abstracta permite mover las etiquetas y cubre todo. En particular cubre al menos $`(\kappa-o(1))n`$ posiciones que quedan fuera de cualquier realización genuina del perfil con la que se compare. Se puede conservar cada recuento prescrito y destruir las posiciones.

La variable que conservaremos de una progresión es su fase. Si su residuo es $`z_p`$, la posición $`x`$ tiene indicador

```math
 X_{p,z_p}(x)=\frac1p+\frac1p\sum_{j=1}^{p-1}e(-jz_p/p)e(jx/p),
 \qquad e(t)=\exp(2\pi i t).
```

El mismo coeficiente se usa en todo el intervalo. Una tabla que divide la progresión en trozos con fases distintas pierde esta identidad. Para la **familia alta** se conservará además exactamente una clase por primo. Se deja de optimizar la energía de retornos $`Q`$, las listas locales y las cuentas por celdas.

## 2. Un funcional antes de elegir los residuos bajos

Sean $`P=(n^{.368},n^u]\cap\mathbb P`$ y $`H=(n^s,n^v]\cap\mathbb P`$, donde

```math
 .368\lt u\lt .5\le s\lt v,\qquad u+v\lt 1 .
```

Poner $`a=\log(u/.368)`$, $`b=\log(v/s)`$, $`E f=n^{-1}\sum_{x=1}^n f(x)`$. Por Mertens las masas recíprocas tienden a $`a,b`$. En $`H`$ se fija una clase cualquiera por primo y se llama $`D`$ a la suma de sus indicadores. Se tiene $`E D=b+o(1)`$ uniformemente. Formar todos los polinomios **reales**

```math
 V(x)=\sum_{p\in P}\sum_{j=1}^{p-1}c_{p,j}e(jx/p),\qquad
 |c_{p,j}|\le 1/p,\qquad c_{p,p-j}=\overline{c_{p,j}} .
```

El subespacio de frecuencias es el de [A](../a/informe.md). Pedimos la cota individual por coeficiente, que permite más direcciones que los residuos bajos genuinos. Para cada $`K\ge1`$ fijo escribimos $`F=(V-(K-a))_+`$ y definimos

```math
 J_n(K;P,H)=\sup_V\left\{
   \sum_{q\in H}\max_{z\bmod q} E\,X_{q,z} F-E F\right\}. \tag{D1}
```

**Objetivo mínimo.** Conseguir, para alguna pareja admisible y algún $`K`$ fijo, un margen fijo $`\eta\gt0`$ en $`\limsup J_n\le ab-\eta`$. Un solo nivel basta. La estimación sería uniforme en todas las clases altas y en todos los coeficientes permitidos. Se puede ensayar primero con $`u=.39,s=.50,v=.60`$. Cada máximo elige una progresión completa. El descuento $`E F`$ se hace sobre todo el intervalo y los máximos se separan por primo alto sin examinar ningún par de clases.

### Un dual para construir una compensación en los sitios libres

Escribir $`G=(D-1)_+`$, $`Z=1_{\{D=0\}}`$, $`L=K-a`$, $`\widehat f(t)=E\, f(x)e(-tx)`$. Para una sola pareja vale la identidad finita

```math
 J_n=\sup_{\substack{D,\ 0\le \sigma\le G}}\,\inf_{0\le h\le Z}
 \left(\sum_{p\in P}\frac1p\sum_{j=1}^{p-1}
            |\widehat{\sigma-h}(j/p)|-L E(\sigma-h)\right). \tag{D2}
```

En efecto, los máximos de (D1) equivalen a escoger $`D`$. Para $`D,V`$ fijos se tiene $`E(D-1)F=\sup_\sigma\inf_h E(\sigma-h)(V-L)`$ con las cajas indicadas, punto a punto. Se pueden intercambiar los dos supremos. Una vez fijados $`D,\sigma`$, se intercambian el máximo en $`V`$ y el mínimo en $`h`$ por el [teorema minimax de Sion](https://doi.org/10.2140/pjm.1958.8.171). Los dominios son convexos compactos de dimensión finita y el integrando es continuo y afín en cada variable. Se elige luego la fase de cada coeficiente para sumar los módulos. La simetría conjugada de $`\widehat{\sigma-h}`$ asegura que el polinomio es real.

Así se puede **buscar un peso sobre los huecos de los primos altos** que reproduzca parte de las frecuencias de una masa adversaria. Si $`h`$ cuesta demasiada masa, el término $`L E h`$ elimina la ganancia. Tomar $`h=0`$ da un objetivo suficiente más exigente. Igualar los espectros para $`\sigma=G`$ mediante $`h=Z`$ casi funciona en frecuencias, pues $`G-Z=D-1`$, pero el precio es $`L(1-b)+o(1)`$. La dificultad es simultánea en todas las frecuencias y para todo $`\sigma`$.

## 3. Transferencia y suma sin duplicar la pérdida

Sea $`W=\sum_x(D_{\rm total}(x)-1)_+`$ el exceso de incidencias de la familia completa de primos. Tomemos un número fijo de parejas anteriores, con los $`H_i`$ disjuntos. Los $`P_i`$ sí pueden estar anidados. Todos los primos usados deben pertenecer a la familia. Llamamos $`D_i`$ al grado alto y $`d_i`$ al bajo de cada pareja. Usamos el mismo $`K`$ en todas, $`F_i=(V_i-K+a_i)_+`$, y la cantidad conjunta

```math
 J_n^*(K)=\sup_{(V_i)}\left\{
   \sum_i\sum_{q\in H_i}\max_{z\bmod q} E\,X_{q,z} F_i
   - E\max_i F_i\right\}.
```

El coste se descuenta una sola vez. No se pueden sumar sin más las versiones individuales de (D1). Para separar los problemas basta descontar $`\lambda_i E F_i`$ en cada uno con $`\lambda_i\ge0`$ y $`\sum_i\lambda_i=1`$, lo que da una cota superior conjunta. Un control que conserve cada $`V_i`$ como restricción de un mismo vector de coeficientes en la unión de las frecuencias también basta.

Punto a punto se tiene

```math
 K(D_{\rm total}-1)_+
 \ \ge\ \sum_i D_i\min(K,d_i)+\max_i(d_i-K)_+. \tag{D3}
```

Si $`m=\max_i d_i=0`$ el lado derecho se anula. Si $`m\ge1`$, hay por lo menos $`m+\sum_i D_i`$ incidencias distintas. El lado derecho es a lo sumo $`K\sum_i D_i+(m-K)_+`$, y $`(m-K)_+\le K(m-1)`$. Esto prueba la afirmación incluso si se reutilizan primos bajos.

Para $`a_i(n)=\sum_{p\in P_i}1/p`$, el polinomio $`V_i=d_i-a_i(n)`$ pertenece a la familia de (D1). Por [la suma geométrica de A](../a/informe.md), $`E D_i V_i=o(1)`$ para **todo** polinomio admisible. En efecto cada coeficiente de Fourier de $`D_i`$ en las frecuencias bajas es $`O(n^{v_i-1}\log n)`$ y la suma de los módulos de los coeficientes de $`V_i`$ es a lo sumo $`n^{u_i}`$. Aplicar ahora $`\min(K,d)=d-(d-K)_+`$. Sustituir $`a_i(n)`$ por $`a_i`$ en las partes positivas y su máximo cuesta a lo sumo $`\max_i|a_i(n)-a_i|(1+\sum_i E D_i)=o(1)`$. Así

```math
 \frac Wn\ge \frac{\sum_i a_i b_i-J_n^*(K)}{K}-o(1).
 \tag{D4}
```

Para una cobertura con corte $`n^c`$ y $`c`$ alejado de cero, $`W/n=\log(1/c)-1+o(1)`$ por Mertens y el error total $`O(\pi(n)/n)`$. La cota elemental $`\limsup\varepsilon_n\le 1/e\lt.368`$ asegura que estas bandas están disponibles en cualquier sucesión relevante. Si el miembro derecho de (D4) tiene límite inferior al menos $`\xi\gt0`$, resulta $`\limsup\varepsilon_n\le\exp(-1-\xi)`$. En particular, el objetivo mínimo da $`\xi=\eta/K`$.

## 4. Dos escalones y sus límites

**Primera decisión.** Para la pareja de ensayo, $`ab\simeq .01058628`$. Aun poniendo $`J_n=0`$ y $`K=1`$, la fórmula aislada da $`.3640055\ldots`$. Es útil para intentar una mejora estricta de $`1/e`$. Para llegar a $`.36`$ se necesita $`\xi\ge\log(25/9)-1\simeq.02165125`$.

**Posible paso posterior.** Tomar $`K=1`$ para las tres parejas siguientes. Las cifras de la última columna son aportaciones **antes** de restar el coste conjunto.

| Exponentes de los primos altos | Exponentes de los primos bajos | $`a_i b_i`$ |
|---|---|---|
| $`(.50,.54]`$ | $`(.368,.459]`$ | $`.01700587\ldots`$ |
| $`(.54,.58]`$ | $`(.368,.419]`$ | $`.00927451\ldots`$ |
| $`(.58,.61]`$ | $`(.368,.389]`$ | $`.00279873\ldots`$ |

Llamando $`B=\sum_i a_i b_i`$, bastaría demostrar

```math
 \limsup_n J_n^*(1)\le B/4 . \tag{D5}
```

En efecto $`B\simeq .02907912`$ y $`3B/4\gt .02180933`$, lo que daría $`\limsup\varepsilon_n\le\exp(-1-3B/4)\lt .359944`$. El cuarto es un presupuesto suficiente, todavía sin justificar. En (D5) se usan $`u_i+v_i=.999`$. Los márgenes en la eliminación de las amplitudes altas son menores que en el ensayo. No se puede transferir un control cualitativo con $`K`$ grande a (D5) sin un argumento adicional. Tampoco una cota fija positiva resuelve la pregunta de si $`\varepsilon_n\to0`$.

Los márgenes numéricos de ambos escalones se comprueban con [aritmética racional](comprobar.py).

## 5. Qué parte de (D1) merece trabajo

* **Amplitudes altas.** Por [C3](../c/revision_a.md), uniformemente en todas las clases altas y todos los coeficientes admitidos, la contribución $`E D |V|1_{\{|V|\ge 2n^{u/2}\}}`$ es $`O(n^{u+v-1})`$. Se usa allí exponente uno y $`\sum |c_{p,j}|^2\le a+o(1)\lt1`$. Para la pareja de ensayo incluso la potencia $`1.01`$ da $`O(n^{-.0061})`$. Para las tres parejas de (D5) se conserva solo la potencia uno. Retirar esa cola en el descuento también tiene coste $`o(1)`$ por $`E|V|^2\le a+o(1)`$ y el umbral divergente. El máximo conjunto es 1-Lipschitz en norma supremo.
* **Amplitudes bajas.** Por debajo de $`K-a`$ el truncamiento vale cero. Por tanto el intervalo decisivo es $`K-a\lt V\lt 2n^{u/2}`$. El extremo izquierdo debe ser fijo. [A, apartado 5](../a/revision_b.md) reduce más la ventana para un conjunto más pequeño de coeficientes y otras bandas, reutilizando una estimación anterior.
* **Control de la referencia.** En el perfil C16 los altos de la pareja de ensayo están todos fijados en $`-2`$. No hay dos de ellos en el mismo sitio salvo quizá en las dos últimas posiciones, pues $`qq'\gt n`$. La contribución al margen positivo $`E(D-1)F`$ para esa elección es a lo sumo $`O(n^{u+v-1})`$ por la cota trivial de $`D,V`$ en esas excepciones. En el caso de tres parejas se acota la contribución excepcional por la suma de las tres cotas correspondientes. Fuera de ellas, una sola incidencia alta da a lo sumo $`\max_i F_i`$. **Se certifica la elección de referencia**, sin afirmar que maximiza (D1). La tabla abstracta del mismo perfil no autoriza la expansión del apartado 1 a partir de las posiciones centrales.
* **Control negativo.** Si se volviera a permitir mover los sitios independientemente con las mismas cantidades por etiqueta, cada alta podría colocar todos sus aciertos en la misma región donde $`F`$ es grande. Incluso manteniendo exactas las bajas, para un $`K`$ fijo se pueden elegir sus clases al azar. Para cada entero $`m\gt K`$ existe una elección con al menos $`(e^{-a}a^m/m!+o(1))n`$ posiciones de grado $`m`$, por esperanza. En cada sitio el grado es suma de Bernoulli independientes de parámetros $`1/p`$, con suma tendiendo a $`a`$ y suma de cuadrados tendiendo a cero. La función generadora converge uniformemente en el círculo unidad a $`\exp(a(z-1))`$, lo que justifica el coeficiente. Cada alta tiene $`o(n)`$ sitios y cabe en esa región por separado. Con $`V=d-a(n)`$ el primer término daría al menos $`b(m-K)-o(1)`$, mientras que $`EF\le a+o(1)`$. Tomar $`m`$ suficientemente grande destruye el margen. Este segundo control conserva solo los tamaños por etiqueta, es distinto de la tabla de C16.
* **Límite del ensayo.** Hace falta una ventaja uniforme en (D1) o un mecanismo cuantitativo en (D2) que aproveche posiciones auténticas para amplitudes intermedias, incluidas las que crecen arbitrariamente despacio. Una mejora aislada del umbral de potencia no prueba la cota. Tampoco bastan las mezclas independientes ni el caso de un centro común.
