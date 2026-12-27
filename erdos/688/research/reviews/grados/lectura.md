# B-186 · Dictamen independiente sobre §§6.1–6.4 de B-182

Revisor: Claude (Opus 5.6), encargo B-186. Objeto: las **cuatro propuestas nuevas** del apartado 6 de `research/reviews/separadas/informe.md`, huella declarada `27190f18…0792958`. Copia `82f89926d2566219ebeb3c8596a29559fdb708da`, versiones 26/6/45.

**Método y límites del dictamen.** No ejecuté ningún comando: no dispongo de herramientas de ejecución ni de lectura de ficheros en esta sesión, de modo que **no recalculé ninguna huella SHA-256** ni reproduje `control.py`. Todas las fuentes se leyeron en el texto entregado. La aritmética que sigue es reconstrucción decimal propia con 7–8 cifras, independiente del control del autor. Admito como premisas, en su alcance declarado, §§1–5 y 7 de B-176 —en particular (1), (6), (11)=(C), (12)–(14) y la deducción por capacidad— y lo fijado en B-171. No dictamino sobre §§1–5 de B-182 (ya dictaminadas) salvo donde §6 las reutiliza.

## Constantes de referencia

Con $z=25/173$ obtengo $s=\log(99/74)=0{,}29105474$, luego $P_2=s^2/2=0{,}04235643$. Umbrales reales por capacidad: $\limsup\varepsilon_n<0{,}3599$ exige $w_0>\ln(1/0{,}3599)-1=0{,}0219290$; $<0{,}36$ exige $w_0>0{,}0216512$. Coinciden con el margen de B-171 ($0{,}0219323$ supera el primero en $3{,}3\cdot10^{-6}$, es decir $\approx9\cdot10^{-6}$ en la exponencial, compatible con la precisión fijada allí).

## §6.1 — Comparación por grados (D)

**Vale.** Reconstruí la desigualdad puntual con $L=2k-1$. Para $d\le L$ el doble de la holgura es $(d-1)_+(d-k)(d-k-1)$ —expandiendo, $d^2-(2k+1)d+k(k+1)$—, producto de dos enteros consecutivos, luego $\ge0$. Para $d\ge2k$ vale $L\binom d2-LB(d)=L(d-1)_+$ y la holgura doble es $(d-1)_+(k-1)(k-2)\ge0$ para $k\ge2$. Comprobé además $d=0,1,2$ (en $d=2$, $k=2$ hay igualdad). Sumando con (1) y (C) se obtiene (D) sin ningún paso adicional.

**Observación sustantiva.** (D) no es un refinamiento cosmético de (15): con $L=3$ la propia (15) pierde un factor $5/2$, porque mayora $B(d)\le(L/2)(d-1)_+$ en grados $d<3$ donde $B(d)=0$. De hecho con $k=2$ la comparación es una identidad ($\binom d2=B(d)+(d-1)_+$) y (D) se reduce a $w_*\ge P_2-K$. Esto importa: **con (15) era imposible alcanzar $0{,}3599$** para cualquier $K\ge0$, pues $\max_L (P_2-3K/L)/(1+L/2)\le P_2/{2{,}5}=0{,}01694<0{,}021929$. (D) sí lo alcanza.

**Números.** Con $k=3$: $(5P_2-3K)/6$. Para $K=1/38$ da $0{,}0221391>0{,}0219290$ ✔ ($<0{,}3599$). Para $K=1/37$ da $0{,}0217835>0{,}0216512$ ✔ ($<0{,}36$), margen $1{,}3\cdot10^{-4}$. Con $k=2$, $K=1/49$ se recupera $0{,}0219483$, consistente con B-171. Verifiqué que $k=3$ es el óptimo para $K=1/38$ ($k=2$: 0,016041; $k=4$: 0,021755).

**Reserva.** $K$ debe ser constante fija e independiente de $L$; lo es, porque $L$ sólo interviene en los pesos de la construcción de (C) y no en la definición de $J$. El error $o_L(1)$ exige fijar $k$ antes de $n\to\infty$; así está formulado.

## §6.2 — Coste de omitir productos pequeños

**Vale, con la cuenta siguiente.** El umbral $n^{0{,}75101}$ es el correcto para forzar $L_{pq}=1$: $t\log n\,(n/(pq)+1)\le n^{-0{,}00001}\log n+o(1)\to0$. La pérdida al omitir ternas con una pareja menor está bien mayorada por $L\sum(n/(pq)+1)$, pues el peso por pareja y posición es $\lambda_d(d-2)\le L$.

Reconstruí la integral. Con $a=u+y$, $b=u+z$, $(u+y)(u+z)\ge u(u+y+z)$, cambio $r=y+z$ (medida $r\,dr$) y el factor $1/2$ por parejas no ordenadas, resulta exactamente $\tfrac12\int_0^{x_0} r\,dr/(u(u+r))=(x-\log(1+x))/2$ con $x=x_0/u=0{,}01101/0{,}37=1101/37000$. La serie alternada truncada en $x^4/8$ es cota superior legítima; obtengo $b_0=2{,}170725\cdot10^{-4}<0{,}000217073$ ✔.

**El número 39.** Con $k=3$, $K=1/39$ y la cota conservadora $s>0{,}29105$ del control: $(5\cdot0{,}042355051-3(1/39+5b_0))/6=0{,}02193268$. Supera $0{,}0219323$ por $3{,}8\cdot10^{-7}$ y el umbral real por $3{,}7\cdot10^{-6}$ ✔. **Es la cifra más frágil de las cuatro propuestas**: una corrección al alza de $b_0$ de $1{,}5\cdot10^{-7}$ (o el uso de $s>0{,}291$ en vez de $s>0{,}29105$) rompería la comparación intermedia, aunque no necesariamente la conclusión frente al umbral real.

**Correcto que la hipótesis es más débil**: $J_1\le J$ porque se maximiza sobre subconjuntos más restringidos, y la construcción produce registros que cumplen ambas condiciones añadidas (productos grandes por omisión previa al traslado; unicidad por la poda con $L_{pq}=1$). El paso de Mertens a la integral doble es un límite $n\to\infty$ con región fija, suficiente para un $\liminf$.

**Reserva.** La ganancia es un intercambio, no una mejora dominante: se debilita la hipótesis a costa de $(2k-1)b_0$. La positividad para $k$ grande descansa en $P_2>3b_0$ ($0{,}0424$ frente a $0{,}00065$), con amplio margen ✔, pero el valor $\sim4(P_2-3b_0)/k$ tiende a cero.

## §6.3 — Separaciones reforzadas (E)

**Vale estructuralmente.** Comprobé: (a) $X=D\log n/\beta\approx n^{0{,}25233}$ y $Y=D\log n/t\approx n^{0{,}249}$ son más restrictivas que las separaciones ya exigidas ($n^{0{,}248}$ y $1/t$), luego (E) define una subclase de $\mathcal C_{\rm sep}$ y la hipótesis es más débil ✔; (b) la omisión de ternas con primos a distancia $<X$ cuesta $O_L(nXn^{-u})=o_L(n)$ usando $\sum_p 1/p^2\ll n^{-u}$ ✔; (c) la cota $\mathbb E G_p\ll\delta t(\alpha^2X/\log X+\alpha Y\pi(p)/p)\le c_D\delta\alpha$ sale con $\log X\asymp0{,}2523\log n$ y $\pi(p)/p\ll1/\log n$, de modo que **ambos términos son $\asymp D\delta\alpha$**, es decir $c_D=O(D)$; (d) (B) se aplica legítimamente sin exigir $\sup\mathbb E G_p=o(\alpha)$, que es justo el punto en que (14) no serviría.

La criba de Selberg auxiliar es correcta: $\lambda_1=1$, $|\lambda_d|\le d$, forma cuadrática $=1/G$ con $G\ge\frac14\sum_{r\le z}1/r$ (descontando no libres de cuadrados con $\sum_{j\ge2}j^{-2}\le2/3<3/4$), redondeo $O(z^4)=O(X^{2/3})$ y primos $\le z$ sumando $X^{1/6}$. Da $O(X/\log X)$ ✔.

El cierre de constantes es coherente: $\delta$ depende de $D,\xi$ y no de $L$, se fija con $3c_D\delta\le1/2$ y $\delta<\xi$ (compatible con $\delta=\min(\xi/2,1/(6c_D))$), y $k$ se elige al final; $K'=2K/\delta^3+(2k-1)b_0$ es la sustitución correcta en (D).

**Reserva.** Dado que $c_D\asymp D$, la pérdida $2K/\delta^3$ crece como $D^3$: el enunciado "mejora estricta de $1/e$" es cualitativo y, como el propio texto admite, no conserva el $1/39$. Además (E) obliga a masas $\lesssim0{,}125\beta/D$, de forma que la condición $s_C\le\xi\beta$ es casi vacua para $D$ grande; el análisis es consistente con ello porque el borrado reduce la masa retenida al mismo orden, pero conviene no leer $\xi$ como un parámetro libre efectivo.

## §6.4 — Densidades mayores con ancla mínima (F)

Es la propuesta con más piezas nuevas; la reconstruí entera.

**Lo que verifico correcto.** (i) El cobro determinista: el ancla es el primo **menor** de la posición libre, luego todos los demás aciertos de esa posición son mayores; si el ancla se conserva y quedan $d'$ aciertos conservados, los registros cobrados allí son exactamente $\binom{d'-1}2=B(d')$, y si el ancla cae no se cobra nada; sumando sobre posiciones trasladadas distintas queda $\le Z(A_h)$ ✔. (ii) La desigualdad clave $p^2qr\le q^3r\le n^T$ usa sólo $p<q$ ✔, y da $pqr\le n^T/p$, con $\sum_{j\ne0}\min(1,(n^T/(pH|j|))^2)\ll n^T/(pH)$ y $\sum_p 1/p=O(1)$: el coste con tres modos no nulos es $n^{T+o(1)}/H=n^{1-3\sigma-\eta+o(1)}=o(n\gamma^3)$ ✔. (iii) Con uno o dos modos, las cuarenta geométricas dan $n(Q^2/H)^{40}$, y $40(1-2v-\eta)>0{,}36>3\sigma$ exige $\sigma<0{,}12$: cubre $\sigma=0{,}10$ ✔. (iv) La factorización de §4 es válida ($A_0\ne0$, $p\nmid A_0j$, $l\in\{-1,0,1\}$ por $|a/p|+|b/q|+|c/r|\le3/2$). (v) El descarte de masas altas con $Z(A_h)\le(n/2+Q^2)S_h^2$ y $S_h\ll S_h-\gamma s_P$ en ese suceso cuesta $O(n\gamma n^{-u})=o(n\gamma^3)$ sii $2\sigma<u$ ✔; confirmo también la observación de que la vía trivial ($Z\ll n$ + Chebyshev) sólo cubriría $4\sigma<u$, es decir $\sigma<0{,}0925$, **insuficiente justo en la fila $\sigma=0{,}10$**. (vi) Nunca se necesita $N^2=o(n\gamma^3)$ —que sería falso, $N^2\approx n^{0{,}99}\gg n^{0{,}7}$—: (1) se usa en el perfil libre con error normalizado $O(n^{-0{,}01})$ ✔.

**La región omitida.** Con $x=v-a$, $y=v-b$, $q<r$, la condición $q^3r>n^T$ equivale a $3x+y<D_\eta=(4v-T)_+=3\sigma-0{,}02+2\eta$, con $0\le y\le x$. El triángulo $(0,0),(D_\eta/3,0),(D_\eta/4,D_\eta/4)$ tiene área $D_\eta^2/24$ (lo integré) y en él $ab\ge(v-D_\eta/3)^2$, con $v-D_\eta/3>u$ sii $D_\eta<3(v-u)=0{,}375$ ✔ (en $\sigma=0{,}10$, $D=0{,}28$). La cota por pareja $n/(qr)+1$ con ancla determinada es correcta.

**Los cuatro extremos** (recalculados): $\sigma=0{,}01$ → $0{,}02193103$; $\sigma=0{,}02$ → $0{,}02166092$; $\sigma=0{,}027$ → $0{,}00000164$; $\sigma=0{,}10$ → $0{,}00170059$. Coinciden con la tabla ✔, y las consecuencias declaradas se sostienen frente a los umbrales reales ($0{,}0219290$ y $0{,}0216512$).

**Reservas.** La fila $\sigma=0{,}027$, $d_0=24$ tiene margen $1{,}6\cdot10^{-6}$ y **exige la cota $s>0{,}291054$**: con la cota $s>0{,}291$ de B-171 el valor sale negativo. La fila $\sigma=0{,}01$ supera su umbral por $2{,}0\cdot10^{-6}$. Ambas son correctas pero no toleran ninguna corrección al alza de la pérdida. Señalo una holgura disponible y no usada: mayorar $1/(ab)$ por su valor en el vértice peor cuesta ~5 % (en $\sigma=0{,}027$ el centroide da $ab\approx0{,}2367$ frente a $0{,}2253$); integrar exactamente $\iint da\,db/(ab)$ ganaría $\approx3\cdot10^{-5}$ en $w$, veinte veces el margen actual. Recomiendo hacerlo antes de apoyar cualquier decisión en esa fila.

## Condiciones que impiden usar estas conclusiones

1. **Todo es condicional.** Ninguna de las cuatro propuestas produce un resultado incondicional sobre $\varepsilon_n$. Siguen abiertos: la existencia de familias de listas con (13) o con su variante $\gamma$, y cualquier tope $J(C)=O(n\beta^3)$ o $J_1(C)=O(n\beta^3)$. Mi dictamen no aporta evidencia de que esos topes sean alcanzables ni de que sean falsos.
2. **Cuantificador sobre rotaciones.** Las hipótesis de §§6.1–6.3 han de entenderse con una familia de rotaciones *prefijada por tamaño*; el §5 del propio B-182 muestra que un tope uniforme sobre todas las rotaciones es ilusorio, pues las coordenadas pueden adaptarse. Citar (D) sin ese cuantificador sería un error.
3. **Dependencia de premisas no reexaminadas aquí.** §§6.1–6.3 descansan por completo en (C)=(11) y en (A)=(1), y §6.2–6.3 modifican la construcción de (C); valido esas modificaciones, no la prueba base, que proviene de B-176 §5 y de B-182 §3.
4. **Fragilidad numérica.** Las cifras $1/39$ (§6.2) y las filas $\sigma\in\{0{,}01;0{,}027\}$ (§6.4) tienen márgenes de $10^{-6}$–$10^{-7}$. Son correctas con las cotas racionales declaradas, pero cualquier término de pérdida adicional las invalida. Las implicaciones cualitativas (mejora estricta de $1/e$ con $K$ o $\sigma$ en los rangos dados) son robustas; las cifras $0{,}3599$ y $0{,}36$ no lo son.
5. **No verifiqué huellas ni ejecuciones.** El `CONTROL_OK` y los SHA-256 citados quedan sin comprobación independiente por mi parte; el orquestador debe cubrir ese extremo.

## Dictamen por apartado

- **§6.1 (D): favorable.** Correcta y, a mi juicio, la aportación más valiosa: corrige una pérdida real de (15) y es lo que hace numéricamente alcanzables $0{,}3599$ y $0{,}36$ desde la hipótesis de §5. Números 38 y 37 confirmados.
- **§6.2: favorable con reserva numérica.** $b_0$ y el umbral $0{,}75101$ son correctos; el $1/39$ pasa por $3{,}7\cdot10^{-6}$ sobre el umbral real.
- **§6.3: favorable en estructura, sin valor numérico.** Las cotas de criba y de borrado se sostienen; la constante final depende de $D^3$ y no se conserva ninguna cifra.
- **§6.4: favorable con una recomendación.** La reconstrucción cierra, incluidos los límites $\sigma\le0{,}10$, $2\sigma<u$, $40(1-2v-\eta)>3\sigma$ y $D<3(v-u)$. Recomiendo afinar la integral de la pérdida antes de usar las filas 1 y 3.

**Primer paso siguiente sugerido.** Integrar exactamente la región omitida en §6.4 y rehacer la tabla con aritmética racional; en paralelo, aplicar (D) con $k$ óptimo a la hipótesis de §6.2 para tabular el peor $K$ compatible con $0{,}36$, que es la cifra con más holgura y por tanto el objetivo condicional más defendible.
