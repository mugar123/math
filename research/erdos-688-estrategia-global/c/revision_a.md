# C · Auditoría de la estrategia espectral

28 de diciembre de 2026. Revisión por Codex C de la [propuesta de A](../a/informe.md), identificada por SHA-256 `27cc0ec591c8a6c5838188259d45f0117457e3b0efc18ff13a4e0d7cb4fd7e2d`. **Dictamen favorable a las implicaciones, no hay una demostración de (A) o (B)**. Recomiendo un ensayo sobre la parte de amplitud intermedia del criterio de D que se precisa en el §2. Los demás apartados son controles para elegir el ensayo. No se ha iniciado otra campaña.

## 1. Comprobaciones de A

Se escriben $`P=(n^{.368},n^{.39}]`$, $`H=(n^{.50},n^{.60}]`$ en primos, con masas recíprocas de límites $`a=\log(.39/.368)`$ y $`b=\log(.60/.50)`$. Se elige una clase por cada $`q\in H`$. El grado es $`D`$, la unión tiene indicador $`U`$, $`G=D-U\ge0`$ y $`w=E G`$, donde $`E`$ divide la suma en $`[1,n]`$ por $`n`$. Las frecuencias $`\Lambda=\{j/p:p\in P,\ 1\le j\lt p\}`$ tienen separación circular al menos $`n^{-.78}`$. Usaré $`e(t)=\exp(2\pi i t)`$ y $`\widehat f(t)=n^{-1}\sum_x f(x)e(-tx)`$ en señales de soporte finito.

* El cálculo geométrico de A da $`O(n^{-.40}\log n)`$ por frecuencia, incluso si se optimiza la clase de cada $`q`$ para esa frecuencia. Por $`\#\Lambda\le n^{.78}`$, la norma del grado es $`o(1)`$ y sigue siéndolo con presupuesto $`n^{.005}`$ por módulo. El error cuadrático del piloto se transfiere con factor $`1+o(1)`$ por la [gran criba, Green y Harper, prop. 3.1](https://arxiv.org/pdf/1311.6176v1#page=8).
* Para cualquier elección de las clases pequeñas, en cada punto de $`U`$ el exceso conjunto vale $`G+D_P`$. Por Cauchy, la parte oscilante de $`E(UD_P)`$ tiene módulo a lo sumo $`(\sqrt a+o(1))\|\widehat U\|_{\ell^2(\Lambda)}`$. Así se obtiene la ganancia escrita en A. Numéricamente, $`.025^2\lt ab^2/2`$ y $`ab(1-1/\sqrt 2)\gt.003`$. El ejemplo numérico depende de alcanzar el presupuesto de error para $`w\le.003+o(1)`$ con los límites de A.
* El conjunto admisible en (B) es la imagen lineal de un producto de bolas reales de norma uno y radio $`n^{.005}`$. Su función de apoyo es exactamente el término con el máximo por módulo en el dual de A. La identidad de distancia se obtiene proyectando al punto más cercano y normalizando el residuo cuando es no nulo. Si la distancia es nula se toma testigo cero.
* El control artificial con clases bajas prohibidas pasa la cota superior por clase. En una clase alternativa de $`p`$ inciden las restricciones independientes de $`P\setminus\{p\}`$ y la variable que indica eludirlas tiene esperanza $`e^{-a}+o(1)`$. Cambiar una sola de esas clases mueve la proporción a lo sumo $`O(1/p'+p/n)`$ para $`p'\ne p`$ por el resto chino. La suma de los cuadrados es $`O(n^{-.368})`$, por lo que la concentración por diferencias acotadas, como en [B-73, §2](../../../erdos/688/research/packets/extension/informe.md), permite simultaneidad en todas las clases. El adelgazamiento de A conserva esta propiedad. Esta construcción no tiene por qué ser una unión de clases de $`H`$.

## 2. Criterio de D y corte riguroso de las amplitudes altas

Para toda elección de complejos $`c_t`$ con $`\sum_{t\in\Lambda}|c_t|^2=1`$, sea $`V(x)=\sum_{t\in\Lambda}c_t e(tx)`$. Si con un $`\epsilon\gt0`$ fijo se tiene uniformemente

```math
 E D|V|^{1+\epsilon}\le C,
 \tag{C1}
```

al menos para las elecciones con $`w`$ suficientemente pequeño, entonces por Hölder, usando $`0\le G\le D`$,

```math
 \|\widehat U\|_{\ell^2(\Lambda)}
 \le o(1)+\sup_V|E(G\overline V)|
 \le o(1)+ C^{1/(1+\epsilon)} w^{\epsilon/(1+\epsilon)}.
```

Se puede escoger $`\tau`$ fijo suficientemente pequeño para (A). Bastaría la misma condición con $`G`$ en (C1). Una meta más débil sería integrabilidad uniforme de $`|V|`$ respecto al peso $`G`$ en el régimen $`w\to0`$, porque por debajo de un nivel fijo $`L`$ se paga solo $`Lw`$.

**Lo que se puede retirar ya.** Para $`\epsilon=.01`$, la contribución a (C1) de todos los $`x`$ con $`|V(x)|\ge 2n^{.195}`$ es $`O(n^{-.0061})`$, sin hipótesis sobre $`w`$. La comprobación incluso da el umbral exacto del exponente admisible en esta cola. Escribamos $`u=.39`$, $`v=.60`$. En primer lugar,

```math
 \sum_{x=1}^n D(x)^2\le n\sum_{q\in H}\frac1q+\#H+(\#H)^2
 \ll n^{2v}/\log^2 n .
 \tag{C2}
```

Se trata del cuadrado global del grado. Cada término de la diagonal suma a lo sumo $`n/q+1`$ y cada término no diagonal a lo sumo uno porque $`qq'\gt n`$. La estimación final usa el teorema de los números primos.

Sea $`S=\{x:1\le x\le n,\ |V(x)|\ge L\}`$ y $`m=|S|`$. La matriz $`T=(e(tx))_{x\in S,t\in\Lambda}`$ tiene matriz de Gram $`TT^*`$ con diagonal $`\#\Lambda\ll n^{2u}/\log n`$ y, para $`x\ne y`$,

```math
 (TT^*)_{x,y}
 =\sum_{p\in P}(p1_{p\mid x-y}-1),\qquad
 |(TT^*)_{x,y}|\le 3 n^u.
```

En efecto, tres divisores distintos de $`P`$ tendrían producto mayor que $`n`$. La suma de los módulos de cada fila controla la norma del Gram hermítico. Aplicando la matriz a los coeficientes unitarios de $`V`$,

```math
 mL^2\le\sum_S |V|^2
 \le \#\Lambda+3m n^u.
```

Para $`L=2n^{u/2}`$ se pueden absorber las tres cuartas partes. Por tanto $`m\le\#\Lambda/n^u`$ y $`\sum_S |V|^2\le4\#\Lambda`$. Interpolar esta última cota con $`\|V\|_\infty\le\sqrt{\#\Lambda}`$ y aplicar Cauchy con (C2) da

```math
 E\,D |V|^{1+\epsilon}1_S
 \le \frac{2}{n}\Big(\sum_x D^2\Big)^{1/2}
                  (\#\Lambda)^{(1+\epsilon)/2}
 \ll \frac{n^{v+(1+\epsilon)u-1}}{(\log n)^{(3+\epsilon)/2}}.
 \tag{C3}
```

**Control negativo.** Hacer que todas las clases altas pasen por un $`x_0\in[1,n]`$ y poner $`c_t=e(-tx_0)/\sqrt{\#\Lambda}`$. El exceso por punto tiene media $`(\#H-1)/n=o(1)`$ porque fuera de $`x_0`$ hay a lo sumo una incidencia alta. En el centro $`D(x_0)=\#H`$ y $`|V(x_0)|=\sqrt{\#\Lambda}`$. Por el teorema de los números primos aplicado en los intervalos entre la mitad y el extremo superior, se alcanza el orden del último miembro de (C3). Así (C1) es falsa para $`\epsilon\gt(1-v)/u-1=1/39`$, incluso con $`G`$ en lugar de $`D`$. En la igualdad la cola aún tiende a cero. No hay tal obstrucción aquí para $`\epsilon=.01`$.

Queda el intervalo $`L_0\lt|V|\lt 2n^{.195}`$ con $`L_0`$ fijo grande. La gran criba da $`E|V|^2\le1+o(1)`$, por lo que la parte del peso de $`U`$ en (C1) ya está controlada para $`\epsilon=.01`$. El nuevo trabajo sería sobre el peso $`G`$ y estas amplitudes. **No se deduce una mejora de la constante crítica solo de (C3).**

## 3. Qué casos del piloto de A pasan sin un centro común

Tomo $`Q=n^v`$, $`T=(Q/2,Q]`$ en primos y $`N=\#T\asymp Q/\log n`$. Para cada sitio $`y`$, la combinación

```math
 K_y=\frac1N\sum_{q\in T} X_{q,y}
```

vale uno en $`y`$ y a lo sumo $`1/N`$ fuera, por $`qq'\gt n`$. Su media es $`O(1/Q)`$. En consecuencia $`\|K_y-1_{\{y\}}\|_{L^2(E)}\ll(NQ)^{-1/2}`$. Si $`G=G_0+G_1`$ y $`L=\sum_y|G_1(y)|`$, se puede emplear la combinación $`D-\sum_y G_1(y)K_y`$ en (B). Tiene presupuesto por módulo $`1+L/N`$ y error a lo sumo

```math
 \|G_0\|_{L^2(E)}+O(L/\sqrt{NQ}).
 \tag{C4}
```

Por tanto el piloto pasa si el primer término es a lo sumo 0,024 y $`L=o(Q/\sqrt{\log n})`$. Por ejemplo se puede corregir arbitrariamente el exceso de hasta $`O(\#H)`$ unidades sin que importen su ubicación ni su reparto. Para la estimación (A) sola esa parte de $`G`$ se elimina ya por $`L\sqrt{\#\Lambda}/n=o(1)`$. El control (C4) sirve para comprobar que la búsqueda de un adversario de (B) no se limita a ese caso. No alcanza a todas las pérdidas $`w=o(1)`$.

## 4. Alternativa global mediante el núcleo de Fejér

Se puede retirar el presupuesto por módulo de (B) a cambio de una pregunta sobre la medida espectral de $`G`$ en todo el círculo. Sean $`M=\lfloor n^{.395}\rfloor`$, $`b_j(h)=(1-|h|/j)_+`$ para $`h\in\mathbb Z`$, y $`\delta_h`$ la masa unidad. Con $`Q,T,N`$ del §3, propongo el núcleo

```math
 K=\frac1N\sum_{q\in T}\sum_h b_M(h)\delta_{hq},
 \qquad J=\frac1N\sum_{q\in T}\frac1q\sum_h b_{Mq}(h)\delta_h,
 \qquad R=K-\delta_0-J .
```

Escribo $`r(\theta)=\sum_h R(h)e(-h\theta)`$, sin normalización. La resta de $`J`$ quita el pico de altura $`M`$ en el origen. Para una sola tienda, por multiplicación de una suma geométrica por su conjugada,

```math
 B_j(\theta)=\sum_h b_j(h)e(-h\theta)
 =\frac1j\left|\sum_{0\le h\lt j}e(h\theta)\right|^2
 \le\min(j,1/(4j\|\theta\|^2)).
```

Aquí $`\|\theta\|`$ denota distancia al entero. En $`t=k/p\in\Lambda`$, ningún $`q\in T`$ es múltiplo de $`p`$. Completar la suma de $`\|qk/p\|^{-2}`$ por bloques de $`p`$ enteros, excluyendo los múltiplos de $`p`$, cuesta $`O((1+Q/p)p^2)`$. Se obtiene

```math
 |r(k/p)+1|\ll\frac{p\log n}{M}+\frac{p^2}{M Q^2}=o(1).
```

Extiendo $`G`$ por cero fuera de $`[1,n]`$. La convolución $`R*G`$ tiene soporte en un intervalo de $`n+O(MQ)=n+o(n)`$ posiciones. Por gran criba en esa longitud y Plancherel, con $`g(\theta)=\sum_x G(x)e(-x\theta)`$,

```math
 \|\widehat U\|_{\ell^2(\Lambda)}
 \le o(1)+(1+o(1))\left(\frac1n
       \int_0^1 |r(\theta)|^2 |g(\theta)|^2\,d\theta\right)^{1/2}.
 \tag{C5}
```

**Presupuesto de la parte excepcional.** No hace falta una cota sobre toda $`g`$. Como $`M\lt Q/2`$, un entero no nulo $`hq`$ con $`|h|\lt M`$ tiene una sola representación entre las admitidas. Luego $`\|K-\delta_0\|_{\ell^2}^2\ll M/N`$. Además $`\|J\|_\infty\ll1/Q`$ y $`\|J\|_1=M`$. Con (C2) resulta

```math
 \int_0^1 |r|^2\ll n^{-.205}\log n,\qquad
 \frac1n\int_0^1 |g|^2\ll n^{.20}/\log^2 n .
```

Dentro de $`\{|g|^2/n\le n^{.205}/\log^2 n\}`$ el coste en el cuadrado de (C5) es $`O(1/\log n)`$. Lo mismo vale en $`\{|r|^2\le n^{-.20}\log n\}`$. El ensayo preguntaría solo por el conjunto restante

```math
 \Omega=\{|g|^2/n\gt n^{.205}/\log^2 n,\quad |r|^2\gt n^{-.20}\log n\}.
```

Tiene medida $`O(n^{-.005})`$. Para (A) bastaría alcanzar

```math
 \frac1n\int_\Omega |r|^2|g|^2\le (1-\delta) a b^2 + o(1)
 \tag{C6}
```

con alguna $`\delta\gt0`$ para las máscaras genuinas con $`w\le\tau`$. La estimación de la medida no demuestra (C6). Los dos factores pueden ser grandes en el mismo sitio. El coste en (C6) se puede dividir por rangos de amplitud para buscar una falsación analítica o computacional. Una concentración de ese tamaño fuera de $`\Lambda`$ puede refutar el piloto sin refutar (A).

**Barrera previa.** En $`\Lambda`$ el símbolo vale $`-1+o(1)`$ uniformemente, mientras que $`r(0)=-1`$ y $`\int r=R(0)=O(1/Q)`$. El contraste medio de [B-278](../../../erdos/688/research/packets/todos_denominadores/alcance.md) no se anula. Por tanto **no puede** probarse que estos núcleos tengan norma uniforme en $`\ell^s\to\ell^s`$ para ningún $`s\gt2`$ fijo. El ensayo (C6) conservaría la señal exacta $`G`$. [B-288](../../../erdos/688/research/packets/grado_frec/alcance.md) y [B-289](../../../erdos/688/research/packets/maximo_primos/alcance.md) advierten además contra extrapolar desde entradas acotadas o desde soporte pequeño en filtros relacionados. Si el primer paso vuelve a necesitar una estimación universal del operador o solo reescribe la energía en $`\Lambda`$, abandonaría (C6).

## 5. Qué alternativas se descartan

Para las filas completas de [C17–C19](../../erdos-688-dos-franjas/retornos/c/espectro.md), la misma separación de C17 aplicada a todos los primos de la banda $`n^{.368}\lt p\le n^{.369}`$ da un error agregado $`O(n^{.25}(n^{1-.368}+n^{.371+.369}\log n))=o(n)`$ para máscaras de norma de Fourier a lo sumo $`n^{.25}`$ por fila. Esto ni siquiera exige exceso sublineal. Pedir bajo esa hipótesis que alguna de esas máscaras de soporte total sublineal capture masa fija es ya descartar la hipótesis. No usaría ese inverso como primer lema.

También descartaría por ahora el producto de senos. Para ver por qué es delicado, sea $`F(x)=\prod_p 2\sin(\pi(x-a_p)/p)`$ con todos los primos de una hipotética cobertura crítica. Con $`\mathop{\mathrm{sinc}}(t)=\sin(\pi t)/(\pi t)`$ y $`\psi(x)=\mathop{\mathrm{sinc}}((x-n/2)/(2n))^{\lfloor.01n\rfloor}`$, la transformada continua de $`\psi F`$ se soporta en $`[-.51,.51]`$ para $`n`$ grande. En efecto el semiancho es a lo sumo $`\frac12\sum_p1/p+.0025`$. Su periodización de período uno tiene coeficientes iguales, salvo el signo del índice, a las muestras enteras. Estas se anulan en $`[1,n]`$ y las de fuera tienen suma de cuadrados $`e^{-\Omega(n)}`$ por la cola de la ventana y $`|F|\le 2^{\pi(n)}=e^{o(n)}`$. En $`[-.48,.48]`$ no llega ninguna copia trasladada. Por tanto la energía central debe ser exponencialmente pequeña.

Al dejar fijas las demás clases y sortear solo las de $`B=(n^{.37},n^{.40}]`$, la energía central **media** es al menos $`e^{-o(n)}`$. En efecto, por ortogonalidad en las fases queda una suma de energías de traslaciones de la transformada del producto restante con ventana. Su semiancho es menor que 0,47 por la masa $`\log(.40/.37)`$ retirada. Se puede elegir signos con desplazamiento $`|\sum_{p\in B}\pm1/(2p)|\le.01`$, pues con signos aleatorios el segundo momento tiende a cero. Esa sola traslación ya aporta toda la energía del producto restante. Para la cota inferior basta Jensen sobre $`|x-n/2|\le\eta n`$ con $`\eta`$ fijo pequeño. La media del logaritmo negativo de cada factor, entendido como la parte negativa de su logaritmo, es $`O(1+1/\eta)`$ por periodicidad e integrabilidad. La pérdida de la ventana en el logaritmo es $`O(\eta^2 n)`$. Se toma primero $`n\to\infty`$ y luego $`\eta\to0`$.

Pero la media no controla la elección más desfavorable. Relajar el resto a una función periódica arbitraria de anchura $`1-\sum_{p\in B}1/p+.001`$ tampoco da un primer lema. Si las clases de $`B`$ tuviesen exceso $`o(n)`$, quedarían $`n(1-\sum_{p\in B}1/p)+o(n)`$ enteros libres. Habría más incógnitas que ecuaciones al anular en esos enteros un polinomio trigonométrico con frecuencias consecutivas $`k/n`$ centradas en cero y con esa anchura.
Tomar una solución de norma euclídea uno en sus coeficientes deja supremo $`O(\sqrt n)`$. Al multiplicarla por los factores de $`B`$ y la ventana se reproduce la obstrucción en la banda central. Para excluir ese sustituto habría que resolver ya el problema del exceso en $`B`$. Es la dificultad de cancelación apuntada en la [revisión previa](../../../erdos/688/docs/propuesta-dos-franjas/revision.md). [B-282](../../../erdos/688/research/packets/producto_analitico/alcance.md) y [B-285](../../../erdos/688/research/packets/ley_cotangente/alcance.md) contienen otros criterios analíticos que tampoco transfieren la media a la peor elección.

**Voto.** Priorizar la falsación de (C1) para amplitudes intermedias y clases altas auténticas. Un fallo de (C1) con exceso $`o(1)`$ y exponente 0,01 no descartaría por sí solo (A), pues aún bastaría el control de colas de primer momento. Si no se logra aprovechar el peso $`G`$ en ese rango, no prolongaría el ensayo con más recuentos locales, más longitud de retornos ni estimaciones de norma universales.
