# B-54 · Ciclos de longitud constante con etiquetas disjuntas y colores distintos

Autor: trabajador Opus 5.6 (Orca, tarea task_cc4c29a7de26), 2026-12-26.
Estado: **prueba escrita y autocontenida del lema de grafos** (resultado positivo). Este informe no contiene nada en Lean. La revisión entre familias de modelos sigue pendiente. Para el problema de Erdős #688 no cambia nada mientras falte la hipótesis de densidad (§6).

## 0. Notación (se distinguen pares, símbolos y colores)

* $G$ es un grafo simple finito con $N$ vértices, $e(G)$ aristas y grado medio $\bar d=2e(G)/N$.
* **Par** o etiqueta: $L(v)$ es un conjunto de a lo sumo dos **símbolos** $\sigma$. Que dos pares sean disjuntos significa que no comparten ningún símbolo.
* **Color**: $c:E(G)\to\mathcal C$ es una coloración propia de aristas.
* Hipótesis (H): en cada vecindad cerrada $N[v]$ los pares son mutuamente disjuntos. La prueba usa solo la parte más débil **(H')**: *los vecinos de cada vértice tienen pares mutuamente disjuntos*. Equivalentemente, para cada vértice $y$ y cada símbolo $\sigma$, como mucho un vecino de $y$ contiene $\sigma$.
* Un ciclo es **bueno** si es simple, los pares de sus vértices son mutuamente disjuntos y los colores de sus aristas son todos distintos.

## 1. Enunciados

**Teorema A (forma explícita).** Sea $L_2=\lfloor\log_2N\rfloor+1$ y sea $J\ge1$ un entero. Supongamos que $G$ cumple (H') y que $c$ es propia. Si
$$\bar d\;\ge\;2^{4J+18}\,L_2^{4}\,N^{2/J},$$
entonces $G$ contiene un ciclo bueno de longitud $2k$ con $k\in\{3,7,15,\dots,2^{J+1}-1\}$. En particular su longitud es como máximo $2^{J+2}-2$.

**Corolario B (lo que se pidió).** Fijemos $\eta>0$ y tomemos $J=\lceil4/\eta\rceil$. Hay un $N_0(\eta)$ tal que todo $G$ con $N\ge N_0$, grado medio $\bar d\ge N^{\eta}$, la condición (H) o (H') y una coloración propia contiene un ciclo bueno de longitud
$$\le f(\eta):=2^{\lceil4/\eta\rceil+2}.$$
Basta $N^{\eta/2}\ge2^{4J+18}L_2^4$, porque $N^{2/J}\le N^{\eta/2}$. No se presupone ninguna regularidad.

**Corolario C (robustez frente al borrado).** Las hipótesis son hereditarias para subgrafos. Si se borra un conjunto arbitrario $F$ de aristas, el grado medio pasa a ser $\bar d-2|F|/N$. Por tanto la conclusión del Teorema A se conserva para **cualquier** $F$ con
$$|F|\le \tfrac N2\big(\bar d-2^{4J+18}L_2^4N^{2/J}\big).$$
En el régimen del Corolario B, para todo $\eta'<\eta$ y $N$ grande se puede borrar cualquier conjunto de hasta $e(G)-\tfrac12N^{1+\eta'}$ aristas, es decir, todas salvo una fracción $N^{\eta'-\eta}$. Esto se puede elegir de forma adversaria y la longitud admitida sigue siendo $2^{\lceil4/\eta'\rceil+2}$. Además la prueba da muchos ciclos: en el subgrafo $B$ de §3 hay al menos $\Lambda_B^{2k}/(8k)$ ciclos buenos distintos de longitud $2k$.

**Sobre la dependencia en $\eta$.** No se puede tener una longitud acotada independientemente de $\eta$. Si todos los símbolos y colores son distintos, la conclusión equivale a tener un ciclo de longitud $\le f$. Según el hecho clásico de Erdős, citado y no comprobado aquí, existen grafos de cintura $>g$ con $\gg N^{1+1/(g-1)}$ aristas. Así $f(\eta)\gtrsim 1/\eta$. La cota $2^{O(1/\eta)}$ que doy no es óptima. Sin haberlo comprobado en esta sesión, y por tanto sin usarlo, recuerdo que el método de Janzer para el número de Turán arcoíris de los ciclos pares daría una longitud $O(1/\eta)$.

## 2. Lema principal (espectral)

Sea $H$ un grafo con $n$ vértices y al menos una arista, matriz de adyacencia $A$, valores propios $\lambda_i$, radio espectral $\Lambda=\max|\lambda_i|$ y grado máximo $\Delta$. Supongamos que $H$ cumple (H') y está propiamente coloreado. Escribimos $T_j=\operatorname{tr}A^{2j}$, que es el número de paseos cerrados de longitud $2j$, junto con $S(b)=\sum_i|\lambda_i|^b$ y $\varepsilon=\sqrt\Delta/\Lambda$. Se cumple $\varepsilon\le1$, porque $\Lambda^2\ge\Delta$ por la estrella.

**Lema 1.** Si $\Lambda>2^{2J+5}\sqrt\Delta\,n^{1/J}$, entonces $H$ contiene un ciclo bueno de longitud $2k$ con $k=2^{t+1}-1$ para algún $1\le t\le J$.

*Paseos con conflicto.* Consideramos los paseos cerrados $x_0x_1\cdots x_{2k-1}x_0$, con índices módulo $2k$, y la arista $e_i=x_ix_{i+1}$. Un paseo es *malo* si para algún $i\ne j$ ocurre una de estas cosas: (a) $x_i=x_j$, (b) $L(x_i)\cap L(x_j)\ne\emptyset$, (c) $c(e_i)=c(e_j)$. Un paseo que no es malo tiene $2k\ge6$ vértices distintos, así que es un ciclo bueno. Por rotación, el número de paseos con conflicto en las posiciones $(i,j)$ depende solo de $g=j-i$. Esa misma rotación lleva $g$ en $2k-g$. Por eso basta tratar $1\le g\le k$, y el número de pares de posiciones es $\binom{2k}2$.

*Desacoplo por símbolos y colores.* Sean $P_\sigma=\operatorname{diag}(\mathbf 1[\sigma\in L(v)])$, $E_v=e_ve_v^{\top}$, y $A_\gamma$ la adyacencia de las aristas de color $\gamma$. Esta última es un emparejamiento. Entonces
$$D^{\rm lab}_g\le\sum_\sigma\operatorname{tr}(P_\sigma A^gP_\sigma A^{2k-g}),\quad D^{\rm eq}_g=\sum_v\operatorname{tr}(E_vA^gE_vA^{2k-g}),\quad D^{\rm col}_g=\sum_\gamma\operatorname{tr}(A_\gamma A^{g-1}A_\gamma A^{2k-g-1}).$$

*Cotas de norma.* Sea $M=\sum_\sigma P_\sigma A^gP_\sigma$. Para vectores unitarios $f,h$,
$$f^{\top}Mh=\sum_\sigma (P_\sigma f)^{\top}A^{g-1}(AP_\sigma h)\le\Lambda^{g-1}\Big(\sum_\sigma\|P_\sigma f\|^2\Big)^{1/2}\Big(\sum_\sigma\|AP_\sigma h\|^2\Big)^{1/2}.$$
El primer factor vale $\sum_v|L(v)|f_v^2\le2$. Por (H'), en $(AP_\sigma h)_y=\sum_{z\in N(y),\,\sigma\in L(z)}h_z$ hay **a lo sumo un sumando**. Su cuadrado es entonces $\sum_{z}h_z^2[\dots]$, y al sumar sobre $\sigma$ e $y$ queda $\sum_z|L(z)|\deg(z)h_z^2\le2\Delta$. Por tanto $\|M\|\le2\sqrt\Delta\,\Lambda^{g-1}$. Igualmente $\|\sum_vE_vA^gE_v\|\le\sqrt\Delta\Lambda^{g-1}$, ya que $A_{yv}$ da un solo término. Para los colores, la coloración propia da $\sum_\gamma\|A_\gamma f\|^2=\sum_z\deg(z)f_z^2\le\Delta$, y de ahí $\|\sum_\gamma A_\gamma A^{g-1}A_\gamma\|\le\Delta\Lambda^{g-1}$.

*Parte espectral.* Si $M$ es simétrica, $\operatorname{tr}(A^bM)=\sum_i\lambda_i^b\varphi_i^{\top}M\varphi_i\le S(b)\|M\|$. Además $S(b)\le\Lambda^{b-2m}T_m$ cuando $b\ge2m$. Tomemos $k=2m+1$ y $g\le k$. En los conflictos de vértices $b=2k-g\ge k>2m$, y en los de colores $b=2k-g-1\ge2m$. Así
$$D^{\rm lab}_g+D^{\rm eq}_g\le3\sqrt\Delta\,\Lambda^{2k-2m-1}T_m,\qquad D^{\rm col}_g\le\Delta\Lambda^{2k-2m-2}T_m,$$
y el número de paseos malos es como mucho $\binom{2k}{2}(3\varepsilon+\varepsilon^2)\Lambda^{2k-2m}T_m\le4k(2k-1)\,\varepsilon\,\Lambda^{2k-2m}T_m$.

*Elección de escala.* Sea $r_j=T_j/\Lambda^{2j}$. Como $T_{j+1}\le\Lambda^2T_j$, la sucesión no crece. Además $r_0=n$ y $r_j\ge1$. Con $m_t=2^{t+1}-1$, que cumple $m_{t+1}=2m_t+1$, el producto $\prod_{t<J}r_{m_t}/r_{m_{t+1}}=r_{m_0}/r_{m_J}$ es como mucho $n$. Por tanto algún $t$ da $r_m/r_k\le n^{1/J}$ con $m=m_t$ y $k=m_{t+1}<2^{J+1}$. Para ese par,
$$\frac{\#\text{malos}}{T_k}\le4k(2k-1)\,\varepsilon\,\frac{r_m}{r_k}<2^{2J+5}\,\varepsilon\,n^{1/J}<1 .$$
Así quedan $T_k-\#\text{malos}>0$ paseos buenos, que son ciclos buenos de longitud $2k$. Cada ciclo da $4k$ paseos, y si la razón es $\le1/2$ hay al menos $T_k/(8k)\ge\Lambda^{2k}/(8k)$ ciclos. $\square$

## 3. Reducción sin regularidad (Lema 2)

Sea $G$ cualquier grafo con $N$ vértices y grado medio $\bar d$. Existe un subgrafo bipartito $B$ con $|V(B)|\le N$, $e(B)\ge e(G)/(4L_2^2)$ y
$$\Lambda_B^2/\Delta_B>\bar d/(256L_2^4).$$

*Prueba.* Se eliminan sucesivamente los vértices de grado $<\bar d/4$. En total se pierden menos de $N\bar d/4=e/2$ aristas y queda $G_1$ con $e_1\ge e/2$ y grado mínimo $\ge\bar d/4$. Clasificamos los vértices por su grado en $G_1$ en clases diádicas $V_i=\{2^i\le\deg<2^{i+1}\}$. Hay como mucho $L_2$ clases y $L_2^2$ pares de clases. Algún par $\{i,j\}$ reúne al menos $e_1/L_2^2$ aristas. Si $i=j$, tomamos un corte máximo, que conserva al menos la mitad. Obtenemos $B$ entre $X\subseteq V_i$ e $Y\subseteq V_j$ con $e_B\ge e_1/(2L_2^2)$. Se cumplen $|V_i|\le2e_1/2^i$ y $\Delta_B<2^{\max(i,j)+1}$. Con el vector de prueba $\mathbf 1_X/\sqrt{|X|}+\mathbf 1_Y/\sqrt{|Y|}$ se obtiene $\Lambda_B\ge e_B/\sqrt{|X||Y|}\ge2^{(i+j)/2}/(4L_2^2)$. De ahí $\Lambda_B^2/\Delta_B>2^{\min(i,j)}/(32L_2^4)$, y además $2^{\min(i,j)}>\bar d/8$. $\square$

*Prueba del Teorema A.* $B$ hereda (H') y la coloración propia. Con $n\le N$, la hipótesis del teorema da $\Lambda_B^2/\Delta_B>2^{4J+10}n^{2/J}$, así que se aplica el Lema 1. $\square$

## 4. Comprobación elemental (`verificar.py`)

`python3 verificar.py` tarda unos 0,4 s y usa unos 21 MB. Sobre instancias aleatorias que cumplen (H) y tienen una coloración voraz propia, con muchos símbolos y colores repetidos, comprueba con enteros exactos lo siguiente:

* las tres cotas de norma;
* las cotas de conteo $D_g$ y la simetría $D_g=D_{2k-g}$;
* $S(b)\le\Lambda^{b-2m}T_m$;
* una enumeración exhaustiva de los paseos cerrados de longitud 6, contrastada con la traza y con la cota de malos, junto con una comprobación independiente del ciclo hallado;
* la reducción del Lema 2 en grafos irregulares formados por una estrella, un núcleo denso y ruido;
* el umbral explícito del Corolario B.

Si todo se cumple imprime `CONTROL_OK` y termina con código 0. `python3 verificar.py --self-test` construye $K_{16,16}$ con un símbolo común en todo un lado y todas las aristas del mismo color, lo que viola (H') y la propiedad de la coloración. En ese caso se rompen las cotas de norma, por ejemplo $272>128$ para los símbolos con $g=2$ y $256>16$ para los colores con $g=1$. Se imprimen líneas `VIOLATION:` y el código de salida es 10. El script no usa `assert`. En instancias tan pequeñas la cota de paseos malos no es efectiva, porque supera $T_k$. El script comprueba las desigualdades, pero no reproduce el régimen asintótico.

## 5. Limitaciones

1. El umbral es explícito pero astronómico. Para $\eta=1/2$ hacen falta $J=8$, longitud $\le1024$ y $\log_2N\gtrsim337$. Para $\eta=1/4$, longitud $\le2^{18}$ y $\log_2N\gtrsim978$. Es un resultado cualitativo.
2. La longitud es $2^{O(1/\eta)}$ y no $O(1/\eta)$. Si el grado medio es solo polilogarítmico, el método da longitudes peores que el $\log n$ de `concentracion/ronda7/nucleo.md`. Con grado medio constante no da nada, y no puede dar una longitud constante porque la cintura puede ser $\asymp\log N$.
3. La longitud no está fijada: es $2k$ con $k$ en una lista finita de valores $2^{t+1}-1$. El ciclo hallado es par.
4. Pares con más de dos símbolos: con $|L(v)|\le t$ el factor 2 pasa a ser $t$, y basta multiplicar el umbral por $t^2$. No se usa el carácter primo de los símbolos ni ninguna aritmética.

## 6. Aplicación a Erdős #688 y lo que falta

* Según `GridCycle.lean`, en el grafo de contactos los vértices son parejas de primos (pares de símbolos) y las aristas son contactos, con color igual a la posición del contacto. La condición `∀ e d r x y, d ≠ r → Contact … x e d → Contact … y e r → x ≠ y` de `Cyclic` es exactamente una coloración propia. La condición sobre los pares de una vecindad corresponde a la unicidad de la intersección (`GridShape.common`) más `Compatible`. La correspondencia exacta de (H') con esas definiciones **no está comprobada en Lean**.
* **Falta la densidad.** `Cyclic` solo da $9n\le2\cdot10^6\,e$ y $4\cdot10^6|V|\le n$, es decir, un grado medio $\ge36$ constante. No da $N^\eta$. El Teorema A **no se aplica** a `GridCycle` sin una entrada nueva de densidad, que tendría que venir de un subgrafo con $\bar d\ge N^{\eta}$, por ejemplo restringiendo la mezcla (pool) a una ventana de escalas.
* Faltaría también excluir aritméticamente el patrón: un ciclo bueno de longitud $2k\le f(\eta)$ con contactos en progresiones da una identidad lineal de longitud acotada entre productos $pq$ de primos todos distintos, que habría que mostrar imposible.

## 7. Separación pedida en AGENTS.md

* **Auditoría del proyecto:** no se tocó ningún archivo compartido, ni Kanvas, ni Lean, ni Git. Solo se crearon `research/packets/corto/informe.md` y `research/packets/corto/verificar.py`.
* **lean_gate:** no se ejecutó. No hay enunciado en Lean y nada de esto está verificado en Lean.
* **Revisión entre familias:** no se hizo. Se recomienda una lectura ciega de §2 y §3.
* **Estado del problema original:** sin cambios. El resultado es condicional a una hipótesis de densidad polinómica que hoy no está disponible.
