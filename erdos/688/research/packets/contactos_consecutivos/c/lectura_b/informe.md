# B-379 · Lectura independiente de B por C

Codex, revisión matemática escrita, 28 de diciembre de 2026. **Dictamen favorable a (1)–(7) con las restricciones declaradas en B.** He leído íntegramente los cinco apartados y su control. La ganancia en (1) es para pesos fijos al conocer el tramo, el cociente, el acarreo y las dos partes internas. No da el ahorro de (B) para las posiciones exactas. El impedimento de (6) afecta a la suma de módulos con las puertas y los pesos congelados. La mejor cota general sigue siendo $1/e$.

## 1. Identificación y alcance

* Texto de B, SHA-256 `9a8445e8010f03fd3f967fe7746a3e9492bcd98f458c97415846be605e0ef074`. Control de B, `780cb57b1be5f2636dc6157ec455f4539e1ac2701faa493f5dfac97267a697ca`.
* La versión preliminar `ef573fd6fec41a6022baeaf4516b32409d9d9eb10dc0f53f73e625bcc256ec94` tenía los cuatro apartados matemáticos. La comparación con la definitiva solo cambia dos detalles tipográficos de esos apartados y añade el §5.
* Fuente común `docs/estrategia-2026-12-28/ensayo.md`, `539a7ec9e39bc5caaa538c154c5d2ffc973bb65ab020f18d642cd8fc3f281715`. Se mantuvo idéntica desde la base `3942057e286418fa33e8a103fe26bdd4561d9850`, estado 179, prioridad 16 y catálogo 368, hasta la reserva conjunta `0d26ba1b93d78bc366e59849f1e552ef3e2fff73`, versiones 179/16/369. La revisión comprende las premisas del ensayo que B usa y su prueba escrita. No se repite la auditoría histórica ni se ejecuta Lean.

Conservo las notaciones de B. Las tres familias de primos son $P=(n^{.368},n^{.369}]$, $Q_1=(n^{.490},n^{.493}]$, $S=(R,2R]$ con $R=n^{.4975}$. Una misma clase por primo. $L=\lfloor n^{.863}\rfloor$, $M=\lfloor n/L\rfloor$, $1\le B\le\lfloor n^{.02}\rfloor$. La contabilidad se hace con $T_0=n s_P s_S\asymp n/\log n$, por Mertens y el teorema de los números primos. Una pareja $p,r$ tiene a lo sumo $n/(pr)$ enlaces completos pues, si aporta algún sitio, pierde el último. La suma de $U$ puede maximizarse por cada $r$ porque el dato de tramos buenos en la columna de $r$ no consulta otra columna. Los pesos iniciales de la criba de $Q_1$ permanecen comunes.

## 2. Reconstrucción de (1)–(5)

Con $m=pr>L$ y $x_0$ el residuo común, el sitio del tramo $j$ debe tener coordenada interna $t=1+((x_0-jL-1)\bmod m)$. Solo existe si $t\le L$. El acarreo es uno exactamente cuando $t+(m\bmod L)>L$. La igualdad conserva la última posición del tramo. De ahí el intervalo de longitud $\lambda_r l_{e,i,i'}$ sobre la rotación y la condición $j+d+e<M$. Las restricciones del índice $j$ se incorporan al peso antes de promediar en $r$.

Para un intervalo circular, ensancharlo por $\eta=n^{-.06}$ en cada extremo y convolucionar con Fejér de orden $\lfloor n^{.12}\rfloor$ da un mayorante tras sumar el coste $O(1/(\eta n^{.12}))$ de la cola de la convolución. Contraerlo y restar la misma cola da el minorante, que admite el intervalo vacío. El coeficiente de orden $k\ne0$ de la convolución tiene módulo $\le1/(\pi|k|)$. La estimación (2) sale primero para pesos entre cero y uno. La descomposición de una sucesión compleja en cuatro sucesiones reales no negativas preserva el orden de magnitud. La fase $x_0/m$ desaparece al tomar módulos.

En (3), al fijar $p,k$, la separación de $kL/(pr)$ en la recta es $\ge k\lambda/(4R)$. En cada medio intervalo la separación persiste módulo uno. Integrar $|F|^2$ y su variación en arcos disjuntos de longitud $k\lambda/(8R)$ cuesta
$$
 O((R/(k\lambda)+M)M)
$$
por Parseval y $\|F'\|_2\le2\pi M\|F\|_2$. Hay $O(1+k\lambda)$ medios intervalos y $k\lambda M\ll n^{.2545}=o(R)$. Se obtiene (3). Los enteros $d$ posibles multiplican el coste **cuadrático** por $O(1/\lambda)$. Al dividir por $\#S$, tomar la raíz y sumar en $k$ con $1/k$, sale
$$
 O\left(\sqrt{M\log n/\lambda}\;(\log n+\lambda^{-1/2})\right)
 \ll n^{.072}(\log n)^{3/2}.
$$
El otro término de (2) es $O(n^{.077})$. La escala $n^{-.05} M\lambda$ es $\gg n^{.0835}$. Queda suficiente margen antes de sumar los $2B^2$ tipos de transición o los $B$ tipos de visita. Si los pesos cambiasen arbitrariamente con cada $r$, este control del número de polinomios dejaría de servir.

Para (4), con $p$ fijo el término de error es $O(n^{-.05}B\,\#S\, M\lambda)$ y $\#S\,M\lambda\ll n s_S/p$. Al usar proporciones de marcas de una parte interna, su denominador verdadero es $L/(pB)+O(1)$ con error relativo $O(n^{-.474})$. Cada visita de $P$ a $H$ se paga con $W_{P\cup Q_1}$ pues en $H$ hay una etiqueta adicional de $Q_1$. La supresión de las visitas sin puerta buena únicamente disminuye esta cuenta no negativa de las medias. Se pueden cobrar dos extremos por visita. Así se obtienen ambas líneas de (5), con coste $O(s_S W)$ y respectivamente $O(n^{-.05}T_0)$ para $B=1$ u $O(n^{-.03}T_0)$ para $B=\lfloor n^{.02}\rfloor$. La segunda línea evita dividir por $1-h_{p,j,i}$, que podría ser cero. No hace falta suponer $W=o(n/\log n)$.

Para la masa de cada acarreo, $B=1$ asigna longitudes $\tau$ y $1-\tau$. El reemplazo del número de tramos admisibles por $n/L$ cuesta $O(\lambda_r(1+d))=O(1)$ por pareja. Para el armónico fijo $k\ne0$, Cauchy en un bloque $X<p\le2X$ y extensión del segundo factor a los enteros dan por dualidad de la anterior cota de arcos
$$
 \left|\sum_p p^{-1}\sum_{r\in S} r^{-1}e^{2\pi i kpr/L}\right|^2
 \ll_k \frac{X+L}{XR}.
$$
Los puntos $kr/L$ están en un arco de longitud menor que $1/2$ para $n$ grande, con separación $\ge1/L$. Se usa $\sum_p p^{-2}\ll1/X$ y $\sum_r r^{-2}\ll1/R$. El margen es $n^{-.00125}$ al volver a la primera potencia, suficiente al sumar $O(\log n)$ bloques y dividir por $s_P s_S$. Aproximar por funciones continuas periódicas a ambos lados de la discontinuidad da el límite $1/2$ de la parte fraccionaria. El resultado es anterior a la selección de los tramos buenos.

## 3. Obstrucción por tres primos

He comprobado el signo tras aislar las coordenadas mixtas. El control de transiciones de alto grado exige solo la cota trivial de ternas de $P$ y la de parejas de $S$. En $D_P>n^{.12}$, $n^{-.12}\sum D_P^3\ll n^{.987}$ y $\sum D_S^2=O(n)$, así que el producto de grados suma $O(n^{.9935})$. Si $D_P\le n^{.12}$ y $D_S>n^{.25}$, suma $O(n^{.87})$. Ambos errores son $o(T_0)$ y una visita interviene a lo sumo dos veces. Bajo $\#\mathcal E\ge\gamma T_0$ se obtiene el enlace $x_0,y_0$ con $D_P D_S\le n^{.37}$ en ambos sitios.

Para una terna de etiquetas $A$ y un enlace $x,y$, ninguna de las etiquetas de $Q_1$ acierta a la vez en los dos extremos porque $q\nmid pr$. El operador que incorpora el residuo de $q$ al par de contadores es
$$
 I+1_{\{z_q=x\bmod q\}}\Delta_X+1_{\{z_q=y\bmod q\}}\Delta_Y.
$$
Aplicar $1-E_q$ elimina la identidad y centra ambos indicadores. El producto en las tres coordenadas da (7). En las demás coordenadas los contadores tienen el generador indicado, que converge al de dos Poisson independientes de parámetro $s=\log(.493/.490)$ uniformemente al retirar tres etiquetas. La convergencia de las probabilidades fijas se obtiene en los círculos unitarios. Para $h(t)=1_{\{t>K\}}$ se tiene $\Delta h(t)=1_{\{t=K\}}$ y $\Delta^2 h(t)=1_{\{t=K-1\}}-1_{\{t=K\}}$. La diferencia de productos de probabilidades en las dos orientaciones mixtas es
$$
 e^{-2s}\frac{s^{2K-1}}{K!(K-1)!}(1-s/K)+o(1)>0 .
$$
Los centrados se anulan en ambos factores mixtos y cada coeficiente $c$ es al menos uno.

Fijados $q_2,q_3$, un término puro completo necesita $v\equiv y_0\bmod q_2 q_3$. Hay $\le1+n^{.02}$ candidatos y ninguno es $x_0$, por $q_2\nmid p_0r_0$. Cada $v-x_0$ tiene a lo sumo dos divisores primos de $Q_1$. Así, entre ternas ordenadas, una fracción $o(1)$ basta para retirar todos los casos donde una contribución pura completa pueda tener signo contrario. En las demás ternas aporta al menos la transición de referencia. De los términos incompletos, las transiciones con algún extremo igual a $x_0$ o $y_0$ cuestan $O(n^{.37-.49})$. En las restantes cada indicador impone a su etiqueta dividir una diferencia no nula. Para $j\le2$ indicadores, al promediar en ternas ordenadas el coste adicional es
$$
 O\left(n^{1-.49(3-j)}(\#Q_1)^{-j}\right)=o(1)
$$
por $\#Q_1\asymp n^{.493}/\log n$. No se requiere independencia de los divisores. La suma de módulos sobre el soporte exacto $A$ domina cualquier valor absoluto del proyector porque este retiene exactamente esas frecuencias. Se puede entonces promediar en ternas ordenadas aunque el punto de evaluación cambie de una a otra. Esto demuestra el límite inferior de (6). La norma absoluta crece más rápido que $T_0$, pero un argumento con las fases de un único vector de residuos podría comportarse de otra forma.

## 4. Controles reproducidos

Ejecuté el programa de B con `python3 control.py`, `python3 -O control.py` y sus variantes con `--self-test`. La salida positiva fue `CONTROL_OK saltos (9420, (3328, 6092), 259) proyección (255255, 105, (72, 72, 72))`, código 0. La alteración dio `VIOLATION: proyección sobre tres etiquetas`, código 10. En cada pareja la salida coincidió entre modos.

Mi control independiente `control.py`, SHA-256 `adb47ca0af0e1a8c219651010431e9276bf65da592c549d8fbd6472edf24fe17`, emplea otros parámetros. Con seis tramos de 127 sitios y cinco partes internas contrasta las rotaciones en los 3.300 saltos de las seis parejas, recorriendo todos los orígenes módulo $pr$. Hay 36 residuos cero en la representación de la fase y 36 casos de igualdad en el límite del acarreo. También verifica la diferencia menor que uno entre las longitudes teóricas de los intervalos internos y sus cuentas en la malla, tras recorrer los orígenes. Para (7), calcula directamente el proyector sobre las 20 ternas de $\{2,3,5,7,11,13\}$ para tres transiciones consecutivas de paso $323=17\cdot19$ y pesos diferentes. Lo compara con las diferencias finitas y comprueba los 360 signos mixtos.

Repetí los cuatro comandos anteriores en mi control. Se obtuvo `CONTROL_OK saltos (3300, 36, 36) proyecciones y signos (20, 360)`, código 0, y `VIOLATION: el extremo derecho requiere acarreo estricto`, código 10, idénticos entre modos. Los ejemplos prueban convenciones e identidades finitas fuera del régimen asintótico. El control de publicación de la copia común, previo a la integración, pasó en la cabeza de la reserva. Las pruebas asintóticas son escritas.

**Decisión.** Los dos acarreos conservan capacidad y el centrado se puede cobrar con error $o(n/\log n)$. Falta un ahorro en las coincidencias de las marcas exactas. No se debe prolongar el ensayo a partir de (1) o (6) sin una cota que aproveche la cancelación en las fases reales y conserve las clases comunes.
