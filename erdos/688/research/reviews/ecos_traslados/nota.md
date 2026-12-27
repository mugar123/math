# Nota independiente · El coste de mantener plana la diagonal

Codex, `lectura_ecos`, 26 de diciembre de 2026. Ampliación propia del [ensayo final de B-211](../../packets/ecos_traslados/informe.md), pendiente de otra revisión. Queda fuera del dictamen.

**Resultado.** En el modelo de §7, conservar la precisión de (22) para cada etiqueta consigo misma impide llegar al $4/n^2$ de §8 para todas las parejas distintas. Alguna pareja distinta tiene raíz del error cuadrático medio en traslaciones de al menos $(1-o(1))q^{5/2}$ **sitios**. La prueba funciona para cualquier colocación de las filas y no usa (23). La obstrucción desaparece de este argumento si se dejan libres las autocorrelaciones individuales.

## Una desigualdad finita

En un ciclo de $n>1$ sitios tomo $r\ge2$ indicadores $X_e$, cada uno de $L$ sitios. Pongo
$$
 b=L^2/n,\qquad A=L-b,\qquad
 C_{ef}(h)=\sum_x X_e(x)X_f(x+h)-b,\qquad
 H^2=\max_e\frac1{n-1}\sum_{h\ne0}C_{ee}(h)^2 .
$$
Cada $C_{ef}$ tiene media nula. Con $E_h$ media sobre los $n$ desplazamientos, afirmo
$$
 \frac1{r(r-1)}\sum_{e\ne f} E_h C_{ef}(h)^2
 \ \ge\ \frac{A^2}{n-1}-\frac{H^2}{r-1}. \tag{N}
$$
En efecto, para cada par, $E_h C_{ef}(h)^2=E_h C_{ee}(h)C_{ff}(h)$. Al desarrollar sin centrar, una cuádrupla con $y-x=y'-x'$ se cuenta también por $x'-x=y'-y$ y en ambos lados se resta $b^2$. De ahí
$$
 \sum_{e,f}E_h C_{ef}(h)^2
 =E_h\left(\sum_e C_{ee}(h)\right)^2
 \ge \frac{r^2 A^2}{n-1}.
$$
La última función dentro del cuadrado vale $rA$ en cero y suma $-rA$ en los demás sitios. Aplico Cauchy en esos $n-1$ sitios. Resto a lo sumo $r(A^2+(n-1)H^2)/n$ por las diagonales y divido por $r(r-1)$. Suprimir $A^2/(n(n-1)(r-1))$ y mayorar $(n-1)/n$ por uno en el término restado da (N).

## Consecuencias para §7

Tomo $n=q^{19}$, $L=q^{12}$, $b=q^5$ y $r=\lfloor s_0 q\rfloor q^6$ con $0<s_0<1$ fijo. La última línea de (22) con $e=f$ implica $H=O(q^3)$. Así
$$
 \frac{A^2}{n-1}=\frac{(q^{12}-q^5)^2}{q^{19}-1}
 =(1-o(1))q^5,\qquad \frac{H^2}{r-1}=O(q^{-1}).
$$
Por (N) alguna pareja distinta tiene $E_h C_{ef}(h)^2\ge(1-o(1))q^5$. En cero vale $C_{ef}(0)=0$ por las cuotas de §7.1, así que también se cumple promediando sobre los no nulos. Con Fourier normalizado,
$$
 \sum_{k\ne0}|\widehat X_e(k)|^2|\widehat X_f(k)|^2
 =\frac{E_h C_{ef}(h)^2}{n^2}.
$$
La incompatibilidad alcanza el tope de energía $4/n^2$ sin suponer un error puntual de dos sitios.

Más precisamente, si todas las parejas distintas respetasen ese tope, al aplicar (N) solo al subconjunto de etiquetas de raíz cuadrática diagonal $\le C q^3$ fuera del cero, su cardinal sería
$$
 \le 1+\frac{C^2 q^6}{A^2/(n-1)-4}=O_C(q).
$$
El denominador es positivo para $q$ grande. En particular no bastaría con permitir unas pocas filas excepcionales.

**Precisión alcanzable en la otra dirección.** En §7.5 de la construcción puede usarse $t=D q^{5/2}\sqrt{\log q}$ en vez de $q^3$ para la desviación condicional final. El error previo $O(q^{1/2}\log q+\log^4 q)$ es $o(t)$. La media condicionada en el suceso bueno es $\le C_0 q^5$ con $C_0$ fijo por §7.3. Para $q$ suficientemente grande en función de $D$, la cota hipergeométrica da probabilidad $\le2q^{-D^2/(4(C_0+1))}$ por parte. Hay a lo sumo $O(q^{38+14})$ consultas de mapa y pareja y a lo sumo 48 partes por consulta. Tomando $D$ fijo con $D^2>216(C_0+1)$ basta sumar. Los términos de lazo y la diferencia entre la referencia y $q^5$ cuestan $O(1)$. Esto permite simultáneamente $O(q^{5/2}\sqrt{\log q})$ sitios en todas las parejas de (22), conservando el resto de §7. La barrera de (N) para el máximo individual dista de esa precisión a lo sumo el factor logarítmico indicado.

**Frontera.** En las filas primas, los saltos múltiplos de $p$ conservan muchos puntos de su propia fila, de modo que no se dispone de una diagonal plana de este tipo. La nota no impide un modelo con autocorrelaciones grandes en algunos saltos. El siguiente ensayo es permitir esas diagonales y exigir el tope de §8 exclusivamente para etiquetas distintas, manteniendo (23) y los controles agregados. En [control.py](control.py), `energy` comprueba el doble conteo y (N) en los prefijos de la lista de los 84 subconjuntos de tamaño tres del ciclo de nueve sitios. El argumento asintótico es escrito.
