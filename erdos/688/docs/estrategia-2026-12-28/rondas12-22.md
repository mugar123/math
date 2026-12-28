# Qué cambiaron las rondas 12 a 22 de Erdős 688

[Propuesta](README.md) · [Balance del conjunto](historial.md) · [Rondas 1–11](rondas01-11.md) · [Rondas 12–22](rondas12-22.md) · [Rondas 23–33](rondas23-33.md)

Balance del 28 de diciembre de 2026 sobre la [revisión de referencia](https://github.com/mugar123/math/tree/a70a4e7e489707ad315187ede2df22f498bc0350/erdos/688), versiones 178, 16 y 367 de estado, prioridades y catálogo. Todas las rutas parten de la raíz del proyecto. Leí las once actas, los registros de intentos y decisiones y las fichas de resultados. Contrasté pasajes de informes, dictámenes, hipótesis y firmas de Lean. Es una reconstrucción histórica de los resultados y de su alcance. No volví a ejecutar los experimentos, la compilación de Lean ni los dictámenes. Las comprobaciones que figuran abajo son las archivadas.

## Balance para el problema original

Se elige una clase por primo $n^c<p\le n$, con $1\le x\le n$. El supremo de los exponentes que permiten cubrir todo es $\varepsilon_n$, con convenio cero para el conjunto vacío. La parte I pide su orden de magnitud. La II pregunta si tiende a cero. Escribo $L=\log n$, $\ell=\log L$, $Q=n/L$, $D(x)$ para el número de aciertos en $x$, $W=\sum_x(D(x)-1)_+$ y $h$ para el número de huecos. En elecciones enteras
$$
\sum_x D(x)=n-h+W.
$$
Una cobertura con corte que tienda a $1/e$ tendría $W=o(n)$. En el corte fijo $0{,}36$ todavía cabría $W/n$ hasta $0{,}0216512475\ldots+o(1)$. Esta diferencia importa al comparar los resultados.

1. **La ronda 15 mejora una cota general.** Reduce el coeficiente conocido de $1/\log n$ en la cota superior. El coeficiente principal queda en $1/e$. La relajación fraccionaria se acerca por ambos lados a la misma escala.
2. **Las rondas 16 y 17 cambian lo que basta demostrar para II.** Hay equivalencias formales con el número mínimo de huecos en unidades $Q$, con las potencias de dos y con criterios de media o frecuencia. Las rondas 18 y 19 mejoran el número suficiente de huecos que se podrían reparar. Falta la asignación inicial.
3. **Las coincidencias dan condiciones necesarias.** Las rondas 12–14 y 19–22 distinguen entre el número de parejas o grupos, las posiciones en que se encuentran y los aciertos desperdiciados. La suma de muchos grupos puede recaer en pocos sitios. Los resultados uniformes de esta etapa no fuerzan una pérdida lineal adicional.
4. **Cambiar la libertad de elección cambia el problema.** Un centro obligatorio, una oferta aleatoria, una tupla prescrita, una criba inferior ya fijada o el permiso de mover apariciones de un mismo primo no reproducen la optimización original.

En lo que sigue, «revisado» significa que consta un dictamen independiente para el alcance indicado. «Propuesta» identifica un texto con control de autor o ejemplos, sin promoción de su parte asintótica en estas fuentes. «Lean» se refiere a los tipos con todas sus premisas. Para localizar el historial sirven [`research/attempts.tsv`](../../research/attempts.tsv), [`research/journal.md`](../../research/journal.md), [`research/maps/688_map.tsv`](../../research/maps/688_map.tsv), [`docs/STATE.md`](../../docs/STATE.md) y [`docs/research/priority-state.json`](../../docs/research/priority-state.json).

## Rondas 12 y 13. Centro interior y elecciones libres

### Qué se consigue cuando se impone el centro

En [`RONDA_12.md`](../../RONDA_12.md) y [`RONDA_13.md`](../../RONDA_13.md), sea $\rho$ la función de Dickman, $\rho(u)=\kappa/L$ y $y=n^{1/u}$. Se usa $(y,n]$, un corte inferior **subpotencial**. En el modelo interior, para los primos de $(Z,n/4]$ se exige la clase de un mismo entero $0\le b\le n$. Los dos extremos quedan libres. La cuenta de distancias impares lisas hasta $y$ o primas mayores que $n/4$ se enfrenta a la capacidad $\pi(n)+\pi(n/2)-2\pi(n/4)$ de su paridad. El déficit de segundo orden en $\kappa=1$ sobrevive a tres grados de libertad.

| Resultado escrito revisado | $Z$ | Alcance y dependencias |
|---|---|---|
| C-14 | $y$ | Geometría de los extremos y paridad en [`research/packets/frontera_centro/alcance.md`](../../research/packets/frontera_centro/alcance.md). |
| C-17 y C-19 | $n^{1/4}y^{3/4}$ | [`research/packets/desplazados/alcance.md`](../../research/packets/desplazados/alcance.md) y [`research/packets/nivel/alcance.md`](../../research/packets/nivel/alcance.md). Los primos desplazados rescatan posiciones pero generan obligaciones nuevas. Se corrige el recuento truncando los productos en $d\le n^{0{,}29}$ para que ambos prefijos entren en el rango de la criba. |
| C-20 | $n^{0{,}251}$ | [`research/packets/polimath/alcance.md`](../../research/packets/polimath/alcance.md) y [`research/reviews/exponente/informe.md`](../../research/reviews/exponente/informe.md). El segundo nivel de distribución exige divisores densos en los módulos admitidos. Solo desde $u>750$ libera más que la fila precedente. |

En las tres filas,
$$
h\ge (0{,}16974726\ldots-o(1))\,n\ell/L^2.
$$
En las dos últimas, conseguir $h=O(n\ell/L^2)$ obliga a que los primos bajos que sí se separan de $b$ tengan suma recíproca $O(1/L)$. Las hipótesis analíticas y las correcciones figuran en [`CENTRO_CUARTO.md`](../../CENTRO_CUARTO.md). El parámetro $u$ y el corte cambian con $n$. El resultado no es una exclusión de coberturas para cortes de exponente positivo fijo con clases libres.

C-16, C-21 y C-22 formalizan partes de esa cadena. [`ParityLimit.lean`](../../ParityLimit.lean) usa `Estimates`. [`DenseResult.lean`](../../DenseResult.lean) controla el soporte de los módulos del segundo nivel y la identificación del último factor. [`ShiftCapacity.lean`](../../ShiftCapacity.lean) y [`ShiftLimit.lean`](../../ShiftLimit.lean) dan la cuenta finita y una consecuencia bajo `Regime`. Con $N=L/n$, $\tau=\rho(u-1)/(L\rho(u))$ y masa desplazada $M$, se formaliza $Nh>\tau/20$ y, si $Nh\le1$, $Nh>\tau/20+UM/32$ con $U$ creciente en las hipótesis. Las premisas de distribución y la constante más fuerte de la prueba escrita quedan fuera de esos tipos.

Para $\kappa<1$ fijo, la propuesta de construcción usa $b=\lceil n/2\rceil$ y una malla fija. C-13, [`research/packets/aristasmixtas/alcance.md`](../../research/packets/aristasmixtas/alcance.md), acredita bajo los resultados de Harper y Teräväinen un error de grados **sumado** de $o(n^2/L)$ antes de seleccionar clases. No controla el peor vértice ni una malla variable. C-15, [`research/packets/seleccion/informe.md`](../../research/packets/seleccion/informe.md), propone el paso al emparejamiento con dos correcciones de costes. Su control de 94 registros sobre 242 intervalos no suple el dictamen que quedó interrumpido en [`research/briefs/opinion/consumo.json`](../../research/briefs/opinion/consumo.json). Esta dirección del umbral no se usa como teorema.

### Qué subsiste sin centro

* B-90 formaliza en [`TierResult.lean`](../../TierResult.lean) el predictor de B-88 para menús admisibles ordenados y fijados antes de jugar. La misma regla usa solo respuestas anteriores y cumple simultáneamente $jE\le(j+2)W+(2^{j+1}-j-2)h+\mathcal E_j$ en todos los niveles permitidos. La conclusión sobre el 97,88 % en $0{,}36$ es escrita y ponderada por $1/p$, según [`research/packets/precios/alcance.md`](../../research/packets/precios/alcance.md). Es una restricción sobre una asignación casi completa. La optimalidad abstracta usa particiones artificiales.
* B-96 y B-100 proponen restringir centros por bloque o casi todas las listas parametrizadas de hasta $n^{0{,}002}$ centros. Las listas excepcionales siguen permitidas. B-97 muestra cómo todos los retornos de una raíz dada pueden conservar el grado sin simultaneidad en las raíces. Fuentes [`research/packets/centroslibres/informe.md`](../../research/packets/centroslibres/informe.md), [`research/packets/ternasbajas/informe.md`](../../research/packets/ternasbajas/informe.md) y [`research/packets/trasladofila/informe.md`](../../research/packets/trasladofila/informe.md).
* B-98, B-101 y B-102 proponen controles por celdas, proyecciones según el grado y distancias entre perfiles. Son restricciones agregadas o sobre la cantidad de perfiles. No excluyen un perfil único excepcional. Véanse [`research/packets/celda/informe.md`](../../research/packets/celda/informe.md), [`research/packets/operadores/informe.md`](../../research/packets/operadores/informe.md) y [`research/packets/distancia/informe.md`](../../research/packets/distancia/informe.md).
* B-99, [`research/packets/paseos/alcance.md`](../../research/packets/paseos/alcance.md), revisado en la ronda 13, conserva una etiqueta común en dos saltos. En $(n^{0{,}369},n^{0{,}370}]$, bajo $W=o(n)$, casi todos los paseos del experimento tienen tres grados altos y un cuarto simple. Casi toda la masa ponderada por el exceso del cuarto corresponde en cambio a cuatro grados altos. Cambiar de frecuencia a masa cambia la conclusión.
* La mejora del exponente $0{,}9465$ en un bloque se ensayó en [`research/pathways/control-0425.md`](../../research/pathways/control-0425.md). B-103 y B-104 proponen que seis productos prescritos sin el peso de la raíz, o seis posiciones altas, permiten demasiadas extensiones. El ahorro del segundo exige concentración de los compañeros. Véanse [`research/packets/simultaneos/informe.md`](../../research/packets/simultaneos/informe.md) y [`research/packets/recortefila/informe.md`](../../research/packets/recortefila/informe.md). B-105, [`research/packets/intercaladas/alcance.md`](../../research/packets/intercaladas/alcance.md), sí separa por escrito y con revisión las clases reales de un modelo de parejas. Con $P=n^{0{,}369}$ en $(P,2P]$, si $W\le n^{0{,}9475}$, cuatro grados $\ge n^{0{,}048}$ en el experimento de parejas disjuntas tienen probabilidad $\le n^{-0{,}05458+o(1)}$. No se conoce una razón que obligue a las clases reales a reproducir la probabilidad positiva del modelo. Las variantes locales se suspendieron en [`research/pathways/control-0528.md`](../../research/pathways/control-0528.md).

## Ronda 14. La altura del centro exterior

[`RONDA_14.md`](../../RONDA_14.md) considera las distancias al centro $b\notin[0,n]$ como el intervalo $(a,a+n]$. Para un conjunto de primos $\mathcal P\subseteq[2,n]$ se pone $V=\prod_{p\in\mathcal P}(1-1/p)$, y $\tau$ es la suma recíproca de los primos de la familia por encima de un corte $Z$ que se apartan de $b$. La novedad es conservar el factor $V$ cuando varía la familia. En todos los casos hay requisitos reales sobre la altura y las excepciones.

* En C-18, [`research/packets/exterior/alcance.md`](../../research/packets/exterior/alcance.md), con $|b|\le n^A$, $A<40/21$ fijo, la centración de $(y,n/4]$ para $\kappa=1$ dejaba $\ge(1/3-o(1))Q$ huecos. La variante con $A<25/13$ depende de otra fila del manuscrito de Li y quedó fuera del dictamen. C-24, [`research/packets/extproximo/alcance.md`](../../research/packets/extproximo/alcance.md), conserva la primera cantidad con centración de $(n^{0{,}251},n/4]$ si $0\le a\le nL^B$ para $B\ge0$ fijo.
* C-23, [`research/packets/cribasigno/alcance.md`](../../research/packets/cribasigno/alcance.md), obtiene $h\asymp_\eta nV$ para algún $Z=n^\sigma$ absoluto, $n^{1+\eta}\le a\le n^{40/21-\eta}$ y $\tau/V$ suficientemente pequeña. La versión más amplia depende del teorema 2.3 de Alweiss y Luo, cuya prueba está esbozada. La variante con el teorema 2.2 llega hasta $100/53-\eta$.
* C-28 y C-29, [`research/packets/ordenexterior/alcance.md`](../../research/packets/ordenexterior/alcance.md) y [`research/packets/modulosaltos/alcance.md`](../../research/packets/modulosaltos/alcance.md), para $2n\le a\le n^A$, $1<A<20/11$, $Z=n^s$ y $0<s<S(A)$ fijos, obtienen
$$
 c_{A,s}nV\frac{\log(a/n)}{L}-2n\tau\ \le h\le CnV,\qquad
 S(A)=\begin{cases}1/2-A/4& A<5/3,\\1/2-11A/40& A\ge5/3.\end{cases}
$$
La segunda parte desde $A=12/7$ requiere la lectura del teorema 2 de Timoféev precisada en [`research/prior_work/timofeev.md`](../../research/prior_work/timofeev.md). Antes de $12/7$, C-25, [`research/packets/extaltura/alcance.md`](../../research/packets/extaltura/alcance.md), trata en particular la centración de $(n^s,n/4]$ a $\kappa=1$ y $a\ge nL$, con $h\gg n\ell/(Lu)$.

C-26 y C-27 formalizan el coste de la criba con signo y la suma sobre cofactores, en [`SieveTransfer.lean`](../../SieveTransfer.lean) y [`OutsideBalance.lean`](../../OutsideBalance.lean). Las premisas `Cofactors` y `Budget` materializan los conjuntos admitidos y el saldo por cofactor. La estimación final condicionada es $h\ge R\sum_{k\in\mathcal K}1/k-2n\tau$. El rango de intervalos cortos y la distribución de primos son entradas de las pruebas escritas. Un centro de altura ilimitada representaría por el teorema chino cualquier tabla de residuos. No se controla la altura de ese representante a partir de la sola cobertura.

## Ronda 15. El segundo término y la pérdida al redondear

En [`RONDA_15.md`](../../RONDA_15.md), cada primo puede repartir una unidad de masa entre clases en la relajación de supremo $\varepsilon_n^*$. Para masa recibida $d_i$ se usa $W=\sum_i(d_i-1)_+$ y $h=\sum_i(1-d_i)_+$. Con corte $1/e+\xi/L$, B-106, [`research/packets/perfil/alcance.md`](../../research/packets/perfil/alcance.md), da
$$
 e\xi+(0{,}0715W-1{,}4321h)/Q\le J+o(1),\qquad J<0{,}14923041.
$$
Para $h=0$ implica $\limsup L(\varepsilon_n-1/e)\le \limsup L(\varepsilon_n^*-1/e)<0{,}0548988$. B-108, [`research/packets/holgura/alcance.md`](../../research/packets/holgura/alcance.md), ofrece otro balance, con más peso de $W$ y término independiente $0{,}149446$. Su acoplamiento requiere hipótesis adicionales. La búsqueda de nudos en [`concentracion/ronda15/busqueda/mixta.py`](../../concentracion/ronda15/busqueda/mixta.py) es numérica. El barrido racional del certificado y la transferencia asintótica son pasos distintos.

Por el otro lado, B-107, [`research/packets/fraccional/alcance.md`](../../research/packets/fraccional/alcance.md), construye distribuciones de clases. Junto con B-106 acota la constante continua $0{,}148821703710<C<0{,}14923041$ y da $\liminf L(\varepsilon_n^*-1/e)>0{,}05474844$. Una desigualdad que trate por separado la mejor clase por primo para unos precios de posición sigue siendo válida para esas distribuciones. Así se explica por qué la optimización del perfil mejoró el segundo término y no redujo $1/e$. B-112 formaliza el balance y el paso al límite bajo `Cost` en [`WeightedBalance.lean`](../../WeightedBalance.lean) y [`WeightedLimit.lean`](../../WeightedLimit.lean).

### Qué revela una muestra

B-109, [`research/packets/huecosaltos/alcance.md`](../../research/packets/huecosaltos/alcance.md), diferencia una fracción fija de primos altos y la transición donde el tamaño de las progresiones crece. Para corte alto $\delta n$ con $\delta=\ell/(10L)$, en el caso $\xi=0$ que estudia, la cobertura obliga a más de $0{,}57Q$ inicios de progresiones de tres puntos del tipo especificado, y las listas uniformes cubribles de los tamaños considerados forman una fracción inferior a $\exp(-0{,}825Q\ell)$. Rareza para esa ley no implica inexistencia.

B-110 y B-111, [`research/packets/transicion/alcance.md`](../../research/packets/transicion/alcance.md) y [`research/packets/tramoancho/alcance.md`](../../research/packets/tramoancho/alcance.md), afinan el modelo. Si $T=L/\ell$ y cada entero se toma independientemente con probabilidad $(\log T+c_0)/L$, los primos en $(dn/T,n]$ cubren la muestra con alta probabilidad para $c_0<b(d)$ fijo y fallan incluso fraccionariamente para $c_0>b(d)$, con $d>0$ fijo. No hay conclusión en igualdad. Para $d\ge1$, $b(d)=C-\log d$. Para cortes $P=o(n/T)$ con $P\ge n^a$ y $\sigma=\log(L/\log P)=o(1/\sqrt\ell)$, el umbral en densidad multiplicada por $L$ es $e^\sigma(\log T+b_0)$ con margen fijo, $b_0=\lim_{d\downarrow0}b(d)$. No se alcanza así $\sigma>0$ fijo. B-123, [`research/packets/estricta/alcance.md`](../../research/packets/estricta/alcance.md), en la ronda 16 prueba $C+1+0{,}014<b_0<\gamma+1-0{,}1111$ con ese orden de límites. Sigue faltando identificar los huecos de una criba inferior elegida óptimamente con una ley de muestras independiente.

## Rondas 16 y 17. Reformulaciones exactas de la parte II

En [`RONDA_16.md`](../../RONDA_16.md), sea $h_n(a)$ el mínimo de huecos para el corte $n^a$. B-119 y B-120, [`research/packets/reparar/alcance.md`](../../research/packets/reparar/alcance.md), [`RepairLimit.lean`](../../RepairLimit.lean), prueban para el enunciado original
$$
 \varepsilon_n\longrightarrow0
 \quad\Longleftrightarrow\quad
 \forall\,0<a<1,\quad h_n(a)/Q\longrightarrow+\infty .
$$
Por tanto $O(Q)$ huecos a un corte fijo positivo en tamaños ilimitados bastarían para refutar II. También basta para probar II una sola cota $h_n(a)>CQ$, con $C\ge0$ prefijado, para todo $a$ fijo y $n$ suficientemente grande en función de $a$. La equivalencia de `fixed_barrier_iff` en [`RecycleThreshold.lean`](../../RecycleThreshold.lean) cambia el exponente en el argumento intermedio.

En B-124 y B-125, con $0<r<1$, $C<\Phi(r)=1/r-1+\log r$ y $h_n(a)\le CQ$, se obtiene cobertura al corte $ar$ en el mismo tamaño suficientemente grande. Los primos añadidos atienden huecos y descargan las obligaciones de primos antiguos. Se elige una clase que preserva al menos la media del saldo. Un primo nuevo $q$ cuesta como máximo $1/q^2$ por crédito de clase antigua. La reserva liberada suma en unidades de $Q$
$$
\sum_{j\ge1}\frac{(1-r)^{j+1}}{j(j+1)}=1-r+r\log r.
$$
[`RecycleStep.lean`](../../RecycleStep.lean), [`RecycleFinish.lean`](../../RecycleFinish.lean) y [`RecycleLimit.lean`](../../RecycleLimit.lean) permiten usar esta regla sin suponer independencia de dos posiciones. La versión escrita con cortes variables aproxima $\varepsilon_n$ mediante una optimización todavía desconocida. De ahí no sale el orden de magnitud solicitado en I.

En [`RONDA_17.md`](../../RONDA_17.md), recortar a un prefijo de longitud $m$ con $m\le n\le Km$ deja a lo sumo un hueco por primo retirado mayor que $m$. Si $K-1<\Phi(r)$, se deduce para $m$ suficientemente grande que $\varepsilon_n>a$ implica $\varepsilon_m>ar$. B-129 y B-130 dan las siguientes equivalencias en Lean.

| Forma equivalente a II | Referencias |
|---|---|
| $\varepsilon_{u_j}\to0$ para una sucesión dada $u_j\to\infty$ con $u_{j+1}\le K u_j$ eventualmente, incluso sin monotonía. En particular las potencias de dos. | [`ScaleLocal.lean`](../../ScaleLocal.lean) y [`ScaleSequence.lean`](../../ScaleSequence.lean) |
| La media de los $n$ primeros exponentes tiende a cero. Si $\varepsilon_n>a$, eventualmente la mitad final supera $a/4$. | [`ScaleMean.lean`](../../ScaleMean.lean) |
| Para cada $c>0$, la frecuencia de $\varepsilon_j>c$ en los prefijos tiende a cero. Basta que haya una misma cota eventual $\delta<1$ para todos los $c$ con inicio dependiente de $c$. | [`ScaleDensity.lean`](../../ScaleDensity.lean) y [`ScaleFrequency.lean`](../../ScaleFrequency.lean) |

B-126, [`research/packets/restar/alcance.md`](../../research/packets/restar/alcance.md), mejora por escrito las constantes de recorte. Para $n/m\to1+d$ y después $d\downarrow0$, la cota inferior de la razón de exponentes tiene expansión $1-\sqrt{2d}+(11/6)d+O(d^{3/2})$. La optimalidad de $11/6$ pertenece al recuento por primo. Para razones fijas que luego tienden a infinito usa una densidad parabólica en el inicio del intervalo. El dictamen se complementó con integración por tramos y bisección. Esas dos expansiones no son premisas de los teoremas de Lean.

### Qué cuesta obtener mejores reparaciones

* B-121, [`research/packets/muestra/alcance.md`](../../research/packets/muestra/alcance.md), pasa de cobertura con probabilidad $\ge1/2$ de una muestra de Bernoulli de densidad $\rho>0$ fija al corte $a$ a cubrir todo al corte $ac_\rho/\sqrt{\ell}$. Ese último exponente se desvanece. B-127, [`research/packets/informacionlocal/informe.md`](../../research/packets/informacionlocal/informe.md), propone una obstrucción de información en particiones abstractas con cruces de a lo sumo un punto. No se ha realizado el ejemplo con primos.
* B-122, [`research/packets/doblereparacion/alcance.md`](../../research/packets/doblereparacion/alcance.md), duplica el umbral a $2\Phi(r)$ si $h/Q$ converge a una constante menor y se satisface la hipótesis de energía (E) en los huecos centrados por subintervalos fijos. Una lista toda de la misma paridad puede no tener ninguna pareja de diferencia prima alta. B-137, [`research/packets/sesgoreparar/informe.md`](../../research/packets/sesgoreparar/informe.md), propone usar varios múltiplos de un primo, aún bajo condición sectorial.
* B-128, [`research/packets/compatibilidad/informe.md`](../../research/packets/compatibilidad/informe.md), propone una cobertura hasta $1/e+\xi/L$ para $0\le e\xi<0{,}148821703710$ si cada marca se puede mover en una celda polilogarítmica. Dos marcas del mismo primo pueden perder su congruencia. El modelo comprueba un límite de las restricciones por ventanas.

## De la ronda 15 a la 19. Del ejemplo finito a huecos reales de una criba

Para $H\subseteq[1,n]$ y primos de la mitad superior, $I$ es el máximo de puntos de $H$ cubiertos eligiendo una sola clase por primo y $F$ el óptimo fraccionario con crédito por punto limitado a uno. Como cada clase cubre a lo sumo dos puntos, la mejora sobre el cobro de puntos individuales se reduce a parejas disjuntas con diferencias primas distintas.

1. B-109 y B-113. En $n=81$ hay 14 puntos prescritos con $F=14$, $I=13$ para los diez primos de la mitad superior. [`UpperConflict.lean`](../../UpperConflict.lean), [`UpperExample.lean`](../../UpperExample.lean), [`WeightedHalves.lean`](../../WeightedHalves.lean) y [`UpperGap.lean`](../../UpperGap.lean) prueban el caso completo. En [`research/pathways/control-0615.md`](../../research/pathways/control-0615.md) el objetivo se desplazó de un ejemplo a una posible pérdida de orden $Q$.
2. B-114, [`research/packets/aristascoste/alcance.md`](../../research/packets/aristascoste/alcance.md). Una brecha $\ge\eta Q$ con $\eta>0$ fijo exige $\gg_\eta Q$ triples $x_i+p_i=y_i$ sin solución cruzada $x_i+p_j=y_k$ salvo $i=j=k$. B-115, [`research/packets/triplesinducidos/alcance.md`](../../research/packets/triplesinducidos/alcance.md), cuenta saltos con otros primos. La revisión exigió retirar las formulaciones de Fourier (1) y (12) sin la hipótesis expresa que impide cruces. Hay que detectar un primo de la lista elegida.
3. B-116, [`research/packets/ciclosprimos/alcance.md`](../../research/packets/ciclosprimos/alcance.md), separa ciclos por congruencias y da una pérdida creciente de orden $\exp((\log 2+o(1))L/\ell)$. B-117 y B-118, [`research/packets/subgrupos/informe.md`](../../research/packets/subgrupos/informe.md) y [`research/packets/todosaltos/alcance.md`](../../research/packets/todosaltos/alcance.md), construyen y protegen los grupos incluso al admitir todos los primos altos. Para $m=\pi(n)-\pi(n/2)$, $g=\lfloor n e^{-20\sqrt L}\rfloor$, $v=1_{\{n\text{ primo}\}}$, se alcanza $F=|H|=2m-g-v$, $I=2m-2g-v$. La brecha supera cualquier $n^{1-\delta}$ fijo con $\delta>0$ eventualmente y sigue siendo $o(Q)$.
4. B-131 y B-132, propuestas en [`research/packets/cifrasesfera/informe.md`](../../research/packets/cifrasesfera/informe.md) y [`research/packets/treslistas/informe.md`](../../research/packets/treslistas/informe.md), modifican la construcción por cifras y relacionan el problema con tres listas inyectivas $u_i,v_i,w_i\in[1,N]$ para las que $u_i+v_j=w_k$ equivale a $i=j=k$. Si $M(N)$ es la longitud máxima y $G(n)$ la brecha máxima sobre $H$ admitiendo todos los primos altos, B-133, [`research/packets/todoslistas/alcance.md`](../../research/packets/todoslistas/alcance.md), sí transfiere entre $G$ y $M$ el ahorro de todas las potencias del logaritmo. La revisión corrigió una observación sobre Behrend. Los tamaños $N e^{-C\sqrt{\log N}}$ son compatibles con tales ahorros. El ejemplo de $11\,520\,000$ posiciones con brecha 2 verifica por enumeración las hipótesis de una construcción concreta. La cuestión $G=o(Q)$ queda abierta en estos trabajos.

### La lista completa y los subconjuntos que contiene

La distinción se hizo explícita en [`research/pathways/control-0807.md`](../../research/pathways/control-0807.md). Si $H_0$ son los huecos que deja una elección inferior, $H\subseteq H_0$ impone ciertas omisiones, pero la igualdad exige haber cubierto además el complemento de $H$.

* En B-134, [`research/packets/admisible/informe.md`](../../research/packets/admisible/informe.md), se propone una transferencia para listas contenidas en los supervivientes de una criba por primos $Y<p\le n/2$ con $Y$ fijo suficientemente grande. Es admisibilidad parcial. B-135, [`research/packets/cribareal/informe.md`](../../research/packets/cribareal/informe.md), propone igual primer orden para el número de parejas enteras y fraccionarias en la criba inferior aleatoria con corte fijo. Las dos afirmaciones permanecen como propuestas.
* Con $g=\lfloor n e^{-5\sqrt L}\rfloor$, B-136, [`research/packets/residuoexacto/alcance.md`](../../research/packets/residuoexacto/alcance.md), da $F(H_0)=|H_0|$ e $I(H_0)=|H_0|-g$ para una elección concreta y todos los primos altos. El corte inferior es $z_0=\lfloor e^{L^{7/10}}\rfloor$. B-138, [`research/packets/cortedos/informe.md`](../../research/packets/cortedos/informe.md), propone la simultaneidad para $2\le z\le z_0$.
* El paso revisado de B-147 y B-151, [`research/packets/listacritica/alcance.md`](../../research/packets/listacritica/alcance.md) y [`research/packets/dosintrusos/alcance.md`](../../research/packets/dosintrusos/alcance.md), logra simultaneidad para $2\le z\le n^{1/u}$ con $\rho(u)=\kappa/L$, primero para $0<\kappa<1/4$ y luego para $0<\kappa<1/2$. B-155 conserva las marginales indicadas al imponer un tercer impacto en la clase. La máscara final puede depender de una coordenada, dos simultáneas pueden fallar. B-156 alcanza todo $0<\kappa<55/108$ fijo, incluido $1/2$. Fuentes [`research/packets/mascaras_mixtas/alcance.md`](../../research/packets/mascaras_mixtas/alcance.md) y [`research/packets/cuatroimpactos/alcance.md`](../../research/packets/cuatroimpactos/alcance.md).

Se construye **una misma** familia de clases inferiores válida en todos los cortes del rango. No se afirma su unicidad. En el problema original se puede reoptimizar esa familia. La cantidad $g$ también aquí satisface $g=o(Q)$ y los cortes superiores del rango simultáneo son $n^{o(1)}$.

## Rondas 18 y 19. Reparar más y medir cruces

### Margen para reparar

En [`RONDA_18.md`](../../RONDA_18.md), B-139 y B-140, [`research/packets/centrodil/alcance.md`](../../research/packets/centrodil/alcance.md) y [`research/packets/franjadiv/alcance.md`](../../research/packets/franjadiv/alcance.md), cambian la elección de las clases nuevas. Se da un centro compartido a una franja y se dilatan las progresiones. Una estimación de uniformidad de Gowers, bajo las entradas de Teräväinen indicadas en esos informes, controla simultáneamente supervivencia por punto y liberación de filas. Si $0<b<a<1$ son fijos hay $0<s<b/a$ para el cual cualquier asignación inicial con $h$ huecos da
$$
h_n(b)\le\max(0,(s+o(1))h-(1-s+s\log s+o(1))Q).
$$
El margen estricto se obtiene para cada pareja por separado. B-143 y B-144, identificados en [`research/historial/entregas.json`](../../research/historial/entregas.json), dan la reparación parcial y su transferencia formal. B-148, [`research/statement_checks/lectura18/contraste.md`](../../research/statement_checks/lectura18/contraste.md), confirma que [`DilationLayers.lean`](../../DilationLayers.lean), [`DilationBound.lean`](../../DilationBound.lean) y [`DilationNumber.lean`](../../DilationNumber.lean) exigen la distribución de `Estimates`. El análisis que produce esa distribución está escrito.

| Descenso $0{,}36\to0{,}18$ | Valor suficiente en unidades $Q$ |
|---|---|
| Elecciones independientes | Todo $C<1-\log 2\approx0{,}30685282$ |
| Centro en $(1/4,1/3]$ en exponentes | $0{,}307212$ |
| Franja completa a altura uno | $0{,}316060$ |

La última fila de B-141, [`research/packets/alturaoptima/alcance.md`](../../research/packets/alturaoptima/alcance.md), pasó de propuesta en la ronda 18 a prueba escrita revisada en la 19. La primera lectura quedó interrumpida. El alcance del nuevo dictamen está en [`research/reviews/altura_directa/procedencia.md`](../../research/reviews/altura_directa/procedencia.md). En B-158, [`research/packets/perfiles/alcance.md`](../../research/packets/perfiles/alcance.md), solo se optimiza el funcional de perfiles dominados por $dt/t$, con masa conjunta $\le\log 2$ y alturas $\ge1$ en la escala original. Su óptimo único salvo masa cero es la franja completa a altura uno. La cifra redondeada de la tabla es un umbral suficiente. El resultado no optimiza sobre todas las posibles reparaciones.

B-142, [`research/packets/reservaelem/informe.md`](../../research/packets/reservaelem/informe.md), propone una mejora con dos momentos cuando $1/3\le a\le1/e$ y $b/a\le3/20$. B-145, [`research/packets/concatenar/informe.md`](../../research/packets/concatenar/informe.md), propone otra vía a la uniformidad en progresiones. Ambas se registran como propuestas en [`research/maps/688_map.tsv`](../../research/maps/688_map.tsv). La diferencia entre la nueva constante y la entrada que falta ya está formulada en [`research/pathways/control-0918.md`](../../research/pathways/control-0918.md).

### Qué cuesta no ver una concentración

En [`RONDA_19.md`](../../RONDA_19.md), para dos familias disjuntas $A,B$ de primos permitidos, sean $j,k$ los grados respectivos en cada entero y $J_{\le T}=\sum_{j+k\le T}jk$. B-150, [`RowMass.lean`](../../RowMass.lean), da
$$
J_{\le T}\le\frac{T^2}{4(T-1)} W,\qquad T\ge2.
$$
El dictamen [`research/reviews/masafila/informe.md`](../../research/reviews/masafila/informe.md) separa la estimación anterior del intento de minimizar el coste de pruebas de fila. Si se suman coste ponderado, discrepancia absoluta y masa no capturada, la prueba cero ya minimiza el total, con valor $J_{>T}$. La ficha B-153 en [`docs/research/priority-state.json`](../../docs/research/priority-state.json) sigue suspendida. Una aproximación en $L^1$ respecto del intervalo puede ignorar casi toda la masa de los cruces.

B-154, [`CrossCut.lean`](../../CrossCut.lean) y [`research/packets/corte029/informe.md`](../../research/packets/corte029/informe.md), da a $0{,}36$ que $1000J_{\le4}\ge29n$ obliga a $10^9h\ge98752n$ para $n$ suficientemente grande. En las franjas $(0{,}36,0{,}42]$ y $(0{,}42,0{,}57]$ en exponentes haría falta retener cerca del 61,6 % de los cruces. Como observa [`research/statement_checks/lectura19/contraste.md`](../../research/statement_checks/lectura19/contraste.md), pedir la premisa solo a toda hipotética cobertura equivale a excluir eventualmente las coberturas. El margen para asignaciones con huecos tiene contenido por sí mismo.

Hay tres restricciones revisadas que indican qué pruebas sí se controlan.

* B-146, [`research/packets/medidafilas/alcance.md`](../../research/packets/medidafilas/alcance.md), usa nilsecuencias polinómicas de complejidad controlada y la entrada externa especificada de Teräväinen. La prueba puede cambiar de una fila a otra tras ver la asignación. En cada fila debe ser común a los módulos de la otra franja. El coste y la masa residual no se acotan simultáneamente por esta estimación.
* B-149, [`research/packets/cifraslibres/alcance.md`](../../research/packets/cifraslibres/alcance.md), descarta que una hipersuperficie no nula de grado acotado en un número fijo de cifras, bajo las condiciones (5), capture una fracción positiva de cruces. Excluye esa representación de la concentración del modelo sobre un cuerpo finito.
* B-152, [`research/packets/estructura_filas/alcance.md`](../../research/packets/estructura_filas/alcance.md), permite elegir un conjunto de posiciones común y marcas por arcos en las filas. Para dos franjas bajo la raíz y masa de la primera separada de cero, $W=o(n)$ lleva a error agregado $o(n)$. No se permite escoger las posiciones por incidencia.

## Rondas 20 y 21. Contar grupos y contar posiciones

En [`RONDA_20.md`](../../RONDA_20.md) y [`RONDA_21.md`](../../RONDA_21.md) la hipótesis común es corte $0{,}36$ y $h\le n/50000$. En los dos resultados formales con borrado, $K$ se fija antes de $n$, se mide $h$ antes de tachar y los testigos posteriores evitan cualquier conjunto tachado de tamaño $\le K\sqrt n$.

| Resultado | Tipo de conteo y cuantificadores |
|---|---|
| B-159, [`TenSets.lean`](../../TenSets.lean), [`research/statement_checks/lectura20/contraste.md`](../../research/statement_checks/lectura20/contraste.md) | Tras el borrado, $\ge n/16000$ conjuntos diferentes de diez primos, al menos cuatro a cada lado de $n^{0{,}445}$, con productos cruzados $\le n$. El ejemplo de cinco por cinco impide pasar a once con esa misma desigualdad. |
| B-160, [`research/packets/cuatro_once/alcance.md`](../../research/packets/cuatro_once/alcance.md) | Prueba escrita de más de $n/7500$ conjuntos de once, al menos cuatro por lado y productos cruzados $\le n$. Se elige un mismo corte entre las potencias $0{,}4301$, $0{,}445$ y $0{,}4599$ después de ver las clases. El modelo de un solo corte conserva seis masas de parejas sin producir los once. |
| B-164, [`research/packets/sitios/teorema.md`](../../research/packets/sitios/teorema.md) y [`research/packets/sitios/alcance.md`](../../research/packets/sitios/alcance.md) | Prueba escrita de más de $n^{0{,}59987}$ posiciones y $n^{0{,}81801}$ aciertos desperdiciados para cuatro más siete con productos cruzados $\le n^{0{,}9928}$ y corte común entre 50 000. Para tres más ocho se supera $n^{0{,}60109}$ y $n^{0{,}82429}$ respectivamente. Cada reparto usa su propio corte. |
| B-165, [`ElevenSets.lean`](../../ElevenSets.lean), [`research/statement_checks/lectura21/contraste.md`](../../research/statement_checks/lectura21/contraste.md) | Tras el mismo borrado, dos familias de once de tamaños $\ge n/1500$ y $\ge n/1200$ con cuatro primos señalados hasta $n^{0{,}445}$ y $n^{0{,}454}$ respectivamente. Cada señalado multiplicado por cualquiera de los once da $\le n$. Los otros siete pueden ser pequeños. Las familias se pueden anidar y no se suman. |

B-164 ordena los primos por rango de incidencia y aplica proyecciones en el intervalo y dentro de una clase. Se repusieron las secciones iniciales omitidas del primer envío al revisor, según [`research/reviews/sitios/informe.md`](../../research/reviews/sitios/informe.md). En B-165 el coste 30 por grupo se satura en un rectángulo de seis por cinco y la extensión a doce falla en cinco por seis. Estas limitaciones locales no son contraejemplos aritméticos a 688. El número de subconjuntos de once crece mucho más deprisa que $D-1$ en un punto de grado $D$. Incluso los avances separados de B-164 sobre posiciones y desperdicio son sublineales.

### Tres franjas y la marca del tercer primo

B-157, [`research/packets/marca_tercera/alcance.md`](../../research/packets/marca_tercera/alcance.md), en tres franjas de $(1/e,3/8)$, con separaciones, masas positivas, pérdida sublineal y márgenes de (13), obtiene muchos destinos altos distintos para casi toda pareja ponderada de punto y tercer primo. La marca debe ser común a muchas filas que usan ese primo. La numeración sintética del modelo del §7.2 preserva ensayos de diferencias pero no proviene de progresiones reales.

B-161, [`research/packets/marcas_exactas/alcance.md`](../../research/packets/marcas_exactas/alcance.md), muestra el punto de parada con franjas de extremos $0{,}369$, $0{,}3693$, $0{,}3696$, $0{,}370$. Quedan la diagonal $\sum D_A D_B D_C$ sobre la mitad de la masa de $D_A D_B$ de menores grados $D_C$ y ciertos desplazamientos $0<|t|<n^{0{,}05445}$ no divisibles por diez. Una cota $O(n)$ sobre esa diagonal bastaría para forzar pérdida lineal. La cota completa se justifica para las raíces de un polinomio común de grado fijo y altura polinómica o con la condición probabilística (7). Un promedio en el multiplicador deja abierta la posibilidad de que el multiplicador uno sea excepcional.

## Rondas 20 a 22. Qué se ofrece y en qué momento

### Restricciones probabilísticas

* B-162, [`research/packets/marcas_exactas/ley.md`](../../research/packets/marcas_exactas/ley.md). En una banda fija bajo la raíz, si la probabilidad condicional de inclusión de cada clase es uniformemente $o(1)$ dada la historia de ofertas, se obtiene grado asintótico de Poisson, pérdida por entero $s-1+e^{-s}+o(1)$ y uniformidad en las selecciones posteriores. Aquí $s$ es la masa recíproca seleccionada y el error máximo tiende a cero en probabilidad. El ejemplo de [`research/reviews/ley_grado/informe.md`](../../research/reviews/ley_grado/informe.md) distingue el caso de ofertas de densidad positiva fija.
* B-163 y B-167, [`research/packets/poisson_altos/alcance.md`](../../research/packets/poisson_altos/alcance.md), para bandas fijas interiores a $(1/2,1)$, piden probabilidad condicional $o(n/p^2)$ por clase. Dan ley, segundo momento e independencia asintótica del grado de un perfil inferior arbitrario. B-169 y B-173, [`research/reviews/orden_borde/alcance.md`](../../research/reviews/orden_borde/alcance.md), precisan el coste de acercarse a la raíz. Para $1\le L_0<H_0$ fijos en $(L_0\sqrt n,H_0\sqrt n]$ la constante de gran criba tiene orden $1+\log(\log(2H_0)/\log(2L_0))$ bajo el teorema externo de Tao y Teräväinen. El umbral de $n$ depende de ambos extremos.
* B-170 y B-180, [`research/packets/omisiones2/alcance.md`](../../research/packets/omisiones2/alcance.md) y [`research/packets/primer_acierto/alcance.md`](../../research/packets/primer_acierto/alcance.md). En el régimen de ofertas altas de B-163 con corte $0{,}36$ y $h\le n/50000$, se limita con alta probabilidad la masa $s_C$ de los primos altos cuya elección cae en las ofertas. B-163 daba $s_C<0{,}062107466$. B-180 usa un estimador con signo y tres muestras para el primer acierto libre y logra $s_C<0{,}021829366$ sin condición de momento del grado libre. Con la condición localizada de B-170 o la restricción (4) de B-180 se llega a $0{,}021671686$. «Sin condición de momento» conserva la escasez condicional de las ofertas.
* B-166, B-168 y B-174, [`research/packets/poisson_minimo/alcance.md`](../../research/packets/poisson_minimo/alcance.md) y [`research/reviews/testigo_inversa/informe.md`](../../research/reviews/testigo_inversa/informe.md). En una banda fija interior a $(1/e,1/2)$, si cada primo se retiene independientemente con probabilidad $\lfloor\alpha p\rfloor/p$ para $0<\alpha<1$ fijo, la pérdida mínima normalizada en la parte retenida está entre $\alpha^2w_* /(1+\alpha)-o_{\mathbb P}(1)$ y $w_*$, el mínimo en la banda completa. Elegir **primos** al azar y permitir después cualquier clase difiere de ofrecer un subconjunto de **clases** por primo. En este segundo juego se distinguieron prioridades anteriores al sorteo, marcas con relleno aleatorio y elección libre posterior. Las cotas inferiores de las dos primeras reglas no se extienden a la última.

### Listas fijas, adaptativas y ternas trasladadas

En [`RONDA_22.md`](../../RONDA_22.md) y sus antecedentes, para $n^{0{,}37}<p\le n^{0{,}495}$ se escribe $\alpha=n^{-1/300}$. Cada primo recibe $\lfloor\alpha p\rfloor$ clases posibles. Se puede omitir el primo. Para la selección $A$ interesa la suma
$$
Z(A)=\sum_{x\le n}\binom{\max(D_A(x)-1,0)}2 .
$$
Se designa el primo menor y se eligen otros dos. Para $D_A=11$ la posición cuenta 45 veces. Cada terna puede reunirse en una sola posición de $[1,n]$ porque el producto de los tres primos excede $n$.

B-171, [`research/packets/ofertas_fijas/alcance.md`](../../research/packets/ofertas_fijas/alcance.md), prueba la transferencia para cualquier familia de listas y cualquier perfil libre. Alguna traslación común retiene masa $(1+o(1))\alpha\log(99/74)$ y al menos $\alpha^3$ veces la suma original de ternas salvo $o(n\alpha^3)$. Falta para cada $n$ grande **una familia** tal que **toda selección** de masa $\le0{,}3\alpha$ cumpla $d_0Z(A)\le n^{99/100}$. Bastaría $d_0=24$ para mejorar $1/e$ o $49$ para bajar de $0{,}3599$. La revisión no incluye una ley auxiliar de la última parte del §6. B-175 y B-177, [`AnchorTranslation.lean`](../../AnchorTranslation.lean), [`AnchorCriterion.lean`](../../AnchorCriterion.lean), [`research/statement_checks/lectura22/contraste.md`](../../research/statement_checks/lectura22/contraste.md) y [`research/statement_checks/lectura22b/contraste.md`](../../research/statement_checks/lectura22b/contraste.md), formalizan la preservación de ternas, el coste de los extremos y la selección finita de un traslado. El tipo `finite_shift` en esta ronda conserva la criba cuadrática, la cota sobre pérdida y el margen numérico.

B-172, B-178 y B-179, [`research/packets/ofertas_prefijo/alcance.md`](../../research/packets/ofertas_prefijo/alcance.md), distinguen dos tipos de información. Con acceso a la unión cubierta al preparar cada oferta se puede imponer $d_0=222$. Si además se pudiera imponer 49 con solo $O(n^{0{,}02})$ familias completas posibles, bastaría para bajar de $0{,}36$. Una actualización puede generar muchas familias. Las consultas privadas aleatorias con garantía frente a cada jugador causal tampoco aseguran un tope determinista frente a todas las historias. La comparación de [`research/reviews/muestras/informe.md`](../../research/reviews/muestras/informe.md) en $n=500$ y 60 480 respuestas separa una última oferta variable de cualquier familia fija con esos tamaños de lista.

B-176, B-182 y B-183, [`research/packets/listas_intervalo/alcance.md`](../../research/packets/listas_intervalo/alcance.md), dan dos teoremas restringidos y dos reducciones.

* Con dos centros enteros de valor absoluto $\le2n$ y masa $\le0{,}3\alpha$, se alcanza el tope de 49. Con clases libres de masa $\le\rho$ para $\rho=\alpha$ o $1$, el aporte de $D_A\ge n^{0{,}246}$ es $o(n\rho^3)$. Permanecen los grados intermedios que pueden crecer lentamente.
* Con listas de intervalos, $t=n^{-0{,}249}$, $\beta=\alpha t$, masa $\le0{,}3\beta$, separaciones y exclusiones de (9) y §5, bastaría $O(n^{0{,}243})$ en el máximo de posiciones de grado exactamente tres de (11), con las restricciones de uso por pareja y primo. En la banda hasta $n^{0{,}395}$ bastaría $Z=O(n\alpha^3)$ para masa $\le0{,}066\alpha$ con separación $\sqrt{\log n}$ en las coordenadas del informe. Los dos topes siguen siendo premisas en estas rondas.

Al cierre de la 22, B-181, B-184, B-185 y B-186 seguían en curso. Las consecuencias posteriores no deben leerse como partes de las primeras pruebas.

## Contraste transversal con resultados posteriores

Se señalan conexiones que cambian la lectura de estas rondas. No se contabilizan como pruebas ya disponibles en su fecha.

**Un centro, un intervalo y una ley.** B-209, bloque V de [`research/packets/cola_exacta/alcance.md`](../../research/packets/cola_exacta/alcance.md), identifica un límite de la pérdida mínima en unidades $Q$ para un único centro hasta $n/J$, $J\ge2$ fijo, $b/n\to\beta$ y entradas de distribución expresas. El signo negativo de su función $D(\kappa)$ da cobertura, el positivo la excluye y el cero solo da $o(Q)$ huecos. No se intercambian los límites en $J$ y $n$. El resultado no certifica por sí mismo el expediente interrumpido de C-15.

**Separación de los óptimos.** La construcción con una elección inferior prefijada permite un cambio al reoptimizar. B-240 y B-241, [`research/packets/efectivo/alcance.md`](../../research/packets/efectivo/alcance.md) y [`research/packets/curvatura/alcance.md`](../../research/packets/curvatura/alcance.md), sí tratan la separación de $\varepsilon_n^*$ y $\varepsilon_n$ para cualquier asignación, con una brecha demostrada que decae. B-241 obtiene más de $n^{0{,}933}$ huecos si $L\ge1000$ y $c\ge\varepsilon_n^*-n^{-0{,}067}$. B-246 a B-249, [`research/packets/criba_cuadrado/alcance.md`](../../research/packets/criba_cuadrado/alcance.md), [`research/packets/masa_criba/alcance.md`](../../research/packets/masa_criba/alcance.md), [`research/packets/franja_movil/alcance.md`](../../research/packets/franja_movil/alcance.md) y [`research/packets/precio_movil/alcance.md`](../../research/packets/precio_movil/alcance.md), formalizan una criba y un recuento en la franja móvil de frontera. Ninguna de esas separaciones por potencias sustituye un margen fijo en el exponente.

**Criba de ternas.** B-181 y B-187, [`RONDA_23.md`](../../RONDA_23.md), levantaron la hipótesis de criba de `finite_shift` y comprobaron el margen normalizado. Quedó pendiente la cota uniforme sobre las elecciones de las listas. Repetir el paso de promedio, por sí mismo, no demuestra el máximo.

**Tamaño admisible.** A diferencia de B-134, una tupla admisible debe omitir una clase en *cada* primo. Sea $B^*(M)$ su cardinal máximo en $[1,M]$, $C_{\rm adm}=\limsup B^*(M)\log M/M$ y $E=\limsup\varepsilon_n$. El símbolo $C_{\rm adm}$ designa una constante distinta del precio continuo de la ronda 15.

* B-366, [`research/packets/cola_logaritmica/alcance.md`](../../research/packets/cola_logaritmica/alcance.md), identifica el límite para los sitios menos costosos y exhibe clases reales que bloquean el primer criterio del divisor fijo para $0<t\le9/40$. Los ejemplos de su modelo que solo mantiene historiales de fila no refutan la segunda meta de $0{,}43058t^2$ en las clases reales.
* B-367, [`research/packets/primos_cofactores/alcance.md`](../../research/packets/primos_cofactores/alcance.md), prueba por escrito que $E=1/e$ impondría $C_{\rm adm}>1{,}16125$. La hipótesis $C_{\rm adm}\le1{,}009$ daría $E\le0{,}35998$, y $C_{\rm adm}=1$ daría $E\le0{,}35895$. En el argumento de divisor fijo se necesitan dos estimaciones con la misma traslación. B-368 y B-370, [`research/packets/cocientes_simultaneos/alcance.md`](../../research/packets/cocientes_simultaneos/alcance.md) y [`research/packets/optimo_anidado/alcance.md`](../../research/packets/optimo_anidado/alcance.md), conservan un intervalo compartido por muchos cocientes y cadenas. Los coeficientes necesarios no están excluidos.
* B-369, [`research/packets/tuplas_lean/alcance.md`](../../research/packets/tuplas_lean/alcance.md), extrae formalmente de $R\subseteq[1,M]$ al menos $1{,}021|R|/\log M$ términos que omiten una clase para cada primo hasta $M^{3/5}$ cuando $M$ es grande. Las omisiones mayores deben venir de la elección de $R$. [`TupleGap.lean`](../../TupleGap.lean) y [`TupleDiameter.lean`](../../TupleDiameter.lean) concluyen $E<0{,}367873$ si eventualmente $B^*(M)\le1{,}02M/\log M$, o si el diámetro mínimo es al menos $0{,}99k\log k$ para todo $k$ grande. Ambas premisas siguen abiertas.

El contraste con las fuentes externas de la primera fase es cuantitativo. Una construcción de tuplas grandes aumenta una cota inferior sobre $B^*$, mientras que aquí se necesita una superior. El coeficiente 2 en la cota superior estudiada en la bibliografía no alcanza esos umbrales. El mínimo de supervivientes de una criba sobre todos los primos pequeños, el máximo admisible y la cobertura óptima por una banda de primos grandes tienen cuantificadores distintos.

## Límites que reaparecen y evidencia registrada

El registro [`research/pathways/688_ledger.tsv`](../../research/pathways/688_ledger.tsv) precede a estas rondas. Su lectura conjunta con los resultados posteriores permite identificar las repeticiones.

| Vía | Qué cambió | Qué seguía faltando |
|---|---|---|
| M1, marginales y parejas | B-99 y B-105 distinguen frecuencia y masa. B-159, B-164 y B-165 imponen grupos en sitios auténticos. | Convertir esa información en pérdida lineal, incluso si hay concentración de multiplicidades. |
| M2, precios por punto | B-106 y B-107 estrechan el segundo término. B-113 y B-156 separan los óptimos en listas concretas. | Excluir a la vez todas las elecciones enteras, incluidas las inferiores, con margen fijo en el corte. |
| M3, encuentros desplazables | B-128 rebaja la tolerancia de movimiento del modelo. | Conservar exactamente una clase por primo en todas las apariciones. |
| M4, pocos centros | C-14 a C-29 precisan los umbrales de una familia centrada. B-176 trata dos centros en una suma de ternas. | Justificar esa estructura para clases libres, con alturas y masa de excepciones dentro de los rangos probados. |
| Reparación | B-119 da una equivalencia, B-139 y B-141 amplían el margen, B-158 agota un funcional. | Conseguir $O(Q)$ huecos en tamaños ilimitados para un exponente positivo fijo o demostrar que ello es imposible. |
| Ofertas | B-162 y B-163 controlan clases ofrecidas al azar. B-171 y B-172 distinguen traslaciones y acceso al pasado. | Una garantía simultánea con el orden de elecciones y el presupuesto de información requeridos. |

Leí los finales de los once registros de reproducción serial. Todos terminan en `RESULT: PASS` y señalan por separado que no se cotejó por núcleo la correspondencia con el enunciado original. La lectura de los tipos y los ensayos adversos de cada paquete tienen alcances propios.

| Ronda | Registro serial | Módulos reproducidos | Declaraciones con control separado de axiomas |
|---|---|---:|---:|
| 12 | [`research/lean/253-serial.log`](../../research/lean/253-serial.log) | 253 | 87 |
| 13 | [`research/lean/264-serial.log`](../../research/lean/264-serial.log) | 264 | 108 |
| 14 | [`research/lean/273-serial.log`](../../research/lean/273-serial.log) | 273 | 128 |
| 15 | [`research/lean/281-serial.log`](../../research/lean/281-serial.log) | 281 | 152 |
| 16 | [`research/lean/293-serial.log`](../../research/lean/293-serial.log) | 293 | 210 |
| 17 | [`research/lean/299-serial.log`](../../research/lean/299-serial.log) | 299 | 237 |
| 18 | [`research/lean/305-serial.log`](../../research/lean/305-serial.log) | 305 | 267 |
| 19 | [`research/lean/307-serial.log`](../../research/lean/307-serial.log) | 307 | 294 |
| 20 | [`research/lean/314-serial.log`](../../research/lean/314-serial.log) | 314 | 337 |
| 21 | [`research/lean/322-serial.log`](../../research/lean/322-serial.log) | 322 | 376 |
| 22 | [`research/lean/330-serial.log`](../../research/lean/330-serial.log) | 330 | 425 |

El salto de 253 a 330 módulos mide el volumen de la reproducción formal. La cota universal de primer orden al cerrar las once rondas siguió en $1/e$.
