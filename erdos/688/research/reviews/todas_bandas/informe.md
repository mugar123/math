# B-220 · Revisión de las clases que reciben todos sus puntos

**Dictamen de Codex, `lectura_resto`, 26 de diciembre de 2026.** Acepto como prueba escrita (1)–(4) de la [nota del orquestador](../../packets/todas_bandas/nota.md) con las precisiones que siguen. El [original de Opus](../../packets/todas_bandas/informe.md) requiere las correcciones de la nota y de los §§2–4 de esta revisión. La interfaz [registra](../../packets/todas_bandas/registro.json) las variantes 5.6, 5.5 y 5. No atribuyo todo el texto a una versión concreta.

Al corte exacto $1/e$ y con $V=o(n/\log n)$, **en cada reparto** al menos $(1-\gamma-o(1))n/\log n$ primos superiores a $\sqrt n$ reciben una clase larga entera, incluso evitando cualquier conjunto de $o(n/\log n)$ posiciones. La cota es inferior al 50 %. La ficha permitía $V=o(n)$ y cortes sin tasa. En esa generalidad la minoración puede ser vacía. Siguen abiertos el margen uniforme y ambas preguntas del #688.

**Ensayo y parada.** Reconstruí las identidades desde los sitios e intenté reforzar la conclusión a clases exclusivas antes del reparto. El caso de siete sitios separa las dos lecturas. Comprobé los extremos del intervalo, la suma parcial, la proporción, la escala y los costes con centros. Limito el dictamen a esos pasos y al contraste con antecedentes.

## 1. Doble recuento y testigos, fórmulas (1)–(3)

Sean $n\ge2$ entero, $I=\{1,\ldots,n\}$, $P$ un conjunto finito de primos distintos y $C_p=I\cap(a_p+p\mathbb Z)$ con una sola elección $0\le a_p<p$ por primo. Pongo $q_p=\lfloor n/p\rfloor$, $r_p=n-pq_p$. Cada bloque completo de $p$ sitios contiene una copia de cada residuo. El bloque final contiene precisamente $1,\ldots,r_p$. Así
$$
 |C_p|=q_p+\eta_p,\qquad \eta_p=1_{\{1\le a_p\le r_p\}}.
$$
La clase cero siempre es corta. Si $p\mid n$ todas son cortas y todas alcanzan el techo. También se permiten $p>n$ en estas identidades.

Con $D(x)=\sum_p1_{C_p}(x)$, $W=\sum_I(D-1)_+$, $V=\#\{D=0\}$, $B_P=n-\sum q_p$, $N=\sum\eta_p$, $s_P=\sum 1/p$ y $\Phi=N-\sum r_p/p$, sumo $D=1_{D>0}+(D-1)_+$. Resulta
$$
 n-V+W=n-B_P+N=n s_P+\Phi .
$$
Esto prueba (1) con ambos signos. Para $P$ no vacío, multiplicar $s_P$ por $\prod_{p\in P}p$ y reducir módulo cualquier primo del conjunto deja exactamente un sumando no nulo. Es imposible $s_P=1$, aun moviendo el extremo inferior.

Cada reparto de todos los puntos cubiertos entre primos incidentes da fibras disjuntas $E_p\subseteq C_p$. Sea $F=\{p:|E_p|=q_p+1\}$. Separando las partes positivas, que valen uno, de las negativas,
$$
 B_P-V=\sum_p(|E_p|-q_p)=|F|-\sum_p(q_p-|E_p|)_+ .
$$
Es (2). Para $p\in F$ necesariamente $E_p=C_p$ y $\eta_p=1$. Para $Z\subseteq I$, la aplicación que envía cada una de estas clases que toca $Z$ al menor punto de su intersección con $Z$ es inyectiva por disjunción. La «suma de las clases» de la nota cuenta primos, sin sumar longitudes. Descartar además los de $A=P\setminus T$, donde $T=\{p\in P:p>\sqrt n\}$, da
$$
 \#\{p\in F\cap T:C_p\cap Z=\varnothing\}
 \ge B_P-V-|Z|-|A|.
$$
En (3) se permiten todos los repartos y todos los $Z$, incluso elegidos al final. Los primos que cumplen pueden cambiar al cambiar el reparto.

**Falsación.** En $n=7$, $P=\{3,5\}$, $a_3=a_5=1$, las clases son $\{1,4,7\}$ y $\{1,6\}$. Para $Z=\varnothing$ se exige $4-3=1$ clase. Si el 1 va al 3, la primera queda completa. Si va al 5, lo queda la segunda. Ninguna era exclusiva.

Para una subfamilia $S$ uso $U_S=\{D_S>0\}$ y $W_S=\sum_I(D_S-1)_+$. Sumar grados y restar cardinales da
$$
 W=W_A+W_T+|U_A\cap U_T|,\qquad
 W-W_A-M=\sum_{x\notin U_A}(D_T(x)-1)_+\ge0,
 \quad M=\sum_{x\in U_A}D_T(x).
$$
Son sumas como en [B-210 §1](../../packets/primera_lean/informe.md) y [FirstSite](../../../FirstSite.lean). [B-196 §1](../../packets/choque_entre_bandas/informe.md) divide por $n$. Si $n=5$, $P=\{2,3,5\}$ y cada clase pasa por 1, se tiene $M=2$ y $|U_A\cap U_T|=1$.

## 2. Reconstrucción de (4)

Tomo $\xi\in\mathbb R$ fijo, $L=\log n$, $Q=n/L$, $y=e^\xi n^{1/e}$ y **todos** los primos $y<p\le n$. Una precisión a la línea 29 de la nota es que [B-106 §1](../../packets/perfil/informe.md) y [B-109](../../packets/huecosaltos/informe.md) usan el mismo $\xi$, pues $n^{1/e+\xi/L}=e^\xi n^{1/e}$. La escritura del corte cambia.

Como entrada externa basta el teorema clásico de los números primos en la forma $\pi(t)=\operatorname{Li}(t)+O(t/\log^3 t)$ usada en B-109 §2, consecuencia del resto clásico de Charles Jean de la Vallée Poussin. Para $1/t$ los términos de borde del error en suma parcial cuestan $O_\xi(L^{-3})$ y la integral cuesta $O(\int_y^n dt/(t\log^3 t))=O_\xi(L^{-2})$. Por ello
$$
 s_P=\log(L/\log y)+O_\xi(L^{-2})
 =1-e\xi/L+O_\xi(L^{-2}).
$$
Un error elemental $O(1/L)$ no da el coeficiente. Tampoco asegura que el error real tenga ese orden.

Para los restos doy un control global del error. Pongo $K=\lfloor L\rfloor$, con $n/(K+1)>y$ eventualmente. En cada intervalo $(n/(k+1),n/k]$, $1\le k\le K$, la función $n/t-k$ está entre cero y uno y su variación es uno. En suma parcial el error por bloque es a lo sumo tres veces el supremo de $|\pi-\operatorname{Li}|$ en el intervalo cerrado, $O(n/L^3)$ uniformemente. Se usa el valor lateral del polinomio en $1/t$ en el extremo excluido. El total es $O(Q/L)$. La cola de primos $p\le n/(K+1)$ cuesta a lo sumo $\pi(n/(K+1))=O(Q/L)$. Sustituir $u=n/t$ da
$$
 \sum_{p\in P}\{n/p\}
 =Q\int_1^{K+1}\frac{\{u\}}{u^2(1-\log u/L)}\,du+O(Q/L)
 =Q\int_1^\infty\frac{\{u\}}{u^2}\,du+O(Q/L).
$$
La sustitución del factor por uno cuesta a lo sumo $(2Q/L)\int_1^\infty u^{-2}\log u\,du=2Q/L$ para $n$ grande, y la extensión cuesta $\le Q/(K+1)$. Así se cubre también $k=1$, donde el error relativo $O(\log k/L)$ del original sería cero. La integral hasta $K+1$ sin el factor es
$$
 \sum_{k=1}^K\left(\log(1+1/k)-1/(k+1)\right)
 =\log(K+1)-H_{K+1}+1\longrightarrow1-\gamma .
$$
Luego $B_P=n(1-s_P)+\sum_P\{n/p\}=(1-\gamma+e\xi)Q+O_\xi(Q/L)$. Escribo $R=\#\{p\in P:p\nmid n\}$. El máximo de $N$ es **exactamente** $R$, que vale $Q+O_\xi(Q/L)$ por el mismo teorema y porque hay $O(\log n)$ divisores primos distintos de $n$. Por (1)
$$
 W-V\le R-B_P=(\gamma-e\xi)Q+O_\xi(Q/L).
$$
Las estimaciones son uniformes en las clases. El máximo de $W-V$ se alcanza eligiendo largo donde se pueda. Esto no establece que se alcance en una cobertura. Para $p>n/2$ el máximo de la contribución a $\Phi$ tiene coeficiente $1/2-(\log 2-1/2)=1-\log 2>\gamma/2$. Es **más de la mitad del máximo del redondeo**, una proporción distinta de la de los primos exigidos en (3).

## 3. Qué falla en el original y qué se conserva

* **§§1–3.** El teorema 1 es correcto. En el teorema 2 se aplican las precisiones anteriores sobre $k=1$, los divisores de $n$ y el corte de la cola, que para $k>K$ es $p\le n/(K+1)$. En el corolario 3 el primer paso inválido es convertir $n(s_P-1)=o(Q)$ en cero. Aun en cobertura solo queda $W=\Phi+O(Q/L)$ en el corte exacto. No se puede borrar el error de $W\le\gamma Q+O(Q/L)$ ni deducir orden exacto para $W$. Sí se obtiene $W<0{,}578 Q$ eventualmente y $\#\{D\ge2\}\le W$.
* **§4, prueba finita.** En $n=5$ el corte crítico da $P=\{2,3,5\}$, pues $e>5/2$ y $25<32$. Elija $(a_2,a_3,a_5)=(1,1,2)$. Las clases $\{1,3,5\},\{1,4\},\{2\}$ cubren, $W=1$, $s_P=31/30$, $\Phi=5/6$. Así $W\ne\Phi$ y $N_T=1<5/3=W+\sum_T\{n/p\}$. En general $N_T=\sum_T\{n/p\}+W-V-n(s_P-1)-\Phi_A$ con $\Phi_A$ restringida a $A$. La omisión de los dos últimos términos carece de signo justificado. El ejemplo contradice una lectura exacta, sin decidir una conjetura para tamaños grandes.
* **Centros.** Si todas las clases de $T$ contienen al menos un punto de $Z\subseteq I$, $|Z|=j$, entonces $\sum_Z D_T\ge|T|$ y $W_T\ge |T|-j$. Para un centro y $T$ no vacío hay igualdad en $W_T$, pues dos puntos comunes distintos tendrían diferencia divisible por $pq>n$. Para dos centros puede ser estricta incluso si son indispensables. En $n=17$ use $(3,1,3,1,3)$ módulo $(5,7,11,13,17)$. Los centros $1,3$ bastan y las clases de 7 y 17 son disjuntas. Hay además cruces en 8 y 14, de modo que $W_T=5>3$. El coste total $W$ también incluye la banda inferior y la intersección.
* **Clases cortas y centros mezclados.** En el corte exacto $|A|\le\sqrt n=O(Q/L)$ y $|T|=Q+O(Q/L)$. Si cada clase alta es corta o intersecta $Z$, (3) da $V\ge(1-\gamma)Q-|Z|-O(Q/L)$ **sin hipótesis previa sobre los huecos**. Esto incluye $j\le(1-\gamma-\epsilon)Q$ para $\epsilon>0$ fijo y recupera el teorema 4 para las clases cero con $Z=\varnothing$. En este último caso $W_T=0$ porque dos divisores primos mayores que $\sqrt n$ no caben en un mismo entero de $I$. La densidad exacta es $\sum_T q_p/n$ y tiende a $\log 2$.
* **§§6–7.** Con $\Delta=1+0{,}021651248-\log(25/9)$, los cocientes $\gamma/\Delta$ y $\gamma/(\Delta-4\cdot10^{-10})$ están entre 1233 y 1234 millones y entre 8486 y 8487 millones, respectivamente. Comparan términos principales. Faltan constantes de error y una tasa para la hipótesis de [FirstLimit](../../../FirstLimit.lean), que cuantifica sobre $w<\rho$ fijo. No son umbrales efectivos de [FirstTarget](../../../FirstTarget.lean). La sugerencia final del original pierde el extremo inferior $1\le a_p$ y requiere $\lceil L\rceil$ como cota de longitud cuando $p>n/L$. Por ejemplo $n=12,p=5,a_p=1$ da tres sitios con $12/5<L<3$. Incluso si **todos** los $p>n/2$ perdiesen una unidad por primo, esa sola cuenta daría $(1/2+o(1))Q<\gamma Q$.

## 4. Escala y novedad

[La ronda 5](../../../concentracion/ronda5/capacidad_geometrica.md) ya obtiene $\gamma$ con el perfil constante. [B-109 §§1–2](../../packets/huecosaltos/informe.md) cuenta testigos disjuntos y el exceso de los techos. En efecto, con $c_p=\lceil n/p\rceil$ en el presupuesto completo, $\sum(c_p-|E_p|)=R-B_P+V$. Separar las filas que ganan un punto sobre el suelo reproduce (2). El aporte concreto es registrar la condición (3) para clases largas enteras y centros posteriores, junto al resto $O_\xi(Q/L)$ de (4). No adjudico una novedad global a la constante ni al principio de reparto.

El [§1 de B-211](../../packets/ecos_traslados/informe.md) admite incluso $p=\sqrt n$ con las hipótesis allí indicadas, más allá de las bandas interiores que menciona el §5 del original. Sus correlaciones y las de [B-87](../../packets/adversario/informe.md) emplean recuentos por parejas en rangos controlados. Para $T$ formado por todos los primos superiores a la raíz hasta $n$, sumar un error por pareja puede costar $|T|^2/n\asymp n/L^2$ en medias. Centrar en un sitio de $I$ ya da ese orden para la media de $D_T(D_T-1)$. Aquí bastan los tamaños individuales y la disjunción tras repartir. La cota finita $M+W_A\le W$ persiste. El término $(|T|+r|A|)^2$ de B-210 impide trasladar su control inverso a esa escala sin otro argumento.

Dos pruebas de alcance separan la restricción real de las consecuencias del mero recuento.

1. En el corte exacto, para $V=o(Q)$ y $|Z|=o(Q)$, (3) exige una proporción con límite inferior al menos $1-\gamma=0{,}42278\ldots$ en $T$. Un modelo abstracto con las mismas longitudes alcanza ese umbral sin mayoría. Para $n$ grande, elija $B_P$ primos no divisores de $n$ en $(\sqrt n,n/2]$, disponibles porque son $(1/2+o(1))Q$. Dé a esos primos bloques de $q_p+1$ sitios y al resto bloques de $q_p$, todos disjuntos. Suman $n$. Así $W=V=0$ y ningún primo $>n/2$ recibe dos puntos. Si se dan solo bloques cortos, quedan $V=B_P\sim(1-\gamma)Q=o(n)$ y ninguna clase larga. Estos modelos respetan longitudes y presupuestos, sin realizar los pasos aritméticos. Por tanto no prueban la existencia de tales asignaciones en el #688.
2. Para $c_n\to1/e$ y $V=o(n)$ se mantiene $W=o(n)$ por (1), $s_P=1+o(1)$ y $|\Phi|\le\pi(n)$. Si $c_n=1/e-1/\sqrt L$, la misma suma parcial da $s_P=1+e/\sqrt L+O(1/L)$. Entonces $B_P=-en/\sqrt L+O(Q)$ y (3) es vacía incluso poniendo $V=0$. Al corte exacto, una cota uniforme $W\ge(\gamma+\epsilon)Q$ sí excluiría la cobertura eventualmente, pero no da un margen positivo fijo por unidad de $n$ en [FirstBands](../../../FirstBands.lean). Para un factor fijo $e^\xi$, el mismo argumento exigiría comparar el margen en ese corte con $\gamma-e\xi$. En particular, el mero orden $Q$ de una cota inferior no basta. Extender cualquier elección inferior con todas las clases altas cero conserva los costes calculados exclusivamente entre primos $\le\sqrt n$ y activa la cota de huecos del §3 en el corte exacto. Esto no prueba que exista una sucesión de elecciones de coste inferior pequeño.

**Límite y siguiente paso.** No se ha demostrado una contradicción uniforme ni una mejora de $1/e$. Al integrar conviene conservar de forma explícita $V=o(Q)$ para la proporción y el corte exacto para el coeficiente $1-\gamma$. Ante cualquier aplicación posterior, el primer contraste es sustituir su $V$, corte y conjunto $Z$ en $B_P-V-|Z|-|A|$ y comprobar que la cota siga siendo positiva.

## 5. Fuentes, comprobaciones y reproducción

Base `7dd298c41ed20ca07c1b9785a175c598c7cb688e`, copia `48cbfcd174121379a1c552aa4122f1d08ab2cdc8`, versiones **58/8/96**, lote 82, reserva `4d0c1bf759bc63e1101e6e90b917c7c5fda98a82a98b49b3bfd6608e02bc1f67`. La única diferencia con la base es la reserva. Sin remoto. Al cotejar `main` en `ced98009591a89a02540142f1eea2e732c2b5f28` (**60/8/97**) seguían idénticas la ficha, la reserva, el relevo de producción y las fuentes matemáticas de esta revisión. Conservé la copia asignada.

Leí las instrucciones, el estado, la ficha, sus seis fuentes y la evidencia del productor. Cotejé los nueve ficheros del [manifiesto](../../packets/todas_bandas/informe.sha256) y las doce huellas de antecedentes y evidencia del catálogo. También leí la capacidad de ronda 5 y los informes de B-106 y B-109. Consulta selectiva del diario, mapa, intentos, dictámenes anteriores, B-196 §1 y fuentes de B-210. No se usa la optimalidad de perfiles, la parte aleatoria de B-109 ni la prueba de correlaciones como premisa. Sin compilación Lean ni auditoría global.

Huellas SHA-256 principales en la copia, con rutas desde la raíz.

~~~text
8927bf7341f391dcae6f14451120d45399ea3d65af2cc232f45228bc23436a30  research/packets/todas_bandas/nota.md
fe87a234c12e12cf86b2b95dd6bd184c2f1843e1dd49d00c33ceeed213de0189  research/packets/todas_bandas/informe.md
fa331f923a2acc023bd2ec45a5971426157dd07bb63b12722a44ed2f4cae6d9f  research/packets/todas_bandas/informe.sha256
fca15dd75f8d786b5a04156c8dc229d350ae94aeb20d7b287c64c113506f9f07  research/packets/todas_bandas/verificar.py
d52607dbbde2920162a1e951c3285c85f56e03eb25381d1ad4d03b23e7dd6861  concentracion/ronda5/capacidad_geometrica.md
96d95b2be87923e95e72d2526984f12881b9174a18a6bca80abc20c9cca26421  research/packets/perfil/informe.md
adbc3673bd3da272c289f65946a791a89e31595c9725a8a1c75b640a373a8255  research/packets/huecosaltos/informe.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
b67802f205ab481acf368489c5f13bbb65cc713e617f314b35637170f0175903  FirstSite.lean
c0728eb47d631f65f38c70201e875c4445db51084db95bef8de6a22b5be77981  FirstLimit.lean
1bb26ee1177cd7f73d4d90cad52536936cc2f2d36e3ce1bcdb4974a6b6e46331  FirstBands.lean
5dbe6d201cfcc4be8988ccd3ebb435fa3c54a34bd00774b850643fa932eacb5a  FirstTarget.lean
357f182122eab377af3b9ca0b76b6f44c7cb428502d1ae5c37d2d0c8ef9f78e0  research/reviews/todas_bandas/control.py
~~~

Con Python 3.12.14 y Git 2.56.1, desde la raíz de la copia.

~~~sh
dir=research/reviews/todas_bandas
sha256sum -c research/packets/todas_bandas/informe.sha256
for f in research/packets/todas_bandas/verificar.py "$dir"/control.py
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$dir"/control.py
git diff --check
git diff --no-index --check /dev/null "$dir"/control.py
git diff --no-index --check /dev/null "$dir"/informe.md
python3 tools/check_public.py
~~~

El [control independiente](control.py) recorre para $2\le n\le9$ todos los subconjuntos de primos hasta $n$, todos los residuos, todas las elecciones de dueño por punto y todos los $Z\subseteq I$. Añade los siete residuos de 7 en $n=5$ y los ejemplos indicados. Para los logaritmos usa 120 términos de $-\log(1-z)$ con resto a lo sumo $z^{121}/(121(1-z))$. Para $m=2048$ usa
$$
 \frac1{2(m+1)}<H_m-\log m-\gamma<\frac1{2m}.
$$
En efecto, la diferencia es la suma para $k\ge m$ de $\int_k^{k+1}(k+1-t)/(t(k+1))\,dt$, entre $1/(2(k+1)^2)$ y $1/(2k(k+1))$ por sumando. Se compara la serie inferior con la integral y la superior telescopa. El control da $0{,}577215<\gamma<0{,}577216$. Estas comprobaciones no demuestran los pasos asintóticos.

Ambos programas produjeron las mismas salidas con y sin `-O`, código 0 en ordinario y 10 con `--self-test`. El control propio tardó menos de tres segundos por ejecución en la medición. La primera pareja corresponde al verificador de la nota y la segunda al de esta revisión.

~~~text
CONTROL_OK 46163 clases 1746 asignaciones 3492 repartos
VIOLATION: cierre de clase larga 3 2 1 2 1
CONTROL_OK 1899 elecciones 9198 repartos 2911748 pares reparto-centros
VIOLATION: centros 7 {3: 1, 5: 1} (3, None, None, 3, None, 5, 3) 0 disponibles 0 exigidas 1
~~~

El control estático pasó sin errores ni avisos. `git diff --check` dio 0. Las dos comparaciones directas de ficheros nuevos dieron 1 por diferencia sin diagnósticos de espacios. El control local dio «2099 archivos, 398 módulos, 211 lemas y objetivos, 82 investigaciones y 6 reservas. Control local OK.»
