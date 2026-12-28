# B · Estabilidad de un empaquetamiento por encima de la raíz

Propuesta de estrategia para Erdős 688. Corte del archivo `5f3266125780619ccc576f71b555bcb7963fa201`. Lectura de los siete balances y de las partes citadas de los originales. Las desigualdades propuestas están pendientes. No he ejecutado el ensayo.

## 1. La pregunta que cambiaría la cota

En $I=[1,n]$ tomo **solo** las altas $H=(\sqrt n,n]\cap\mathbb P$, una clase $a_p$ por primo. Escribo $D_J$ para su número de aciertos con etiquetas en $J$, $W_J=\sum_I(D_J-1)_+$ y $s_J=\sum_{p\in J}1/p$. La unión alcanza $n s_H+o(n)$ tomando todas las clases cero. Interesa la estabilidad del óptimo. Propongo probar, para $S,R$ las franjas de exponentes $(.500001,.500002]$ y $(.500003,.500004]$, que
$$
 \liminf_{n\to\infty}\ \min_{(a_p)_{p\in H}}
 \left(\frac{W_H}{n}
 +\max_{A,B}\sum_{p\in S\cup R:\,Ba_p\equiv A\ (p)}\frac1p\right)>0. \tag{B}
$$
Aquí $(A,B)=1$, $1\le B\le n^{.00002}$ y $|A|\le n^{1.00002}$. Ambos intervalos tienen masa límite positiva. La forma suficiente permite usar todo $H$ para obligar la coincidencia en estas dos franjas. No hay hipótesis de clases bajas, listas, ciclos ni tasa del exceso.

**Enlace a la cobertura.** A observó en el contraste que basta el teorema chino de los restos. Cerca de $1/e$ la cobertura implicaría $W=o(n)$ en la familia completa por capacidad. Tomando $P=(n^{.37},n^{.38}]$ y $L$ las altas explicadas por el centro de (B), se usaría $\sum_I D_P D_L=n s_P s_L+O(n^{.880004})$. El sitio central si existe cuesta $O(n^{.880004})$. Fuera de él caben a lo sumo dos divisores de $L$ en $Bx-A\ne0$, así que el producto de grados cuesta a lo sumo $2W$ en suma. Una masa fija sería contradictoria. Bastaría en realidad una subfamilia de masa fija con grado acotado salvo, por ejemplo, $n^{.11}$ sitios. El objetivo es una mejora estricta en $1/e$ sin valor anunciado para el margen. La gran criba de `concentracion/ronda3/treinta.md` §2, (2), se ocupa además de productos mayores que $n$, innecesarios en este enlace.

**Por qué junto a la raíz.** Para $q>n^{(1+\delta)/2}$ se pueden usar clases de un centro con $|A|+Bn<n^{1+\delta}$ sin cruces salvo en el propio centro. No cabría exigir en una franja alejada alturas muy inferiores a esa ventana. Incluso en todas las altas, $B=n^{o(1)}$ y $|A|\le n^{1+o(1)}$ dejan una frontera de masa $o(1)$. Un centro entero obligatorio sería una mala conjetura. Estos son controles de diseño, sin clasificación de los óptimos.

## 2. Primer contraste con un residuo enteramente libre

La primera prueba propuesta es de propagación. Sea $U\subset S$ el conjunto de primos de una unión de hasta $n^{.001}$ intervalos, con $s_U$ acotada inferiormente, y $a_p=C\pmod p$ en $U$, $0\le C\le n$ entero. Para cada $r\in R$ y cada $a\not\equiv C\pmod r$ pedir
$$
 \sum_{\substack{x\in I\\ x\equiv a\ (r)}}\psi(x/n)1_{D_U(x)>0}
 =\frac nr\left(s_U\int\psi+O_\psi(n^{-.005})\right),                 \tag{P}
$$
con $0\le\psi\le1$ lisa fija de soporte compacto en $(0,1)$ e integral positiva. Se excluiría una masa positiva de altas $r$ que discrepan, aunque cada una escoja su propio residuo. Se cobrarían **sitios**, porque fuera de $C$ dos primos de $U$ no dividen la misma diferencia. Si se permite retirar de $U$ una masa $\varepsilon$, la prueba agregada debería registrar por separado $\varepsilon n+o(n)$ de sitios más $W_R$ al retirar visitas repetidas.

La fuente para probarlo es [Fouvry y Michel, 1998, teorema 1.1, pp. 93–94, (1.1)](https://www.numdam.org/item/ASENS_1998_4_31_1_93_0.pdf), cotejada con [Fouvry, Kowalski y Michel, teorema 1.1, pp. 1–2](https://arxiv.org/abs/1211.6043v3). Con $f(X)=1/X$ y carácter aditivo no trivial módulo el primo $r$, la cota sobre primos $p\le Y<r$ es $\ll_\eta Y(r/Y)^{7/32}r^{-\eta}$ para $\eta<1/32$. El plan es escribir $x=C+pj$ y aplicar Poisson a $j\equiv (a-C)\bar p\pmod r$. En cada bloque $p\asymp Y$, contrastar los modos $0<|h|\le n^{.001}Yr/n$ con $\eta=1/40$ y la fase $e_r(h(a-C)\bar p)$. Verificar que la derivación del factor liso, los extremos y el número total de intervalos dejan el error de (P). Se debe conservar la uniformidad en $r,a,C$.

## 3. Qué justificaría continuar

(P) es una calibración. En `concentracion/ronda3/fracciones.md` §2, (3), ya se separan dos centros enteros distintos con subconjuntos arbitrarios de primos mediante [Bettin y Chandee, teorema 1, p. 2, (1.2)](https://arxiv.org/abs/1502.00769v1). Allí el multiplicador entero es fijo dentro de cada par de grupos. En (P) se deja libre por completo la otra clase y se pide la estimación por fila, a cambio de estructurar $U$. Hay un precedente de inversos por tramos en `research/packets/ofertas_reales/informe.md` §7.2, (20), para la evasión de **bajos** por altos. B-95 y B-96 también necesitan bajos y centros dados. B-209, bloque III, evalúa el óptimo en su dominio sin clasificar a todos los casi extremales.

**Prueba decisiva tras la calibración.** En el caso sin centro de masa fija, buscar un ahorro para la elección simultánea de todas las clases. El objetivo mínimo sería que para $W_S+W_R=o(n)$ y máximo racional de (B) tendente a cero,
$$
 \sum_{r\in R}\#\{x\in I:x\equiv a_r\pmod r,\ D_S(x)>0\}
 \ \ge\ c\,n s_Rs_S,\qquad c>0.                                      \tag{D}
$$
La izquierda está acotada por $W_H$. (D) es más fuerte que (B) al prescindir de las demás altas. Para explorar la transición medir primero qué coste tiene sumar (P) cuando cambian los centros con los intervalos y se conserva la **unión**. El primer umbral sería una cota fija, uniforme en el número de intervalos hasta $n^{.001}$, para una partición de $S$ en intervalos de centros distintos con masa máxima tendente a cero y $R$ libre. No bastaría sumar contactos con multiplicidad. El fallo cuantificable sería que el ahorro o la masa garantizada se divida por el número de centros o requiera una tasa de $W_R/n$. Pararía en ese caso, y también si el único progreso fuese (P). La extracción de un centro espontáneo para residuos sin estructura seguiría abierta aun si se vence el umbral intermedio.

**Comparación con el cierre anterior.** B-379 a B-381 transfieren y reformulan la pérdida en franjas bajo la raíz. B-382 a B-384 explotan pasos y compatibilidades forzadas. B-385 permite imitar las marcas y varios recuentos con una partición alterada. (B) vuelve a una familia donde el producto de dos etiquetas supera la longitud, el coste mínimo de empaquetar ya se conoce a primer orden y se pregunta por la forma de quienes lo consiguen. Un contraejemplo a (B) tendría que hacer $W_H=o(n)$ para **todas** las altas a la vez. Aún no hay una razón demostrada para excluirlo.

Lectura parcial de los originales. SHA-256 de los PDF de 1998 y arXiv consultados, respectivamente, `f26000bcc7fdebd9b6179a72abd0d2d1082e6c422a4e0ecc9c23bfa435d5edb0` y `dab887e22fb0dc6ef1df2ffa10dca3cd68907f94435381d82aee32c1a5d1bbc5`.
