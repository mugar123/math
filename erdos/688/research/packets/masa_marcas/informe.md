# B-385 · Séptima sesión sobre las visitas con pocas marcas

**28 de diciembre de 2026, 16:41:58 a 17:11:58 UTC.** [Acuerdo de los cuatro pares](../../pares/masa_marcas.md) · [Sexta sesión](../ciclos_centros/informe.md) · [Estado matemático](../../../docs/STATE.md)

**Decisión unánime.** Cerramos por ahora esta vía de recuentos. La desigualdad (D4) sigue abierta. Demostrarla con una constante positiva uniforme bastaría para bajar de $1/e$ por la [reducción de la tercera sesión](../compatibilidad_listas/d/informe.md). Los resultados de hoy permiten localizar dónde tendría que aparecer esa constante, sin demostrar que exista. La cota general sigue en $1/e$. El manuscrito queda sin cambios.

## Qué había que demostrar

Para $n=5^j$ grande usamos los primos
$$
 P=(n^{.368},n^{.369}],\qquad T=(n^{.490},n^{.493}],\qquad S=(n^{.4975},2n^{.4975}].
$$
Sus sumas de recíprocos son $a,b,\sigma$, con $\sigma\asymp1/\log n$. Se elige una clase por primo de $P$ y una por primo de $S$. Llamamos $Z$ a esta última elección y $d(x),s(x)$ al número de aciertos de cada familia en el entero $x$. El sitio $x$ aporta $d(x)s(x)$ visitas, de un total $V\sim na\sigma$. El coste $M(P)$ suma sobre $q\in T$ el mínimo número de sitios ocupados por $P$ en una clase módulo $q$, dividido por $n$.

La lista $L_q$ recoge las clases donde la suma de $d1_{d\le3}$ es a lo sumo $.05na/q$. La marca $m(x)$ suma $1/|L_q|$ por cada lista que contiene el residuo de $x$. Para $M(P)$ suficientemente pequeño queríamos que una fracción fija de las visitas tuviera $m\le K$ para algún $K$ fijo, cualquiera que fuera $Z$. Esto equivale a separar uniformemente de cero
$$
 \mathcal D_n(P)=M(P)+\min_Z F(Z),\qquad
 F(Z)=\frac{1}{na\sigma}\sum_{x\le n}\frac{d(x)s(x)}{1+m(x)}. \tag{D4}
$$
En efecto, la parte con $m>K$ aporta a $F$ como máximo $(1+o(1))/(1+K)$, y en el resto cada visita cuenta con peso al menos $1/(1+K)$.

## Qué cambia después de la sesión

1. **Dónde buscar la contribución.** [D, (D6)–(D8)](d/informe.md) obtiene un parámetro $\rho\ll M+n^{-.014}$ a partir de los costes de las clases listadas. Para todo $H\ge1$ se prueba
$$
 0\le F(Z)-\frac1{na\sigma}\sum_{s(x)=1,\ d(x)\le H}\frac{d(x)}{1+m(x)}
 \ll \frac{\rho}{H\sigma}+H\sigma.
$$
Si $M\to0$, elegir $H=\max(1,\sqrt\rho/\sigma)=o(\log n)$ hace desaparecer el error. La contribución al **déficit ponderado** queda localizada en los sitios de una sola fila de $S$ y grado bajo de $P$. La cantidad de visitas descartadas podría seguir siendo grande.

2. **Cuándo se pueden quitar los pesos.** Si $M\to0$ y $\rho=O(\sigma)$, el déficit tiende a cero exactamente cuando tiende a cero
$$
 R_S(P)=\frac1{na\sigma}\sum_{r\in S}\min_z
                 \sum_{x\equiv z\bmod r}1_{d(x)>0}.
$$
Bajo la hipótesis más fuerte $M=O(\sigma)$, el [corolario (D9)](d/traslado.md) permite incluso sustituir $P$ por las clases minimizadoras de $T$ y $a$ por $b$ en ese criterio de convergencia. Basta contar ocupación. Desconocemos una cota positiva incluso en este régimen. La hipótesis de tasa no se deduce de $M\to0$.

3. **Qué imponen las listas originales.** [A](a/informe.md) compara las alternativas de cada lista con perfiles obtenidos de los minimizadores de $T$ omitiendo el primo de la consulta. Bajo un supuesto fallo y $M=O(1/\sqrt{\log n})$, las marcas reconstruidas también tendrían que divergir en probabilidad sobre las visitas minimizadoras. La [variante ponderada](a/ponderacion.md) aprovecha los pesos auxiliares de D. El control de contactos entre listas tiene un error absoluto que puede superar la escala de $\sigma$.

4. **Reutilización entre filas.** [B](b/informe.md) estudia dos columnas que coinciden en la llegada y se vuelven a usar juntas. Bajo un supuesto fallo, una selección limitada de direcciones pierde al menos un tercio de la masa en el experimento de registro definido allí. Esa fracción pertenece al experimento auxiliar. No se ha demostrado que pocas direcciones tengan que abarcar una fracción fija de las visitas originales.

5. **Por qué importan los pasos aritméticos.** [C](c/informe.md) supone que hay elecciones auténticas de $P$ con $M\to0$. Mantiene $P,T$, las listas y cada marca, pero cambia las particiones de $S$. Entonces se pueden conservar los tamaños, los recuentos de parejas indicados y la unicidad en ternas de clases distinguidas, con déficit que tiende a cero en cada fila. Las nuevas filas pueden dejar de ser progresiones. Es una obstrucción condicional al método y no un contraejemplo a (D4). La [revisión de B](b/revision_c.md) detecta un sesgo en el relleno estudiado si hay clases alternativas. Falta excluir otros rellenos y tratar las listas de una sola clase.

## Dictámenes y criterio para reabrir

| Par | Contraste | Voto |
|---|---|---|
| A | [Localización de D](a/revision_d.md) y [traslado de la cuenta a T](a/revision_traslado.md) | Cerrar |
| B | [Construcción de C y cruces con las alternativas](b/revision_c.md) | Cerrar |
| C | [Ley de reutilización de B](c/revision_b.md) | Cerrar |
| D | [Perfiles y pesos de A](d/revision_a.md) | Cerrar |

La cuestión concreta que justificaría reabrir la vía es si la separación exacta de los enteros de una misma clase de $S$ obliga a que **todas** sus clases tengan ocupación $\gg n/r$ para primos $r$ de masa recíproca $\gg\sigma$, cuando $M$ es pequeño. Esto daría $R_S(P)\gg1$ y, por el lado inferior de (D8), una cota positiva sin hipótesis de tasa. También serviría una discrepancia aritmética forzosa para todos los repartos de déficit pequeño que incluya las listas unitarias. Ampliar el recuento de ciclos carece de una implicación conocida en cualquiera de esas direcciones.

## Verificación

Se han contrastado los cuatro informes y el corolario adicional. [Lean](d/lean.md) verifica cuatro lemas finitos sobre momentos, pesos y descarte, con [registro de axiomas](d/lean.log). Las estimaciones aritméticas y los pasos asintóticos son pruebas escritas. Desde la raíz del proyecto se reproducen los [seis programas](comprobar.py) con y sin optimización y con ejemplos alterados que deben rechazar. Se incluyen las [salidas](controles.log) y las [huellas de los archivos](archivos.sha256).

~~~sh
python3 -B research/packets/masa_marcas/comprobar.py
sha256sum --quiet -c research/packets/masa_marcas/archivos.sha256
~~~
