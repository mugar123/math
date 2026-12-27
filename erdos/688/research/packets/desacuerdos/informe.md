# B-83 · Qué mezclas de dos coberturas admiten una extensión

Codex-desacuerdos, 26 de diciembre de 2026. Argumento escrito para revisión.

Sean F y G dos coberturas del encargo, con $o(n)$ huecos cada una. En los primos mayores que $\sqrt n$ donde difieren, de masa recíproca $b$, se elige entre sus dos residuos. Se mantienen los demás residuos altos. **Todos los primos bajos se pueden reajustar libremente después de ver la mezcla**, incluso con residuos ajenos a F y G.

* Si los bits de elección son equilibrados e independientes por parejas, el número medio mínimo de huecos dividido por $n$ es al menos $(2\log 2-1)b/16-o(1)$. Con bits independientes y $\liminf b>0$, salvo una fracción $\exp(-\Omega(b\sqrt n))$ de las mezclas, queda al menos $(2\log 2-1)bn/32$ sin cubrir. La misma conclusión se aplica a los extremos F y su traslación por cualquier $0<|h|=o(n)$.
* Si $\limsup b<(1-\log 2)\log 2$, hay un criterio en ambos sentidos para una mezcla y su complementaria. Admiten extensiones con $o(n)$ huecos si y solo si el corte mínimo de un grafo de los dos extremos con los bits altos prescritos pesa $o(1)$. En tal caso bastan mezclas complementarias también abajo. El grafo conserva las etiquetas de los primos, con un único bit en todas las posiciones de cada primo.

No deduzco que las traslaciones obliguen a extender esas mezclas. La obstrucción afecta a familias de asignaciones y deja abierta la existencia de una cobertura.

## 1. Parámetros y grafo dirigido

En $[1,n]$ tomo como medida el cardinal dividido por $n$. Una fila es la clase de un primo restringida al intervalo. Sean $L$ los primos permitidos hasta $\sqrt n$, $t=\sum_{p\in L}1/p$, $d=|L|/n$ y
$$
 R=|L|^2/n+\sum_{p\in L}1/p^2.
$$
Usaré $0<t<1$. Por las estimaciones clásicas de Mertens para primos y $\pi(x)=O(x/\log x)$, $t\to1-\log 2$, $d+R=o(1)$ y la masa de todos los primos es $1+o(1)$. En una asignación J, $D_J$ cuenta incidencias, $e_J=\mathbb E_x|D_J-1|$. Este error es el doble de la proporción de huecos más $\mathbb E_xD_J-1$, último término $o(1)$ uniforme por el error de una unidad por primo.

Sea $B$ el conjunto de primos altos cambiados. Escribo $m_q$ para la medida de la fila de G de $q\in B$, $b_G=\sum_B m_q=b+o(1)$. Para $S\subset B$, H usa G en S y F en el resto alto. Pongo $s=\sum_S m_q$ y $E=2e_F+e_G+e_H$. Un sitio limpio tiene exactamente una etiqueta en F y otra en G. Su complemento mide a lo sumo $e_F+e_G$.

Se forma un grafo dirigido sobre B y un vértice fijo $*$ exterior a S. Para cada sitio limpio x con etiqueta de G igual a $q\in B$ se reparte peso $1/n$ desde q.

1. Si la etiqueta de F es alta r, se apunta a r. Necesariamente $r\in B$ y $r\ne q$, por unicidad en G y por incompatibilidad de los dos residuos del mismo primo.
2. Si es baja p, se toma y uniforme en **toda** la fila de F de p. Se apunta a la etiqueta de G de y cuando y es limpio y esa etiqueta pertenece a B. En otro caso se apunta a $*$. Se usan los pesos exactos de esta distribución.

Se borran los lazos. Denoto por W la masa restante y por $C(S)$ el peso de S hacia su exterior. Con B vacío se toman los máximos vacíos como cero. Vale
$$
 W\ge (1-\delta)b_G-e_F-2e_G,\qquad
 \delta=\max_{p\in L,q\in B}\frac{\lfloor n/(pq)\rfloor+1}{\lfloor n/p\rfloor}=o(1). \tag{1}
$$
En sitios sucios se pierden a lo sumo su medida más el exceso de G. Por CRT una fila de q intersecta la fila de p en a lo sumo $n/(pq)+1$ puntos, lo que acota los lazos. Aquí $p\le\sqrt n<q$, luego $\delta=O(n^{-1/2})$. Esta es la parte donde se conserva el paso modular incluso al mezclar etiquetas de tamaños muy distintos.

## 2. Cota de corte para toda extensión

Sean A los primos bajos donde H difiere de F, $a=\sum_A1/p$. Sea $X(F,H)$ la medida de la intersección de las dos uniones restringidas a A. Las parejas del mismo primo no contribuyen y CRT da $X(F,H)\le a^2+R$. Para cada p bajo sean $u_p$ la medida de su fila de F y $z_p$ la fracción de esa fila formada por sitios limpios con etiqueta de G en S. Entonces
$$
 \sum_{p\in A}u_p(1-z_p)\le X(F,H)+E. \tag{2}
$$
En efecto, en un sitio limpio de esa fila sin etiqueta de G en S no puede acertar ningún alto de H. Ningún bajo conservado acierta tampoco. Si H lo cubre contribuye a X. Los sitios limpios restantes cuestan a lo sumo $e_H$. En los sitios sucios se cobra la multiplicidad de F, usando $D_F1_{\rm sucio}\le 2|D_F-1|+|D_G-1|$. Así
$$
 (1-t)a\le s+R+d+E. \tag{3}
$$
Se ha usado $\sum_{p\in A}u_p\ge a-d$, $\sum_{p\in A}u_pz_p\le s$ y $a^2\le ta$.

Las flechas directas que salen de S hacia fuera y las que parten de sitios con etiqueta baja conservada y origen en S cuestan juntas a lo sumo $e_H$, pues H cubre dos veces cada uno de esos sitios. Las filas cambiadas aportan exactamente $\sum_{p\in A}u_p z_p(1-z_p)$. Por $(z-(1-t))^2\ge0$,
$$
 z(1-z)\le t^2z+(1-t)^2(1-z).
$$
Aplicando (2) y luego (3) obtenemos
$$
 C(S)\le e_H+t^2s+(1-t)^2(ta+R+E)
 \le ts+2E+R+d. \tag{4}
$$
Es importante que el destino de cada flecha se calcule antes de escoger H. La desigualdad sirve simultáneamente para todas las extensiones y todos los subconjuntos S.

## 3. Muchas asignaciones y traslaciones

Para cualquier distribución de S, (4) acota una suma ponderada de las probabilidades $\Pr(q\in S,r\notin S)$, con $*\notin S$. En particular con bits justos independientes por parejas, $\mathbb E C\ge W/4$ y $\mathbb E s=b_G/2$. Aplicar (1) y (4) a una extensión óptima para cada S da
$$
 2\mathbb E e_H\ge(1-2t)b_G/4-o(1).
$$
Esto prueba la primera cota de huecos. El resultado incluye familias de tamaño lineal en $|B|$: se pueden tomar como bits los productos escalares sobre $\mathbb F_2$ de un vector uniforme de dimensión $\lceil\log_2(|B|+1)\rceil$ con vectores no nulos distintos. Dos de esos vectores son linealmente independientes.

Con independencia total se aplica la desigualdad de diferencias acotadas a $C-ts$. El peso saliente de q es a lo sumo $m_q$, y el entrante también. Para el segundo, en cada fila baja el peso total repartido a un sitio y es a lo sumo $1/n$, y los destinos directos son sitios distintos de estos. Por tanto cambiar el bit q cuesta a lo sumo $(2+t)m_q$ y la suma de cuadrados de esas cotas es $O(b_G/\sqrt n)$. La media es al menos $(2\log 2-1)b/4-o(1)$. Si $\liminf b>0$, una desviación hacia abajo de $(2\log 2-1)b/16$ tiene probabilidad $\exp(-\Omega(b\sqrt n))$ como máximo. Por (4) y la identidad de huecos resulta la cota anunciada, absorbiendo los errores en el margen.

Trasladar F significa sumar h a cada residuo. Se añaden a lo sumo $|h|$ huecos. Como dos altos distintos tienen producto mayor que n, a lo sumo uno queda fijo para $0<|h|<n$. Así $b\to\log 2$, incluso si h se ha elegido múltiplo de un producto de primos. Esto excluye una familia de mezclas de las dos traslaciones. Una tercera traslación genuina por k con $0<|k|,|k-h|<n$ coincide con alguna de las dos opciones en a lo sumo dos altos. No aporta la familia requerida.

## 4. Desacuerdos pequeños y mezcla complementaria

Uso primero una estimación auxiliar para dos asignaciones J e I, con A, a y X definidos por sus desacuerdos bajos. Si $c=t-a>0$ y $v=a/c$, entonces
$$
 X(J,I)\le 2R+(e_J+e_I)/2+
 2\big((1+v)^2 R+2v(e_J+e_I)\big). \tag{5}
$$
Para comprobarla sean $D,D'$ los grados bajos cambiados, U el grado común bajo y $g(V)=(V-1)_+$. Por CRT y el error de redondeo,
$|\mathbb E D(D-1)-a^2|\le R$ y análogamente para $D',U$ con sus masas. Además $g(D)^2=D(D-1)-g(D)$ y $\mathbb E g(D)\le e_J$. Se tiene
$\langle g(D),g(U)\rangle\ge ac-R-2e_J$, pues de $DU$ basta descontar $1_{D>0}U+g(D)1_{U>0}$, cada término dominado por el exceso de J. Luego
$\|g(D)-v g(U)\|^2\le(1+v)^2R+4v e_J$.
Lo mismo para I. La desigualdad triangular al cuadrado acota $\|g(D)-g(D')\|^2$ por dos veces la suma de ambas cotas. Finalmente
$X\le\mathbb E DD'-\langle g(D),g(D')\rangle$ y $\mathbb E DD'\le a^2+R$, lo que da (5).

Supóngase ahora $\limsup b<(1-\log 2)\log 2$. Para cualquier extensión casi completa H, (3) fuerza $t-a$ separado de cero. Lo mismo al intercambiar F y G o al considerar la extensión K de la mezcla complementaria. Por (5) los cuatro X entre $\{F,G\}$ y $\{H,K\}$ son $o(1)$. Esta coincidencia baja se deduce del tamaño de los cambios altos. En particular, para una sola extensión ya resulta $C(S)=o(1)$ por (2) y $z(1-z)\le1-z$.

Para la equivalencia construyo otro grafo, esta vez sobre **todos** los primos que difieren entre F y G. Cada sitio limpio con dos etiquetas distintas da una arista no dirigida entre ellas de peso $1/n$. Ambas etiquetas cambiaron por unicidad. Sea $M(S)$ el mínimo peso de corte cuando se exige que de los altos cambiados estén dentro exactamente los de S. Se puede calcular como corte mínimo fijando los dos lados altos.

**Suficiencia.** Se usa G dentro del corte y F fuera, y al revés para la otra mezcla. En un sitio limpio cada asignación cubre una vez salvo en las aristas cortadas. En los sucios la suma de errores está acotada por $D_F+D_G+2\le 5(|D_F-1|+|D_G-1|)$. Así se consiguen errores de suma $\le2M(S)+5(e_F+e_G)$.

**Necesidad.** Pongo $T=e_F+e_G+e_H+e_K$. Para cada primo bajo se comparan los multiconjuntos de dos residuos de F,G y de H,K. Sea P la suma de las medidas de las filas que faltan del primero en el segundo, contando multiplicidades. Entonces
$$
 P\le3T+\sum_{J\in\{F,G\},\ I\in\{H,K\}}X(J,I),\qquad M(S)\le e_H+3P. \tag{6}
$$
Las sumas recorren las cuatro parejas aun con asignaciones repetidas. En los sitios donde alguna de las cuatro asignaciones falla en unicidad, se carga a lo sumo $D_F+D_G$, de integral allí $\le3T$. En los restantes, el número de aciertos altos es el mismo a ambos lados por complementariedad. Por tanto también lo es el número de aciertos bajos. Se cancelan las coincidencias exactas y se emparejan los sobrantes de ambos lados. En cada pareja de aciertos distintos los dos primos deben haber cambiado entre J e I, por unicidad. Cada pareja se cobra en su X, a lo sumo una vez por sitio y par de asignaciones.

Para la segunda cota se proyecta H a una mezcla baja de F y G. Se conserva cada opción ya admisible. Si H usa una tercera opción, se elige una de F,G ausente tras cancelar con K. Su coste en medida está en P y la fila retirada mide como máximo el doble que la elegida, pues sus tamaños difieren a lo sumo en uno y son positivos. El error cambia a lo sumo en $3P$. Toda arista cortada da error uno a la mezcla proyectada. Esto prueba (6) y la necesidad. Incluso puede elegirse la mezcla complementaria para K, pues la suficiencia controla ambas a la vez.

La hipótesis pequeña se usa para la necesidad, y no para la suficiencia ni para (4). Un corte de peso pequeño podría existir. El argumento no garantiza expansión del grafo.

## 5. Control exacto

Desde este directorio, ejecutar `python3 -B verificar.py` y `python3 -B -O verificar.py --self-test`. El programa recorre $n=47,49,61,97,121,127,241,509$, tres pares explícitos de extremos por n, los ocho subconjuntos de los altos $23,29,31$ y todos los residuos de los dos bajos $5,7$ (para 47, $3,5$). Se prueban las masas y los cortes, CRT, (3) a (5) y, para extensiones óptimas de cada mezcla y su complementaria, (6) y la construcción por corte mínimo. Las familias pequeñas son instancias modulares de las desigualdades finitas. No simulan el límite. El control negativo exige falsamente que la media del corte alcance el peso total.

No se ejecutaron auditoría del proyecto ni Lean ni revisión entre familias. Este cálculo local no certifica el argumento asintótico ni resuelve las preguntas de Erdős.

En la ejecución local el control normal devolvió código 0 y `CONTROL_OK 6240 extensiones, último peso 3619/207672 corte medio 33/4072 margen de la media 0.003747496051465773`. El negativo devolvió código 10 y `VIOLATION: media del corte 47 7/705 14/705`. El recibo `gate0_receipt.json` de `packet_gate.py run` registra 0,522 segundos con límites de diez segundos y 2 GB.
