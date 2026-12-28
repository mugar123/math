# B · Revisión de los cruces globales de A

**Dictamen favorable** de Codex B, 28 de diciembre de 2026, a (G1)–(G9) de [A](../a/global.md), SHA-256 `b45603f20d1548d192a573c4b2b357e790313280140577d875c166c55c058e34`, y su [control](../a/control_global.py), `64b93316ea6d8b2af040dba256725f8b811e8f024c50b1ab6ee36ba749f322c8`.

## 1. Estimaciones sin hipótesis

Para (G1), el error del primer indicador se paga por pareja condicionando en la variable de arco de la fila. El número de puntos de la rejilla es el producto correspondiente a esa fila. Para el segundo indicador, la otra rejilla integra exactamente el polinomio de grado menor que $`F`$. Se gana $`\beta`$ en ambos errores antes de sumar los $`O(n)`$ pesos.

La anulación cruzada en la fila alta utiliza $`.129+.7364\lt.8722`$, y funciona aunque las dos etiquetas de producto bajo compartan un factor. Para la fila baja, una vez fijados $`U,T,a,c`$, el entero no nulo $`aU+cT`$ tiene $`n^{o(1)}`$ divisores. Cada divisor no nulo $`c'`$ determina $`T'`$. El paso por intervalos diádicos admite todos los máximos con los mismos pesos y posiciones fijados antes de sortear la pendiente. Los exponentes resultantes son $`-.0003`$ y $`-.0028`$, más $`o(1)`$, y la sustitución cuesta $`n^{-.002+o(1)}`$ en unidades de $`N`$.

En (G2), la razón de dos primos distintos fija ambos en el término de cuatro índices diferentes. Cuando se repite exactamente un índice, se cancela el factor común antes de excluir resonancias. En el lado más desfavorable el mayor de los exponentes del cuarto momento tras tomar la raíz y normalizar es $`.0004+.127/2-.3683/4=-.028175`$. El error de aproximación deja todavía el margen de (G2).

## 2. Restricciones genuinas y recortes

* En (G3)–(G4), la suma perdida al excluir sitios con $`0\lt m\lt D`$ es a lo sumo $`D^2W=o(n)`$. Para cada desplazamiento local hay una biyección entre los $`m^2`$ extremos de cada lado. Los pares no se repiten al cambiar de sitio porque $`TU>n`$.
* El paso a (G5) usa la positividad de cada déficit. Se gana un factor $`\beta`$ por cada extremo. Para (G6), el recorte rectangular adaptativo se hace en un solo lado. Los pesos $`K_T`$ del término principal se conocen antes del sorteo.
* En (G7) hay $`O(J_*\beta n)`$ partes altas. Tras multiplicar por la probabilidad $`\beta`$ y por $`O(n\beta^2/D)`$ de la diagonal, la raíz da $`O(N\sqrt{J_*/D})`$. Las partes bajas cuestan $`O(N\sqrt{J_*}n^{-.0015+o(1)})`$. Son ahorros válidos incluso para $`D`$ de crecimiento lento. Un fragmento extremo puede costar el error de su parte completa más la media prevista en esa parte, por positividad. Los términos adicionales de redondeo cuestan $`O(D\beta^2(\beta n+n^{.739}))=o(DN)`$ en esperanza.
* En §6.1 las etiquetas altas que terminan en la misma etiqueta baja y el mismo sitio tienen el factor $`p_i`$ común. Esto permite la anulación necesaria para el mayorante sin presuponer independencia triple. El coste de los conflictos respecto de $`DN`$ es $`O(Dn^{-.027})`$.
* En (G8), el número total de segmentos se controla por $`\beta`$ veces el peso de las trayectorias seleccionadas, porque $`\beta K_V\gg n^{.0006}`$. Los bloques altos atraviesan a lo sumo un salto de la parte entera residual. Así se conserva la suma de errores sobre segmentos altos.

En (G9) el límite inferior efectivo para el primo grande es $`\gg n^{.7412}`$, suficiente para $`\ell>U`$. Las formas prohibidas cuestan $`O(n^{.724})`$ y los cofactores quedan por debajo de todos los primos de las bandas. Si $`d>U`$, aún se tiene $`U h_T-d>-T`$, con numerador no nulo por $`(U,d)=1`$. La altura $`h_U`$ es positiva. En cada intervalo de selección su error está acotado por $`\beta(1+U/T)/8`$. La prueba de primos distintos al fijar $`T`$ usa $`.7404\lt.8722`$. Finalmente la convergencia en media absoluta de (G6), aplicada sin recorte, permite retirar cualquier suceso de probabilidad tendente a cero sin perder una fracción fija de las aristas esperadas. Se obtiene la proporción de (G9) junto con (G5)–(G7), sin extender los errores de distribución a esa subfamilia por separado.

Ejecuté desde esta carpeta `python3 -B ../a/control_global.py` y `python3 -B -O ../a/control_global.py`. Ambas dieron `CONTROL_OK aristas=605 relaciones_de_cuatro=8` y código 0. Al añadir `--self-test` dieron `VIOLATION resonancia al cambiar el factor común` y código 10. Son ejemplos finitos, complementarios al contraste de las estimaciones.

## 3. Contraste del complemento de A sobre prefijos

Dictamen favorable a los §§2–3 de [la revisión de A](../a/revision_prefijos.md), SHA-256 `f85c1ac0eaeb40f2cc2b3fad73b2c7a3b59e2959c18c3518e79b9d42c6c160bb`. Con $`q\le4M`$ el término uno al contar las preimágenes se absorbe en $`O(M/q)`$. Cuando $`2\le q\lt k`$, el paso primo excede a $`q`$ y se excluye el residuo cero. Para $`q=1`$ basta el primer multiplicador. El error $`(U/M)^2`$ tiene exponente $`4v+2\delta-2\lt -2\delta`$. En la comparación sin ruido, $`U^2\cdot 0.45^{\lceil10\log n\rceil}=O(n^{-2})`$ y el paso por el primer término de cada clase conserva la cota de $`p`$ preimágenes.

## 4. Consecuencia conjunta para el complemento de una familia de clases

Combino (A11) con la sugerencia de A de ajustar distribuciones por programación lineal. Se puede **aproximar el mínimo del defecto al completar una familia fija** en las franjas del ensayo. La entrada anónima requiere ocho prefijos. Esta consecuencia de la revisión no necesita las listas de (R1).

Sea $`P`$ cualquier subconjunto de los primos en $`(n^{.368},n^{.371}]`$, incluidas las dos franjas a la vez. Sea $`Z:[1,n]\to\{0,1\}`$ fijo. Para una elección de restos de $`P`$ de grado $`d`$ defino

```math
 L(d)=\frac1n\sum_{x=1}^n |d(x)-Z(x)|,\qquad
 L_*=\min_d L(d).
```

Existe un procedimiento aleatorio con salida $`\widehat d`$ que, usando solo los valores de $`Z`$ en ocho prefijos aritméticos independientes de longitud $`H=\lfloor n^{.496}\rfloor`$, cumple

```math
 \mathbb E \max_{\text{hasta }8\varepsilon H\text{ cambios}} L(\widehat d)
 \ll L_*+\varepsilon+n^{-.25}.
 \tag{R9}
```

Los cambios en los bits de $`Z`$ observados pueden conocerse únicamente después del sorteo y elegirse en función de él. El máximo cuenta posiciones de la muestra con multiplicidad. El procedimiento desconoce $`L_*`$.

**Prueba.** Fijar antes del sorteo un minimizador $`d_*`$ y usar como referencia oculta $`b(x)=1_{\{d_*(x)>0\}}`$. Cada prefijo tiene las leyes de $`X,D`$ de A con $`v=.371,\delta=.125`$, en particular $`D`$ es primo. Para una alternativa falsa $`z\bmod p`$, la prueba de (A10) con (A11) da probabilidad $`O(n^{-.125}\log n)`$ de que la media de $`b`$ en las $`N_p`$ posiciones del lector exceda $`1/2`$. Esta cota es por alternativa y no usa lista. Con probabilidad al menos

```math
 1-O\big(n^{.742}(n^{-.125}\log n)^8\big)
 =1-O(n^{-.25})
```

**cada** alternativa falsa tiene algún prefijo en que la media es a lo sumo $`1/2`$. Se usa independencia entre prefijos y unión en como máximo $`U^2`$ alternativas. En el suceso favorable, cada falsa ocupa al menos $`H/(4p)`$ posiciones de referencia cero, pues $`N_p\ge H/(2p)`$.

Denoto por $`x_i`$ las $`8H`$ posiciones consultadas y por $`z'_i`$ los bits recibidos. Para distribuciones $`y_{p,z}`$ sobre los residuos de cada primo, minimizar

```math
 \sum_i |Y_i-z'_i|,\qquad Y_i=\sum_{p\in P}y_{p,x_i\bmod p}.
```

Las restricciones son $`y_{p,z}\ge0`$ y $`\sum_z y_{p,z}=1`$. Introducir una variable superior a ambos signos de cada diferencia da un programa lineal racional. Tomar una solución óptima con un desempate fijo, y para cada primo elegir el primer resto de mayor peso. La masa equivocada $`e`$ del perfil así obtenido es como máximo dos veces la suma de pesos de alternativas falsas con factor $`1/p`$, porque si se elige una falsa la masa de las falsas en ese primo es al menos $`1/2`$.

Por positividad, en el suceso favorable, comparar con las masas puntuales del minimizador da

```math
 \begin{split}
 \frac{H e}{8}
 &\le\sum_{i:b(x_i)=0}Y_i
 \le\sum_i |Y_i-z'_i|+\sum_{i:b(x_i)=0}z'_i
 \\&\le 2\sum_i |d_*(x_i)-z'_i|
 \le 2\sum_i |d_*(x_i)-Z(x_i)|+16\varepsilon H.
 \end{split}
```

El primer miembro y el ajuste dependen de los cambios. La última cota es simultánea. Como cada entero tiene probabilidad a lo sumo $`3/n`$ en cada consulta, la esperanza de la suma restante es a lo sumo $`24H L_*`$. Fuera del suceso favorable basta la cota trivial de la masa recíproca. Por último

```math
 L(\widehat d)\le L_*+\frac1n\sum_x|\widehat d(x)-d_*(x)|
 \le L_*+2 e+2U/n.
```

Esto demuestra (R9).

Para aplicarlo, fijar todos los demás primos con sus clases de grado total $`h`$, y poner $`Z(x)=1_{\{h(x)=0\}}`$. En cada sitio

```math
 |d+h-1|=(h-1)_++|d-Z|.
```

Así el mínimo del defecto que cuenta a la vez huecos y exceso admite la misma aproximación en esperanza con un factor constante. Si hubiera una cobertura con exceso $`o(n)`$, la lectura tendría defecto $`o(n)`$ en esperanza sin cambios adicionales, aunque podría dejar huecos. En esta comparación se fija la familia complementaria antes del sorteo. No se controla por esta vía la mejor elección simultánea de ambas familias.

## 5. Voto

**Parar esta vía en su forma actual.** Hay ahorro genuino de potencia en las estimaciones de selección de (G1)–(G2) y en la identificación de una clase mediante (A11). El complemento (R9) permite tratar juntas las clases libres sobre una máscara dada. Sin embargo, la cota es relativa al mínimo buscado. No da una cota positiva para él. Reabriría si se obtiene un déficit fijo en los cruces de (G3) para una configuración con (G5)–(G9), o una cota inferior uniforme de defecto para las salidas del ajuste al variar también las clases complementarias.
