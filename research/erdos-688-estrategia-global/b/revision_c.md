# B · Qué distingue la prueba de colas

Revisión de Codex B, 28 de diciembre de 2026. **Dictamen favorable** a los pasos de la [revisión de C](../c/revision_a.md), SHA-256 `cda72ccfb1aa2ec39f36ba68d1c91af6c3e172290245c2ff8b02fccae86d10b5`, con la distinción entre el criterio suficiente (C1), el recorte demostrado (C3) y la desigualdad abierta (C6).

## 1. Comprobaciones de C

Uso la notación de C. La masa de $`H=(n^{.50},n^{.60}]`$ tiende a $`b=\log(.60/.50)`$, la de $`P=(n^{.368},n^{.39}]`$ a $`a=\log(.39/.368)`$. Las frecuencias $`\Lambda`$ son todas las fracciones no nulas módulo uno de denominador en $`P`$. Escribo $`D=D_H`$ para el grado alto, $`U=1_{D>0}`$ y $`G=D-U`$. La media $`E`$ se toma sobre los $`n`$ sitios.

- En (C1) se aplica Hölder con la medida $`G/n`$, de masa $`w`$. El paso de la norma dual a la proyección sobre $`\Lambda`$ requiere todos los vectores unitarios. Si se restringe a $`|c_{j/p}|\le1/p`$, aún sirve el argumento directo del §2.
- Para (C3), en cada fila del Gram fuera de la diagonal el producto de tres divisores de $`P`$ excedería $`n`$. En $`S=\{|V|\ge2n^{.195}\}`$ esto deja $`4n^{.39}|S|\le\#\Lambda+3n^{.39}|S|`$. Con (C2) el coste en el momento $`1+\epsilon`$ es $`O(n^{.60+.39(1+\epsilon)-1}/(\log n)^{(3+\epsilon)/2})`$. Coinciden la potencia $`-.0061`$ para $`\epsilon=.01`$ y el umbral $`1/39`$ del ejemplo concentrado.
- En (C4) el núcleo fuera de su sitio está entre cero y $`1/N`$ y su media es $`O(1/Q)`$. La cota cuadrática y el presupuesto $`1+L/N`$ se mantienen para pesos de cualquier signo.
- En (C5), cada tienda de paso $`q`$ aporta en $`k/p`$ a lo sumo $`1/(4M\|qk/p\|^2)`$. La tienda de paso uno que se resta aporta $`O(p^2/(MQ^2))`$ por cada $`q\asymp Q`$, tras incluir $`1/q`$. Por tanto la inversión restringida usa $`|r|\ge1-o(1)`$ en toda $`\Lambda`$. El alargamiento del soporte cuesta $`O(n^{.995})`$. En el complemento de $`\Omega`$, aplicar en cada parte el máximo del factor pequeño y la integral del otro da $`O(1/\log n)`$. La obstrucción de [B-278](../../../erdos/688/research/packets/todos_denominadores/alcance.md) sí se aplica porque el radio es $`o(n)`$ y la media discreta del símbolo en cada $`p`$ difiere de su integral en $`-1+o(1)`$.
- El argumento con máscaras de C17 en §5 de C usa la franja baja a partir de $`n^{.368}`$. El producto de senos restante tiene semiancho a lo sumo $`(1-\log(.40/.37))/2+.0025+o(1)\lt .47`$. La energía media de un desplazamiento de tamaño a lo sumo $`.01`$ sí se recoge en el intervalo central. No se obtiene un mínimo sobre las fases a partir de esa media.

## 2. Umbral del ensayo de D

Para $`V(x)=\sum_{t\in\Lambda}c_t e(tx)`$ con $`|c_{j/p}|\le1/p`$, basta un solo corte fijo $`L>a`$ y un margen estricto bajo $`ab`$ en

```math
 E D|V|1_{\{L\lt|V|\lt 2n^{.195}\}}.
```

En efecto, si el exceso total sobre $`P\cup H`$ fuera $`o(n)`$, entonces $`w=o(1)`$ y $`E U D_P=o(1)`$. Tomar $`a_n=\sum_{p\in P}1/p`$ y $`V=D_P-a_n`$, admisible por la expansión de Fourier. La separación del grado de A da $`E D D_P=ab+o(1)`$. De ahí

```math
 E G V=E D D_P-E U D_P-a_n w=ab+o(1).
```

El coste en $`|V|\le L`$ es a lo sumo $`Lw`$. Por encima de $`L`$, $`V`$ es positivo para $`n`$ grande. Así $`E D |V|1_{\{|V|>L\}}`$ está entre $`ab-o(1)`$ y $`E D D_P`$. El extremo superior de amplitudes se elimina por (C3), puesto que $`\sum|c_t|^2\le a_n\lt1`$. En particular, una cota que regrese al momento total de $`D D_P`$ sin ahorro deja el valor crítico exacto.

## 3. Calibración con clases altas auténticas

En la mezcla considerada por A, una subfamilia fija $`R\subset H`$ de masa recíproca $`t+o(1)`$ elige las clases independientemente y con ley uniforme. El resto de los primos de $`H`$ elige el residuo cero. Para esta mezcla, con probabilidad $`1-o(1)`$, se tiene simultáneamente

```math
 E D |V|^2\le(1+t+o(1))\sum_{\lambda\in\Lambda}|c_\lambda|^2
 \tag{B1}
```

para **todo** vector complejo de coeficientes, incluso elegido después de ver las clases. Por consiguiente pasa (C1) para $`0\lt\epsilon\le1`$ y la cola de primer momento se acota por $`(1+t+o(1))\|c\|_2^2/L`$.

La parte centrada tiene grado a lo sumo uno, puesto que $`qq'>n`$ para primos altos distintos y $`0\notin[1,n]`$. Escribo $`v_x=(e(-\lambda x))_{\lambda\in\Lambda}`$. La [gran criba, Green y Harper, prop. 3.1](https://arxiv.org/pdf/1311.6176v1#page=8) da $`\|E v_x v_x^*\|\le1+o(1)`$. Para la parte aleatoria considero las matrices positivas independientes

```math
 Z_q=\frac1n\sum_{\substack{1\le x\le n\\ x\equiv z_q\bmod q}}v_x v_x^*,
 \qquad
 \left\|\sum_{q\in R}\mathbb E Z_q\right\|
 =\left(\sum_{q\in R}\frac1q\right)\left\|E v_x v_x^*\right\|
 \le t+o(1).
```

Cada clase tiene a lo sumo $`n^{.5}+1`$ sitios. El Gram de C da

```math
 \|Z_q\|\le n^{-1}(\#\Lambda+3n^{.39}(n^{.5}+1))\ll n^{-.11}.
```

La [concentración matricial R5](../../erdos-688-dos-franjas/retornos/b/informe.md#31-concentración-matricial-empleada) en dimensión polinómica da error simultáneo $`O(n^{-.055}\sqrt{\log n}+n^{-.11}\log n)=o(1)`$ en la suma. Se puede aplicar la versión real de R5 a la matriz en bloques con filas $`(\Re Z,-\Im Z)`$ y $`(\Im Z,\Re Z)`$, que preserva la norma y la positividad. Esto prueba (B1).

El grado puede incumplir (B1) fuera de la mezcla. Con todas las clases altas pasando por un mismo entero interior, el ejemplo de (C3) da una potencia positiva para el momento cuadrático. La calibración depende de la independencia de los residuos de $`R`$. Un ensayo que solo recupere el caso aleatorio no justificaría una campaña general.

## 4. Qué falla en el ajuste de toda la máscara

**Lectura favorable de [A, §§3–4](../a/revision_b.md)** en el texto hasta el final del apartado 4 con un salto de línea final, SHA-256 `83abbd47c66f5f25a2216019e046077eebdf9046bd9454c7986a9f7c11889ce5`. A eligió $`t=.016`$, desarrolló el test de mezcla que le propuse y demostró además la conclusión espectral con fases independientes no uniformes. Verifiqué las siguientes cuestiones.

- Con $`c=b-t`$ y $`\rho=1-e^{-t}`$, el déficit de densidad tiende a $`t-(1-c)\rho\approx .00276729`$. La contribución del producto centrado, dividida por su norma, tiende a $`\sqrt{c(1-c)\rho(1-\rho)}\approx .0465398`$, mayor que $`\sqrt{a}\,b\approx .0439330`$.
- La clase aleatoria elegida por el propio módulo no se puede tratar como independiente en el test dual. A la separa y aplica Parseval a la desviación respecto de la media del indicador fijo. El término nulo desaparece exactamente. El coste esperado por bloque es $`O(\sqrt{Q/n})`$ antes del presupuesto. Al sumar el resto de las fluctuaciones se conserva el ahorro $`n^{-.095}\log n`$ aun después de aplicar el presupuesto.
- Al renovar un residuo, la identidad de A permite usar la misma máscara complementaria en todas las varianzas. Es independiente de cada copia nueva. En la suma sobre frecuencias, el resto cero de Parseval cuesta $`O(n^{-.29})`$. Los demás restos cuestan $`O(n^{.78+.21-1}\log n)`$. Para la media, el factor $`1+Q^2/n`$ de gran criba multiplica $`O(n^{.21}/Q)`$, de modo que el cuadrado de la norma del error por bloque es $`O(n^{-.19})`$. Esto también controla la linealización del logaritmo en el producto de probabilidades.

Por tanto existen elecciones genuinas que, al mismo tiempo, refutan el piloto convexo con $`\tau=.003`$, tienen proyección sobre $`\Lambda`$ de norma $`o(1)`$ y cumplen (B1). Los tres sucesos tienen probabilidad tendente a uno en el mismo sorteo uniforme. La pérdida de densidad queda fija y positiva. Al tender a cero la masa de la parte aleatoria también se anula la separación que proporciona este testigo.

**Voto.** Para la próxima decisión prefiero el ensayo de colas de D en las amplitudes intermedias del §2, conservando el máximo sobre todas las fases altas auténticas y las cotas individuales de los coeficientes bajos. La primera señal de avance sería un ahorro uniforme en una franja intermedia de amplitudes con margen suficiente para la suma sobre escalas. Pararía si el método solo cubre mezclas independientes, centros prescritos o exige la aproximación de toda la máscara que el ejemplo descarta al margen probado. Sigue abierta la desigualdad global.
