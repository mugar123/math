# B-242 · De dos franjas a los huecos en el supremo fraccionario

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva 36ece321dd9351053026b7526e0c9d205e932b7f y copia e3185e7e8f7abae14e83b37783eaa5243cb3858a en r20/cruce_lean. Versiones 73/11/124. Trabajo en Lean sobre [B-240](../efectivo/informe.md) y el recorte de [B-241](../curvatura/informe.md). Los teoremas nuevos se encuentran en el espacio de nombres Erdos688.Mix.

## 1. Qué se demuestra

Fijado $n>0$, escribo $F$ para el supremo de los cortes que permiten cobertura fraccionaria y $\mathcal P$ para los primos $n^F<p\le n$. En cada primo está permitida una distribución de probabilidad sobre sus residuos y se pide carga total al menos uno en cada posición de $I=[1,n]\cap\mathbb Z$. En cambio, al hablar de **huecos** se elige un único residuo entero por primo. El número de huecos para una elección $a$ en $\mathcal P$ es $g(a)$.

[MixTransfer](../../../MixTransfer.lean) tiene dos conclusiones numéricas. Sean $S,T$ subconjuntos disjuntos de $\mathcal P$, $s=|S|$, $t=|T|$ y $\beta=\sum_{p\in T}1/p$. Supóngase que

* $S$ contiene solo primos con $n^9<p^{25}$ y $p\le 2P$ para un real $P>0$.
* $1/10\le\beta\le1$ y $t^2\le n$.
* Hay un certificado estricto de [Fractional.Certificate](../../../Fractional.lean) para $\mathcal P,I$ y nivel uno, con $w_i\le8/n$ en $I$. Es una probabilidad sobre $I$ para la cual la suma de los pesos máximos de clase, uno por primo, es menor que uno.
* Hay un entero $h$ con $1\le h$, $40Pt\le h\le H\le n$.

El parámetro $P$ sirve para acotar $S$ y se podrá elegir $P=n^F$. No se afirma que cualquier valor funcione. Se obtienen las siguientes implicaciones.

1. **Sin recorte**, quantitative. Si $s^3\ge n$ y $2\cdot 10^{10}H P^3\le n^2$, entonces $g(a)>H$ para toda elección entera $a$. Cuando se verifican las demás hipótesis para $H=n^2/(2\cdot 10^{10}P^3)$ se obtiene la escala $n/P^3$ para la fracción de huecos.
2. **Con recorte**, quantitative_trimmed. Sean $s>0$, $1740800P^2\le n$ y $L\ge n$. Para toda elección $c$ de clases, con $x_i$ su grado en $S$, supóngase
$$
 \sum_{i\in I,\ x_i^2\le4s} x_i(x_i-1)(x_i-2)\le L.
$$
Si $2\cdot10^{10} H P^3 L \le n^2 s^3$, de nuevo $g(a)>H$ para toda $a$. Aquí $L$ es una cota para las ternas ordenadas, distinta del logaritmo natural denotado por la misma letra en B-240 y B-241. La conclusión permite ganar el factor $s^3/L$ siempre que se comprueben las demás restricciones.

Las constantes se eligieron para obtener desigualdades estrictas con demostraciones cortas. En [MixFinite](../../../MixFinite.lean) y [MixTest](../../../MixTest.lean) se puede conservar el tope de precio $b$ como variable y usar directamente las cotas del siguiente apartado. Para $n>1$, el teorema by_size solo exige $b\ge0$ y $|\mathcal P| b\ge1$ en lugar de proporcionar el certificado, gracias a [B-233](../../../DualCut.lean) y [GapFinite.weight_cap](../../../GapFinite.lean).

**Ensayo y falsación.** El punto más delicado era usar una traslación para forzar el cruce entre las franjas sin suponer que la misma traslación respeta tres estimaciones medias distintas. Se escogió una sola por el cruce y se buscaron cotas válidas para cualquier asignación en los demás pasos. El criterio de parada era llegar a los huecos de todos los primos disponibles en el corte, con las pérdidas de traslado y de recorte visibles. Una falsación aritmética que elimina el coste de la diagonal aparece en el §131 del [cuaderno](../../../Erdos688.ipynb).

## 2. Prueba de los criterios

En lo que sigue la esperanza es respecto de los pesos fijos $w_i$. El grado $x$ puede ser el de $S$ o un entero no negativo que lo minore en cada sitio. El grado $y$ de $T$ no se modifica. Sea $z=y\mathbf 1_{x>0}$ y sea $Y$ el exceso medio de $S\cup T$, contando los grados completos. Por disjunción de las familias, $z\le(D_{S\cup T}-1)_+$ y $z^2\le y(y-1)+z$. Por tanto
$$
 (\mathbb E xy)^3\le(\mathbb E x^3)\,\big(\mathbb E[y(y-1)]+Y\big)\,Y.                 \tag{1}
$$
[MixHolder](../../../MixHolder.lean) prueba la parte analítica con Cauchy. Poniendo $J=\mathbb E xz$, $A=\mathbb E x^2\sqrt z$, $C=\mathbb E z\sqrt z$, se tiene $J^2\le AC$, $A^2\le(\mathbb E x^3)J$ y $C^2\le(\mathbb E z^2)(\mathbb E z)$. Si $J>0$ se divide por $J$ y con $J=0$ basta la no negatividad. [MixCharges](../../../MixCharges.lean) realiza la restricción al cruce.

Sea $m=\sum_{p\in S}1/p$. Con un entero $h\ge1$, para todo $\kappa\ge0$ tal que $st\le h(m\beta-\kappa)$, [MixTranslate](../../../MixTranslate.lean) permite escoger un solo $j\in[1,h]$ de modo que $\mathbb E D_S D_T\ge\kappa$ con la elección $a_p+j\bmod p$. Para cada sitio se cuentan las coincidencias en la variable $j$ con [Sync.together_round](../../../OverlapKernel.lean). La suma sobre todos los pares ordenados de primos de $S\times T$ cuesta a lo sumo $st$ de error. Se promedia contra $w$ y se usa que los pesos suman uno.

Para cualquier elección trasladada, tres primos distintos de $S$ coinciden como máximo una vez. Por [MixCubic](../../../MixCubic.lean) y [MixSupport](../../../MixSupport.lean), si $w_i\le b$,
$$
 \mathbb E D_S^3\le4bs^3+8,\qquad
 \mathbb E[y(y-1)]\le b(n\beta^2+t^2)=B_T .
$$
En la primera se usa $x^3\le4x(x-1)(x-2)+8$, incluidos los grados 0, 1 y 2. La segunda descuenta la diagonal antes de aplicar la cota de parejas a posiciones sin pesos. Por el certificado, la carga media de toda la elección trasladada es menor que uno. Su exceso ponderado es estrictamente inferior a la masa de los huecos. Al deshacer el traslado se pierden a lo sumo $h$ posiciones. En particular [MixShift](../../../MixShift.lean) da $Y\le b(h+g(a))$. Así la condición
$$
 (4bs^3+8)(B_T+b(h+H))\,b(h+H)<\kappa^3                               \tag{2}
$$
implica $g(a)>H$, pues de $g(a)\le H$ se deduciría lo opuesto por (1).

Para el recorte, sean $J$ los sitios con $D_S^2>4s$, $Q=\sum_J D_S^2$. Entonces $4s|J|\le Q\le s(s+2|J|)$ por [Energy.energy_bound](../../../Energy.lean), luego $Q\le2s^2$. Por otro lado $\mathbb E y^2\le B_T+1$ por el presupuesto del certificado. [MixLarge](../../../MixLarge.lean) y [MixDiscard](../../../MixDiscard.lean) muestran por Cauchy que la pérdida en el cruce es a lo sumo $\eta$ si $\eta\ge0$ y
$$
 2bs^2(B_T+1)\le\eta^2 .
$$
Para el traslado se pide ahora $st\le h(m\beta-\kappa-\eta)$. Se conserva $\mathbb E xy\ge\kappa$ al anular $D_S$ en $J$. En (2), en vez de $s^3$ se usa $L$ porque solo cuentan las ternas en ese recorte. [MixTrim](../../../MixTrim.lean) y [MixTest](../../../MixTest.lean) comprueban que la hipótesis se aplica a la asignación trasladada, con el umbral exacto $x^2\le4s$ sobre el grado original.

## 3. Cálculo de la escala

[MixScale](../../../MixScale.lean) toma $\kappa=s/(80P)$. La hipótesis $m\ge s/(2P)$ da $m\beta\ge4\kappa$. Como $h\ge40Pt$, el redondeo cuesta a lo sumo $2h\kappa$ antes de dividir por $h$. Queda suficiente masa incluso si $\eta=\kappa$ en la variante recortada. Con $b=8/n$ tenemos $B_T\le16$, por lo que $2bs^2(B_T+1)\le272s^2/n\le\kappa^2$ cuando $n\ge1740800P^2$.

Para $h\le H\le n$, $b(h+H)\le16H/n\le16$. Usamos $L=s^3$ en el primer caso y la cota elegida en el segundo. Por $n\le L$ resulta $4bL+8\le40 L/n$. Así, [MixPower](../../../MixPower.lean) acota el lado izquierdo de (2), con la sustitución correspondiente, por
$$
 20480\, L H/n^2.
$$
La desigualdad $2\cdot10^{10}H P^3 L \le n^2 s^3$ basta porque $20480\cdot80^3=10485760000<2\cdot10^{10}$ y $s>0$. En el caso sin recorte se cancela $s^3$. La positividad de $s$ se deduce entonces de $s^3\ge n>0$.

## 4. Alcance y siguiente paso

Este certificado finito queda separado de la prueba de sus hipótesis cuando $n$ crece. Para obtener la potencia límite de B-240 en el propio corte hay que acotar los precios duales, tomar $P=n^F$, encontrar bastantes primos en $(P,2P]$ y localizar $P$ respecto a $n^{1/e}$ con un factor constante. La franja $T$ puede elegirse con exponentes fijos separados de $1/e$ y de $1/2$. Para bajar el corte hay que contar además los huecos que cubren los primos recién incorporados. El ajuste de la potencia de B-241 exige el control geométrico de ternas. Estos insumos no se dan por supuestos al evaluar lo que se ha verificado en Lean.

## 5. Comprobaciones

* Lean 4.36.0, ejecución serial con avisos tratados como errores, 14 módulos y 37 teoremas públicos. Los módulos de mayor nivel se importan desde [MixTransfer](../../../MixTransfer.lean). La [lista de huellas](../../statement_checks/lectura28/fuentes.sha256) registra los ficheros que dan las definiciones y las declaraciones. El [extractor](../../statement_checks/lectura28/extraer.py) comprueba las firmas sin las pruebas y las [premisas anteriores](../../statement_checks/lectura28/premisas.txt).
* En las compilaciones de desarrollo hizo falta dar explícitamente la no negatividad de $H$ en las dos pruebas de monotonía y eliminar llamadas innecesarias a tácticas en las igualdades de escala. No se cambiaron conclusiones. En la repetición final los controles individuales de axiomas solo usan subconjuntos de propext, Classical.choice y Quot.sound.
* El [cuaderno](../../../Erdos688.ipynb) contrasta (1) con las 15.015 elecciones de su ejemplo. Omitir el sumando $Y$ del paréntesis produce 11.550 fallos. Para el recorte, los grados con $x^2=4s$ permanecen y los grados $0,1,2$ pagan cero ternas. No se identifica cobertura en el propio supremo con cobertura bajo el supremo.
* Comprobaciones adicionales del autor en la copia asignada con Python 3 y Git.

~~~sh
python3 research/statement_checks/lectura28/extraer.py
sed 's|  tipos.txt$|  research/statement_checks/lectura28/tipos.txt|' research/statement_checks/lectura28/fuentes.sha256 | sha256sum --check
sed 's|  premisas.txt$|  research/statement_checks/lectura28/premisas.txt|' research/statement_checks/lectura28/premisas.sha256 | sha256sum --check
git diff --check
python3 tools/check_public.py
~~~

El orquestador incorpora por separado la revisión independiente de los tipos y la auditoría común de la ronda.
