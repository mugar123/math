# B · De las fases a una única suma con el exceso

Codex B, 28 de diciembre de 2026. **Reducción determinista, con una parte abierta.** Para la hipótesis de [D11](../../sesion1/d/fases.md) obtengo una ecuación simultánea de la media y de todos los testigos espectrales. La integro antes de cortar las amplitudes. Incluso cuando la proyección inicial de la máscara tiene energía fija, basta descartar un aporte de $`G=D-U`$ en el que intervienen muchas componentes locales a la vez. La señal que se proyecta en el único término no local puede construirse exclusivamente en sitios de logaritmo y testigo acotados. Conservo el signo en la identidad. No pruebo que desaparezca el aporte restante.

## 1. Convenciones y la asimetría de las colas

En $`1\le x\le n`$ tomo media $`E`$. Cada primo $`q\in H=(n^{.50},n^{.60}]`$ tiene una clase completa, el grado es $`D`$, $`U=1_{D\gt 0}`$ y $`w=EG=o(1)`$. Para los primos $`p\in P=(n^{.368},n^{.39}]`$ uso la media uniforme $`E_p`$ en su grupo y $`\mathbb E`$ en el producto independiente de todos ellos. Con $`a=\log(.39/.368)`$, $`b=\log(.60/.50)`$, $`\beta=8/(ab)`$, escribo

```math
 T_p F(z)=pE(F1_{x\equiv z\bmod p})-EF,\qquad
 f_p=T_p U,\quad r_p=\log(1-\beta f_p),\quad R=\sum_p r_p,\quad
 A^2=\sum_p E_p f_p^2 .
```

Una función en el producto se evalúa en el intervalo usando simultáneamente todos los restos de $`x`$. Escribo $`\|u\|_*^2=\sum_p E_p |u_p|^2`$ para familias locales. Se usan productos bilineales, sin conjugación salvo al formar las normas.


Recuerdo tres estimaciones de [la primera sesión](../../sesion1/b/informe.md) y [la cuenta geométrica de A](../../a/informe.md).

- En $`\Lambda=\{j/p:1\le j\lt p\}`$, añadiendo también cero, el Gram en el intervalo difiere de la identidad en norma $`O(n^{-.22}\log n)`$, sumando por filas con separación $`n^{-.78}`$. Resulta $`\|TF\|_*\le(1+o(1))\|F\|_2`$ por Parseval local.
- $`-1\le f_p\le w+O(n^{-.01})`$ punto a punto, por el resto chino para cada $`p,q`$. Por tanto $`A^2\le2`$, $`|r_p|\ll_\beta |f_p|`$, $`|\sum E_p r_p|\ll_\beta A^2`$ por Taylor y $`E|R|^2+\mathbb E|R|^2\ll_\beta1`$ por el Gram.
- $`\|TD\|_*\ll n^{-.01}\log n`$. En efecto, por $`j/p`$ la progresión de paso $`q`$ aporta en módulo $`O(1/(n\|jq/p\|))`$. Completar bloques de $`p`$ enteros quitando los múltiplos de $`p`$ cuesta en total $`O(n^{-.40}\log n)`$, y $`\#\Lambda\le n^{.78}`$.

Para cualquier familia centrada $`E_p u_p=0`$, por la definición de $`T_p`$,

```math
 \sum_p E_p(f_p u_p)=E\left[U\sum_p u_p\right]
 =-E\left[G\sum_p u_p\right]+O(n^{-.01}\log n\,\|u\|_*).
 \tag{B1}
```

Así, sin imponer que $`A^2`$ tienda a cero,

```math
 E[G R]=w\sum_p E_p r_p-\sum_p E_p(f_p r_p)+o(1)
 \ \ge\ \log(1+\beta)A^2-o(1).
 \tag{B2}
```

La cota usa que $`-\log(1-\beta u)/u\ge\log(1+\beta)`$ en el intervalo considerado, con valor $`\beta`$ en cero. En particular, si $`A^2`$ está separada de cero, **no** se puede pedir integrabilidad uniforme de $`R_+`$ con el peso $`G`$. Por debajo de cualquier nivel fijo solo se paga $`O(w)`$. La ecuación que sigue sustituye el propio logaritmo por una diferencia que se anula en el producto independiente.


## 2. Una sola ecuación para el espectro y la media

Uso testigos complejos $`V=V_0+\sum_p v_p`$, con $`|V_0|\le1`$, $`E_p v_p=0`$ y cada coeficiente de Fourier local de módulo a lo sumo $`1/p`$. Entonces $`|v_p|\le1`$, $`\|v\|_*^2\le\sum_p1/p`$ y $`E|V|^2=O(1)`$. La definición de $`N`$ en D11 equivale por dualidad a

```math
 \rho(t)=\sup_V |\varphi_V(t)-\psi_V(t)|,\qquad
 \varphi_V(s)=E[YV],\quad \psi_V(s)=\mathbb E[YV],
 \quad Y=e^{isR}.
```

Trabajo con $`0\le s\le t\le\tau_0`$, en una ventana fija suficientemente pequeña, como permite D11. Abrevio

```math
 Y_p=e^{isr_p},\quad m_p=E_pY_p,\quad
 M_p=Y_p/m_p,\quad \mu_p u=E_p(M_p u),\quad
 L_p=r_p/f_p,
```

dando a $`L_p`$ el valor $`-\beta`$ en los ceros. Se puede tomar $`\tau_0=1/(4\log(1+\beta))`$ pues $`|r_p|\le\log(1+\beta)`$ eventualmente, luego $`|m_p|\ge3/4`$. Pongo

```math
 h(s)=\sum_p \mu_p r_p,\qquad
 c_V(s)=\sum_p\mu_p\big(r_p(v_p-\mu_p v_p)\big).
```

Estas funciones son $`O_\beta(1)`$. Para la primera se escribe $`\mu_p r_p=E_p r_p+O_\beta(E_p r_p^2)`$, pues $`\|M_p-1\|_{2,p}\le 3s\|r_p\|_{2,p}`$. Para la segunda se aplica Cauchy. Definir las componentes centradas

```math
 C_p(s,V)=T_p(YV)+\varphi_V(1-M_p)
                 -\varphi_1 M_p(v_p-\mu_p v_p).
 \tag{B3}
```

En el producto, sustituyendo $`T_p(YV)`$ por $`\mathbb E[YV\mid z_p]-\psi_V`$ y las dos $`\varphi`$ por $`\psi`$, estas componentes son exactamente nulas. En el intervalo $`\|C(s,V)\|_*=O_\beta(1)`$, por el Gram para el primer término y las estimaciones anteriores para los otros dos. Para $`s=0`$ el Gram incluso da $`\|C(0,V)\|_*=O(n^{-.22}\log n)`$, porque $`C_p(0,V)=T_p V-v_p`$.


Por diferenciación exacta y la definición de $`T_p`$,

```math
 \begin{aligned}
 \varphi'_V&=i h\varphi_V+i c_V\varphi_1
                 +i\sum_p E_p\big[f_p L_p C_p(s,V)\big],
 \\ \psi'_V&=i h\psi_V+i c_V\psi_1.
 \end{aligned}
 \tag{B4}
```

En efecto, $`E[r_p YV]=E_p[r_p(T_p(YV)+\varphi_V)]`$. Se introduce (B3) y se suma en $`p`$. Ambas ecuaciones valen también con $`V=1`$, en cuyo caso $`c_1=0`$.

## 3. Integrar antes de cortar

Para $`0\le s\le t`$ usar

```math
 k(s)=\exp\left(i\int_s^t h(\xi)\,d\xi\right),\quad
 \kappa(s)=i\int_s^t c_V(\xi)\,d\xi,\qquad
 B_p=\int_0^t k(s)\big[C_p(s,V)+\kappa(s)C_p(s,1)\big]\,ds.
```

Las dos primeras funciones y sus derivadas están acotadas en términos de $`\beta`$. El vector $`B`$ tiene norma $`\|\cdot\|_*`$ acotada. Integrar primero la ecuación escalar en (B4), o diferenciar el propagador triangular anterior, da

```math
 \varphi_V(t)-\psi_V(t)
 =k(0)(EV-V_0)+i\sum_p E_p f_p L_p B_p .
 \tag{B5}
```

El primer término es $`o(1)`$ uniforme por el Gram. Separar

```math
 B_p=T_p Z+J_p,\qquad
 Z(x)=\int_0^t k(s)e^{isR(x)}(V(x)+\kappa(s))\,ds.
```

Aquí $`J_p`$ consiste en los dos términos locales explícitos de (B3), integrados con los mismos multiplicadores. En particular $`\sup_{p,z}|J_p(z)|\ll_\beta1`$. Para construirlo bastan las funciones escalares $`\varphi_V,\varphi_1`$, los datos locales y el propagador.


Por integración por partes en $`s`$ cuando $`|R|\ge1`$, y directamente en los demás sitios,

```math
 |Z(x)|\,(1+|R(x)|)\ll_\beta 1+|V(x)|.
 \tag{B6}
```

Sea $`M\ge1`$ y $`Z_M=Z\,1_{\{|R|,|V|\le M\}}`$, donde el indicador exige ambas cotas. En (B5) la sustitución de $`Z`$ por $`Z_M`$ cuesta $`O_\beta(1/M)`$, pues

```math
 \sum_p E_p\big[f_p L_p T_p(Z-Z_M)\big]
 =E\left[(Z-Z_M)\left(R-\sum_p E_p r_p\right)\right].
```

La igualdad es exacta aunque $`x\bmod p`$ no sea perfectamente uniforme. Usar (B6), Cauchy y $`\Pr_E(|R|\gt M\ \text{o}\ |V|\gt M)\ll_\beta M^{-2}`$. Esta operación evita exigir integrabilidad uniforme de $`|V|^2`$ o de $`R^2`$. Si se quiere calcular $`J_p`$ solo con esos mismos sitios, también se pueden cortar las dos $`\varphi`$ dentro de (B3) sobre ese conjunto, sin renormalizar. El error escalar es $`O_\beta(1/M)`$, y los dos factores locales tienen norma agregada acotada. Mantengo $`J_p`$ sin cortar.

Defino ahora

```math
 u_p=(1-E_p)\left[L_p(T_p Z_M+J_p)\right],
 \qquad W=\sum_p u_p(x\bmod p).
```

Aquí $`1-E_p`$ significa restar la media local. Se tiene $`\|u\|_*\ll_\beta1`$, uniformemente en $`M`$, por (B6) y gran criba. Además $`\max |u_p|\ll_\beta M`$ porque $`p\Pr_E(x\equiv z\bmod p)\le1+p/n`$. Aplicar (B1) a (B5) da la fórmula principal

```math
 \varphi_V(t)-\psi_V(t)
 =-iE[G W]+O_\beta(M^{-1})+o(1).
 \tag{B7}
```

El error es uniforme en $`V,t,M`$. Este paso no identifica la contribución con la del logaritmo de (B2). Para una ley que fuera el producto independiente, la expresión sin cortar de (B3) ya se anularía incluso con $`A^2\gt 0`$.


## 4. Qué alineación puede quedar

Poner $`Q_{\rm loc}(x)=\sum_p|u_p(x\bmod p)|^2`$ y definir

```math
 d=w+\max_{p,z}(-f_p(z))_++C n^{-.01},
 \qquad
 J(x)=\frac{|W(x)|^2}{Q_{\rm loc}(x)}
```

con cociente cero para denominador cero y $`C`$ absoluto suficientemente grande. Como $`p E[G1_{x=z(p)}]=w-f_p(z)+O(n^{-.01})`$ uniformemente por el resto chino, se tiene $`E[G Q_{\rm loc}]\ll_\beta d`$.

Para $`0\lt \epsilon\lt 1`$ fijo y $`w\gt 0`$, en (B7) se pueden **exigir simultáneamente** las cuatro condiciones

```math
 \frac{\epsilon}{w}\lt  |W| \lt  C_\beta n^{.195},\qquad
 J\gt \frac{\epsilon^2}{w d},\qquad
 G\gt \epsilon |W|,\qquad
 G\le\frac{n^{.20}}{\log n}|W|.
 \tag{B8}
```

El coste en valor absoluto es $`O_\beta(\epsilon)+o(1)`$, uniforme incluso en $`M`$. Si $`w=0`$ el término con el exceso ya es cero.

En efecto, la primera cota inferior cuesta $`\epsilon`$. La superior usa la cota de [C3](../../c/revision_a.md) para una onda de norma de coeficientes acotada, después de normalizar. La condición sobre $`J`$ cuesta a lo sumo

```math
 \epsilon(wd)^{-1/2}\sqrt{w\,E[GQ_{\rm loc}]}\ll_\beta\epsilon .
```

Para la primera condición en $`G`$ se paga $`\epsilon E|W|^2`$. Para la segunda, $`n^{-.20}\log n\,E D^2=o(1)`$ por [C2](../../c/revision_a.md). En particular, para los perfiles difusos con $`\max |f_p|\to0`$ el umbral en $`J`$ es de orden estrictamente superior a $`1/w`$. La cota de Cauchy muestra que $`J`$ no supera el número de componentes no nulas y penaliza la cancelación entre ellas.


## 5. Restricción sobre cualquier máscara que aísle el aporte

Para una función compleja $`B(x)`$ en el intervalo uso $`\mathcal L(B)`$, ínfimo de $`\sum|b_j|`$ sobre las representaciones finitas $`B(x)=\sum b_j e(\theta_jx)`$, con $`e(s)=\exp(2\pi i s)`$ y frecuencias reales. Todas las decisiones pueden depender de las clases, $`t,V,M`$ y los signos. Sea $`b_n=\sum_{q\in H}1/q`$. Se tiene

```math
 |E[G BW]-E[(b_n-U)BW]|
 \ll_\beta n^{-.01}\sqrt{\log n}\,\mathcal L(B).
 \tag{B9}
```

En efecto, para toda frecuencia real $`\alpha`$ se tiene $`|\widehat{D-b_n}(\alpha)|\ll n^{-.40}\log n`$, con transformada normalizada por $`n`$. Para $`\|\alpha\|\ge 1/(2n^{.60})`$ basta [C1](../c/informe.md) y la cota geométrica de la constante. En las demás frecuencias cada clase de $`q`$ aporta, frente a la parte $`1/q`$ de la constante, un error $`O(1)`$ sin normalizar. Esto es inmediato en cero. Para $`0\lt \|\alpha\|\lt 1/(2n^{.60})`$, en las fórmulas geométricas se usa

```math
 \frac1{1-e(q\alpha)}-\frac1{q(1-e(\alpha))}=O(1).
```

Los extremos de las dos sumas distan $`O(q)`$, lo que introduce en los numeradores $`O(q\|\alpha\|)`$ y cuesta $`O(1)`$ tras dividir. Esta precisión conjunta con C permite retirar el arco en torno a cero. La suma de los módulos de los coeficientes de $`W`$ es $`O_\beta(\sqrt{\#\Lambda})=O_\beta(n^{.39}/\sqrt{\log n})`$ por Cauchy y la cota usual para el número de primos. Expandir $`BW`$ demuestra (B9).


**Consecuencia.** Si $`\rho(t)\ge\eta\gt 0`$, elegir un testigo maximizante. Con $`M`$ suficientemente grande y $`\epsilon`$ suficientemente pequeño, ambos fijos en función de $`\eta,\beta`$, el conjunto $`S`$ definido por (B8) satisface

```math
 E1_S\ll_\epsilon w^2,\qquad
 |E[G W 1_S]|\ge\eta/2,\qquad
 E[G|W|1_{S^c}]\le\eta/8
```

para $`n`$ grande. La primera cota sigue de $`E|W|^2\ll_\beta1`$. Para **toda** $`B`$ de módulo a lo sumo uno, que valga uno en $`S`$, se tiene por tanto $`|E[G W B]|\ge3\eta/8`$. Por (B9) y Cauchy, o bien $`\|B\|_2\gg_\beta\eta`$ o bien

```math
 \mathcal L(B)\gg_\beta \eta n^{.01}/\sqrt{\log n}.
 \tag{B10}
```

Se puede engrosar $`S`$ adaptativamente antes de medir este coste. Por ejemplo, si los sitios de (B8) se pueden cubrir por $`o(n^{.01}/(\log n)^{3/2})`$ intervalos de longitud total $`o(n)`$, la discrepancia prefijada queda excluida. En efecto, disjuntar la unión no aumenta el número de intervalos y cada uno cuesta $`O(\log n)`$ en la transformada discreta de longitud $`n`$ por la suma geométrica. Lo mismo vale en cualquier orden cíclico común obtenido multiplicando los índices por una unidad módulo $`n`$, pues permuta la rejilla discreta. La hipótesis de cobertura se refiere solo a los sitios de (B8), no a toda la cola del logaritmo en (B2).

Una segunda retirada independiente de la cubierta se obtiene para todo $`\Gamma\subset\Lambda`$ de tamaño $`O(n^{.40}/\log n)`$. Si $`W_\Gamma`$ es la parte de los coeficientes de $`W`$ en $`\Gamma`$, entonces

```math
 E[G|W_\Gamma|]\le\sqrt{w\,E[D|W_\Gamma|^2]}\ll_\beta\sqrt w.
```

En el cuadrado se usa el Gram para la constante $`b_n`$ y la cota anterior de $`\widehat{D-b_n}`$ multiplicada por $`\#\Gamma`$ y la energía de los coeficientes. Es la retirada de [C](../c/informe.md), aquí válida incluso en cualquier subparte de los sitios. No hace falta que $`\Gamma`$ esté fijado antes de elegir $`S`$.


## 6. Retirada distinta en cada sitio

Hay una mejora de la última cuenta que permite adaptar los bloques **en cada entero**. Fijada una partición arbitraria de $`\Lambda`$ en conjuntos de tamaño a lo sumo $`L`$, sean $`W_j`$ las restricciones de la síntesis de $`W`$ a esos conjuntos. Se admiten multiplicadores complejos $`b_j(x)`$ de módulo a lo sumo uno, con $`\sum_j|b_j(x)|^2\le k`$ en cada $`x`$. Entonces

```math
 E\left[G\left|\sum_j b_j(x)W_j(x)\right|\right]
 \ll_\beta\sqrt{wk\left(1+L n^{-.40}\log n\right)}.
 \tag{B11}
```

En efecto, para cada bloque de coeficientes $`c^{(j)}`$ la comparación de $`D`$ con la constante usada en (B9) da

```math
 E[D|W_j|^2]
 \ll \|c^{(j)}\|_2^2+n^{-.40}\log n\|c^{(j)}\|_1^2
 \ll(1+L n^{-.40}\log n)\|c^{(j)}\|_2^2 .
```

Sumar, aplicar Cauchy en los bloques en cada entero y luego para la integral con $`G`$. Esto prueba (B11). Las elecciones de bloques y de sus signos pueden ser posteriores incluso al recorte (B8). La partición de partida sí es común. Para $`L\le n^{.40}/\log n`$ pueden retirarse $`o(1/w)`$ bloques cualesquiera en cada sitio. Para un solo bloque elegido por sitio basta $`L=o(n^{.40}/(w\log n))`$.

Así, para toda partición de partida de tamaño $`L\le n^{.40}/\log n`$ una discrepancia fija sigue exigiendo una suma con signo separada de cero sobre los sitios de (B8) tras borrar en cada uno los $`\lfloor c_\eta/w\rfloor`$ bloques de mayor contribución local en módulo, para $`c_\eta\gt 0`$ suficientemente pequeño. El criterio admite cualquier agrupación de las frecuencias, no requiere repartirlas por primo. Se aplica a la onda de defecto que nace en (B3), sin requerir el mismo comportamiento de la proyección inicial de $`U`$.


## 7. Alcance y control

El caso restante en (B7) es una suma de $`GW`$ en un conjunto de medida $`O_\epsilon(w^2)`$, distribuida entre muchas componentes y resistente a las retiradas de (B11). Las condiciones aritméticas anteriores limitan esa suma, pero no la dominan uniformemente por debajo de la tolerancia de D11. En particular, (B10) no proporciona una cubierta a bajo coste para el conjunto (B8). Que el logaritmo tenga segundo momento acotado tampoco da esa cubierta. Por ahora la hipótesis determinista continúa abierta.

[control.py](control.py) usa una escala finita de juguete con $`n=509`$, tres módulos bajos, cinco altos y un producto independiente de $`105`$ puntos que se enumera entero. Varía el valor de $`\beta`$ para que todos los logaritmos sean reales en este ejemplo. Coteja la identidad exacta previa al término de error de (B1), el centrado de (B3), la derivada de (B4) frente a la definición directa y (B5) por cuadratura de Simpson con $`32`$ pasos. Para esta última usa $`k(s)=\psi_1(t)/\psi_1(s)`$ y $`\kappa(s)=\sum_p(\mu_{p,t}v_p-\mu_{p,s}v_p)`$, que se obtienen derivando. La tolerancia numérica es $`4\cdot10^{-11}`$. El modo `--self-test` invierte el signo de $`G`$ en el primer contraste. Es un control de fórmulas, sin formalización Lean.
