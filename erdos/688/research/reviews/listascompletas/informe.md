# Revisión matemática independiente · B-133 (R133)

Revisor: trabajador de revisión ciega, familia Claude (Opus 5). Fecha 2026-12-26. Tiempo empleado: unos 55 minutos.

## Paquete y digest

Directorio de evidencia: `/workspace/Erdos688/.jobs/revision_listascompletas/`.

Digest exacto del manifiesto cotejado:

```
sha256(SHA256SUMS) = 9d2b6e4bb76ccc4f97eb9ed8c6752c02b6ee6bd2e630b79983af47b33fec7f68
```

Coincide con el digest indicado en el encargo. `sha256sum -c SHA256SUMS` da `OK` en los trece ficheros del manifiesto, incluidos `paquete/informe.md` (`fe76063c…`), `paquete/verificar.py` (`aa246309…`) y `paquete/gate0_receipt.json` (`8026c1e4…`). No he modificado nada de lo recibido.

Entradas leídas: `enunciado.txt`, `documentacion.txt`, `originales.txt`, `aristascoste-alcance.md`, `aristascoste-informe.md` (premisa admitida), `paquete/informe.md` completo, `paquete/verificar.py`, `paquete/gate0_receipt.json`, la guía `.agents/skills/blind-review/SKILL.md` y el original `gt.pdf` (sha256 `4cc772cf…`, coincide con `originales.txt`) mediante `pdftotext`.

Primer veredicto, escrito antes de abrir el verificador, la premisa B-114 y el original de Green y Tao: [`primer-veredicto.md`](primer-veredicto.md), sellado a las 2026-12-26T08:37:13Z.

## Puertas ejecutadas

1. `verificar.py --self-test` (ejecutado con `python3 -I` desde fuera del directorio del paquete): `VIOLATION: color que debía permanecer inactivo 6950369`, código de salida 10. El control adversario detecta la diferencia inactiva plantada. Correcto.
2. `packet_gate.py run --script …/paquete/verificar.py --out research/reviews/listascompletas/recibo_revisor.json --timeout 10 --mem 2G`: `RESULT: PASS`, `exit_code 0`, `wall 0.919 s`.
   * `stdout_sha256` de mi recibo = `1ac733b0d369d14cababd51d81582abd8f3a2ef473f3504924ac39d717d6cce3` = el del recibo congelado. Coincide.
   * `script_sha256` = `aa246309636ee0beedbf54d637cedd03ff39c9712a0ffcc36706dfd59f25675e` = el del recibo congelado y el del manifiesto. Coincide.
3. `packet_gate.py check --packet-dir …/paquete --strict-warnings`: `RESULT: PASS (0 error(s), 0 warning(s))`; comprobó el lint del verificador y el recibo; `constants` omitido por no haberse suministrado `constants.json`.

Ninguna puerta quedó pendiente. Las puertas no dicen nada sobre validez matemática.

## Comprobación del enunciado antes de atacar la prueba

El enunciado de §1 es autocontenido y no es vacuo.

* `G(n)` es la brecha de integralidad del problema de cobertura máxima con una clase por primo de $(n/2,n]$. Como $2p>n$, cada clase contiene a lo sumo dos puntos de $[1,n]$, de modo que el objeto es el que las definiciones describen.
* `M(N)` es exactamente el tamaño máximo de un conjunto tricolor libre de sumas en $[N]$ (equivalente al emparejamiento inducido de Ruzsa y Szemerédi). La dirección $\Leftarrow$ del bi-condicional obliga a $u_i+v_i=w_i$, que es lo que luego se usa en los ciclos. La definición admite coincidencias de valores entre listas distintas, menos restrictiva que la de B-114, lo cual es la dirección correcta para que (2) se aplique.
* No vacuidad: tomando un conjunto de Behrend $B\subseteq[N/2]$ sin progresiones de tres términos y $u_i=v_i=b_i$, $w_i=2b_i$, se obtiene $M(N)\ge N\exp(-c\sqrt{\log N})$. Con el teorema del paquete esto da $G(n)\gg n\exp(-C\sqrt{\log n})$, muy por encima de cualquier $n/(\log n)^A$ y por debajo de la cota trivial $G\le 2Q$. El enunciado describe, pues, un fenómeno real y la construcción no es hueca.
* Alcance: `G(n)` **no** es $\epsilon_n$ ni ninguna de las cantidades de `enunciado.txt`. El propio informe lo dice en la línea 161 («Se trata de un problema auxiliar de redondeo»). Correcto y bien declarado.

## Conclusiones por sección

### §1. Enunciado, cambio de tamaño y consecuencia

Rehecho de forma independiente.

* $K<2(N/s)(\log N)^7$ por ser la menor potencia de dos, luego $n=2000KN<4000(N^2/s)(\log N)^7$: la segunda mitad de (1) es correcta. Hace falta $(N/s)(\log N)^7\ge1$, cierto por $s\le N$.
* $\log N\le\log n\le3\log N$ para $N$ grande: correcto con la cota anterior.
* $G(n)/n\gg (s/N)^2/(\log N)^{12}$ sale de multiplicar las dos partes de (1). Correcto.
* Directa ($G\Rightarrow M$): $(s/N)^2\ll(\log N)^{12}\exp(-b(\log N)^\alpha)$, luego $s/N\le\exp(-b'(\log N)^\alpha)$ para todo $b'<b/2$ y $N$ grande. Correcto, con constante distinta como se declara.
* Inversa ($M\Rightarrow G$): $G\ll Q^{9/11}(n\exp(-b(\log n)^\alpha))^{2/11}\le n\exp(-\tfrac{2b}{11}(\log n)^\alpha)$. Correcto.
* Versión $O_A$: directa con $A\mapsto(9+2A)/11$, inversa con $A=2A'+12$. Correcta.
* Deducción de (2) desde B-114: con $\kappa(t)=(t/3)^2(t/9)(t/72)^2=t^5/419904$, que es en efecto un múltiplo positivo de $t^5$, y $\lceil16/\eta\rceil\le18/\eta$ (válido porque $\eta\le2$), la cota de B-114 §1 da $r\ge c\,\eta\cdot\eta^{5/2}\cdot\eta^{2}\,Q=c\,\eta^{11/2}Q$. El exponente $11/2$ es el correcto. Despejando $\eta$ contra $M(n)\ge r$ sale exactamente $G\ll Q^{9/11}M(n)^{2/11}$. Los triples de B-114 viven en $H\times P\times H\subseteq[n]^3$, así que usar $M(n)$ (y no $M(Q)$) es legítimo y además conservador por monotonía de $M$. $\eta\le2$ se justifica con $G\le m\le\pi(n)\le2Q$. Correcto.

Conclusión de la sección: sin objeción.

### §2. Cinco familias de primos

* Formas $\psi=(p,\,p-h_1,\,p-2h_1,\,p-h_2,\,p-2h_2)$: $t=5$, $d=3$, rango 3, coeficientes acotados, ningún par afínmente dependiente. $\operatorname{codim}\dot\Psi(\mathbb R^3)=5-3=2$.
* Cotejado contra el original: el corolario 1.7 de Green y Tao (arXiv math/0606088v2, p. 10 del PDF local) dice literalmente que la conjetura generalizada de Hardy y Littlewood es cierta para sistemas de complejidad a lo sumo 2 y, «thanks to Lemma 1.6», para todo sistema sin dos formas afínmente dependientes con $\operatorname{codim}(\dot\Psi(\mathbb R^d))\le2$. La frase del informe «el corolario admite codimensión dos» reproduce exactamente esa hipótesis. El corolario es **incondicional** en esta versión (GI(2) y MN(2) ya estaban resueltas), de modo que no hereda condicionalidad.
* La conjetura 1.4 ya está enunciada para recuentos de primos, con $\beta_\infty=\operatorname{vol}_d(K\cap\Psi^{-1}(\mathbb R_+^t))$ y error $o(N^d/\log^t N)$. Aquí las cinco formas son positivas en la caja, $\beta_\infty\asymp n^3$ y el error es dominado. La cota $\gg n^3/(\log n)^5$ es correcta.
* Positividad del producto singular: el punto $(1,0,0)$ hace valer 1 a las cinco formas módulo cualquier $l$, luego $\beta_l>0$ para todo $l$ (he comprobado también a mano $\beta_2=4$). El lema 1.3 del original da $\beta_l=1+O(l^{-2})$ bajo «no dos formas afínmente relacionadas» y por las desigualdades de Bonferroni, que es justo lo que dice el informe. Producto convergente y positivo. Correcto.
* El párrafo sobre potencias primas propias es redundante, porque el corolario 1.7 se aplica vía la conjetura 1.4, que ya cuenta primos y no $\Lambda$. No es un error; la cota $O(n^{5/2}(\log n)^6)$ que se ofrece es además holgada.
* Pigeonhole: $O(n^3)$ claves, $\gg s\,n^3/(\log n)^5$ pares (terna, índice), clave e índice determinan la terna, luego $g_0\gg s/(\log n)^5\gg s/(\log N)^5$. Correcto.
* Separación: los cinco desplazamientos distan $\ge0{,}002n$ (el mínimo se da en $|0-h_1|$), y $|p_i-p_{i'}|\le KN=0{,}0005n$, luego los $5g_0$ primos son distintos. $A\in[0{,}6215n,0{,}623n]$, las cinco ventanas de semianchura $KN$ son disjuntas y caen en $[0{,}601n,0{,}6235n]\subset[0{,}60n,0{,}625n]$, dentro de $(n/2,n]$. Correcto.
* El énfasis en que no se impone ninguna congruencia al recuento es acertado y necesario: la condición $p\equiv A \pmod K$ no se exige, se absorbe en la clave.

Conclusión: sin objeción.

### §3. Poda por potencial, grados y coloreo

* El desplazamiento $c$ queda determinado por $q$ porque $|K(w_k-u_i)|\le KN$ es menor que la mitad de la separación entre centros. Correcto.
* Lema clave («un primo de $S$ nunca tiene representación no diagonal»): $A+c+Kv_b=A+c'+K(w_k-u_i)$ fuerza $c'=c$ y $u_i+v_b=w_k$, luego $i=b=k$. Correcto, y es exactamente lo que impide que los colores de ciclo adquieran aristas extra. Nótese que vale para todo $b\in J_0$, así que los índices podados caen en $V$, consistente con el recuento de §6.
* Potencial: $r_q\le g_0\le N$, $\log(1+N^2)\le2\log(2N)$, $|T|\le15N$, luego $\Phi\le30N\log(2N)$. La caída por borrado es $\sum_q\log\frac{1+r_q}{1+r_q-d_q}\ge\sum_q\frac{d_q}{1+r_q}\ge\sum_q\frac{d_q}{2r_q}=L_j/2>B/2$, usando $\log(a/b)\ge(a-b)/a$. Número de borrados $<60N\log(2N)/B=0{,}3g_0$, luego $g\ge0{,}7g_0\ge g_0/2$. Correcto, con margen.
* Grados: $\mathbb E D_j=L_j\le B$ con indicadores independientes, $\mathbb E e^{D_j}\le e^{(e-1)B}$, Markov da $\Pr(D_j>4B)\le e^{-(5-e)B}\le e^{-2B}$, y $B\ge200\log(2N)$ (porque $g_0\le N$) basta para la unión sobre $\le N$ índices. Correcto.
* Coloreo voraz de aristas con $2\Delta-1\le8B-1$ colores, más partición por $c$: $O(B)$ grupos con índices disjuntos. Importante y correcto que el multigrafo sea **no dirigido**: así, dentro de un grupo, los $2m$ extremos son distintos, lo que impide que una pareja $(i,k)$ y otra $(k,i)$ caigan juntas y generen un cruce con índice repetido, que sería un color de $S$. El informe lo cubre con «por la disjunción de los índices … incluso cuando se toma la propia pareja».
* $B=O((N/s)(\log N)^6)$ y $K\ge(N/s)(\log N)^7$ dan $B=O(K/\log N)=o(K)$. Correcto.

Conclusión: sin objeción.

### §4. Grupos de puntos y ciclos

* Para $i$ fijo, las cuatro diferencias entre mitades son $p_i$, $p_i-h_j$ (dos veces) y $p_i-2h_j$, usando $u_i+v_i=w_i$. La matriz del informe es la correcta.
* Para $i\ne k$ la diferencia es $A+c+K(w_k-u_i)$ con $|w_k-u_i|\le N-1$, cae en una ventana y, si es prima, está en $T$; por el lema de §3 está en $U$, nunca en $S$ ni en $V$.
* Diferencias dentro de una misma mitad: a lo sumo $0{,}06n<n/2$, no son primos altos. No se dice explícitamente pero se sigue de los intervalos declarados.
* Posiciones: con $z\in[n/10,n/10+K]$ salen $[0{,}09n,0{,}13n]$ y $[0{,}68n,0{,}74n]$ como se afirma. Distinción de puntos por inyectividad y $KN<h_j$. Correcto.
* Grupos de representantes: cruces siempre con $k'\ne i$, luego en $U$. Correcto.
* La observación de que los cuatro puntos de un ciclo pueden usar hasta cuatro residuos (porque $K\nmid h_j$ en general) está bien hecha y es la que obliga a $|X|,|Y|\le2$ en §5.3.

Conclusión: sin objeción.

### §5. Parejas para los primos ajenos a las ventanas

* **5.1.** El recuento de primos de $P_n$ con residuo en $R$ es $o(n/K)$: la criba con $W$ impar es correcta porque $\gcd(K,W)=1$ y una clase módulo $K$ recorre ciclos completos módulo $W$; el término $O(W)$ es $o(n/K)=o(2000N)$ para $W$ fijo y $N\to\infty$; después se hace $\varphi(W)/W\to0$ por Mertens. El orden de los límites está bien puesto. Excluidos $o(n/K)(4K+1)=o(n)<0{,}01n$ candidatos, existe $D_0$.
* Separación geométrica de 5.1: puntos bajos $\le D_0/2+1\le0{,}01n+1$, altos $\ge0{,}99n$; contra bajos $<0{,}30n$ y altos $>0{,}65n$ ajenos, las diferencias entre mitades son $\ge0{,}64n>0{,}625n$, fuera de $T$. Rehecho, correcto. También está fuera de $T$ la diferencia con los puntos aislados de §6.
* **5.2.** $q\in T$ equivale a estar en $\bigcup_{c\in C_r}J_c^*$; los grupos por componente del complemento y por clase módulo $2K$ son $O(1)$ (a lo sumo unos 60). El error de redondeo es constante en el grupo porque $q-q'\equiv0\pmod{2K}$ implica que los objetivos $(n-q)/2$ difieren en un múltiplo de $K$. El cruce $y_p-x_q=(p+q)/2$ tiene residuo $r$ y queda, por convexidad, en la misma componente, luego no está en $T$. Argumento correcto y elegante; he verificado el paso de residuos ($p=q+2Km\Rightarrow(p+q)/2=q+Km\equiv r$).
* Desigualdades $x_q>D_0/2+1$, $y_q<n-D_0/2$, $x_q<0{,}30n$, $y_q>0{,}65n$: rehechas, correctas para $K>2$.
* **5.3.** Cada grupo anterior prohíbe $O(1)$ residuos (he contado a lo sumo unos 48 con $|X|,|Y|\le2$ y $|R|\le5$), hay $O(1+B)=o(K)$ grupos, luego siempre queda $b$. $|X_0|,|Y_0|=o(K)$. Las prohibiciones cubren coincidencias en la misma mitad y diferencias de residuo en $R$ entre mitades de grupos distintos, en ambos sentidos, que es exactamente lo necesario porque todo elemento de $T$ tiene residuo en $R$. Correcto.
* **5.4.** Las cuatro condiciones sobre $X,Y$ se comprueban una a una con las definiciones $X=Z\setminus(X_0\cup(Y_0-R))$, $Y=\complement((Z+R)\cup Y_0\cup(X_0+R))$: las cuatro salen. El suceso «$b\in Z$ y $b+h\notin Z+R$» depende de las monedas $\{b\}\cup(b+h-R)$, que son distintas precisamente porque $h\notin R$, y tiene probabilidad $2^{-1-|R|}\ge1/64$. La selección voraz conserva $\ge K/36$ valores con conjuntos de monedas disjuntos, porque $|D-D|\le36$. Chernoff a la mitad de la esperanza da $K/(36\cdot128)=K/4608$, y la unión sobre $\le K$ valores de $h$ se paga con $K\to\infty$ (cierto: $K\ge(\log N)^7$). Restando las pérdidas $o(K)$ queda $\beta=1/10000$ holgado. Todo correcto; las constantes cuadran exactamente con las escritas.
* Colocación: longitud de intervalo $\ge0{,}001n$, $\ge\beta K(0{,}001n/K-1)\gg n$ opciones, $o(n)$ excluidas por coincidencia (cada punto existente mata a lo sumo dos valores). $x_q\le0{,}55(n-q)<0{,}275n$ y $y_q\ge0{,}45n+0{,}55q>0{,}72n$, dentro de lo declarado, y $y_q\le n$. Correcto.
* Cobertura de casos: 5.1 cubre $n-q\le D_0$, 5.2 los de residuo en $R$ con $n-q>D_0$, 5.4 el resto. Ningún $q\in T$ cae en 5.1 porque $T\subset[0{,}60n,0{,}625n]$ da $n-q\ge0{,}375n>D_0$. No queda ningún primo alto sin tratar.

Conclusión: sin objeción.

### §6. Recuento de los óptimos

* $I_n(H)=\min(|H|,m+\nu)$ con $\nu$ el emparejamiento máximo **arcoíris** (aristas disjuntas en vértices y colores distintos). La demostración escrita es correcta. La he comprobado además por fuerza bruta exacta en 300 configuraciones aleatorias pequeñas ($n\le20$, subconjuntos aleatorios de puntos y de primos altos), sin ninguna discrepancia; el guion está en `/tmp/rev133/chk.py` y su resultado fue `trials done, mismatches: 0`.
* Cota $\nu\le3g+a$: los colores de $V$ no tienen aristas, los de $U$ y de $P_n\setminus T$ aportan a lo sumo uno cada uno, y los de $S$ a lo sumo $3$ por índice. Este último punto lo he rehecho: el $C_4$ tiene colores $p-h_j$ en una diagonal repetida, de modo que el único emparejamiento de dos aristas es $\{p_i,p_i-2h_j\}$ y exige $p_i$, compartido entre los dos ciclos del índice. De ahí $2+1=3$ y no $4$. Correcto.
* Alcanzabilidad simultánea: las $3g$ aristas de ciclo y las $a$ parejas propias son disjuntas en vértices. Con $m-\nu=2g+v$ primos libres y $|H|-2\nu=3g+v$ puntos libres hay puntos de sobra para los primos libres, así que se alcanza $m+\nu$. Correcto.
* Aristas accidentales: he verificado que solo importan las de color en $S$ o en $V$, porque cualquier otro color aporta a lo sumo una arista al emparejamiento haya las parejas que haya. La construcción solo excluye esas dos clases, y basta. Es una economía acertada y no una omisión.
* $F_n(H)=|H|$: el reparto es factible. Media unidad por arista de ciclo da uno a cada vértice; $p_i$ gasta $1/2+1/2$ entre los dos ciclos; $p_i-h_j$ gasta $1/2+1/2$ en **dos clases distintas** (correcto, porque $p_i-h_j\nmid h_j$); $p_i-2h_j$ deja $1/2$ libre, y las dos mitades sobrantes del índice cubren un punto adicional. El punto adicional no puede estar en la clase ya usada porque una clase de un primo $>n/2$ tiene a lo sumo dos puntos. Los $v$ primos de $V$ cubren los $v$ puntos restantes. Presupuesto total gastado $5g+a+v=m$, crédito $9g+2a+v=|H|$. Correcto.
* $F-I=g\ge g_0/2$, de donde (1). Correcto.
* La declaración de que estos $H$ no se identifican con huecos de los primos bajos es honesta y necesaria.

Conclusión: sin objeción.

### §7. Control finito

Reejecutado fuera del directorio del autor; salida idéntica byte a byte (`stdout_sha256` coincidente). He leído el programa entero.

Lo que el programa comprueba de verdad: la propiedad de emparejamiento aditivo de $(1,4),(1,31),(2,35)$; las cotas de caja para $A$, $h_1$, $h_2$; la criba completa de los 361034 primos de $(n/2,n]$; la partición $T=S\sqcup U\sqcup V$ con $|T|=61$, $|S|=10$, $|U|=4$, $|V|=47$; la unicidad de posiciones de **todos** los puntos mediante el vector `ocup`; el máximo de tres aristas arcoíris por índice por enumeración exhaustiva de subconjuntos; la holgura de masa $\sum_{p\in S}(2-\deg p)=2g$; y, con aritmética de enteros grandes sobre el mapa de bits, que ningún color de $V$ tiene arista, que cada color de $S$ tiene exactamente la lista prevista y que cada color de $U$ tiene alguna. El control negativo falla como debe. Las violaciones usan `SystemExit`, no `assert`, así que `-O` no las desactiva.

Lo que el programa **no** comprueba, más allá de lo ya declarado en el informe:

* $|R|=1$ en este ejemplo, porque $h_1=186K$ y $h_2=828K$ son múltiplos de $K$. No se ejercita el caso $|R|=5$, ni los conjuntos $X,Y$ de dos residuos de §4, ni la aritmética de prohibiciones de §5.3 con $|R|=5$.
* $K=128$ no procede de la fórmula asintótica (con $N=45$, $s=2$ saldría $K=2^{18}$), de modo que el ejemplo no vive en el régimen del teorema.
* No se ejercita nada de §3: con $g=2$ no hay poda, se toma una representación por $q$ sin control de grado ni coloreo, y se gasta una etiqueta por representante. La economía de etiquetas $O(B)=o(K)$, que es el punto delicado de §5.3, queda sin contrastar.
* El conjunto $X$ de §5.4 es un conjunto cuadrático explícito, no el aleatorio del argumento; se verifica que `opciones(h)` no es vacío (mínimo 18 de 128), no la cota de Chernoff.
* El «óptimo entero 722017» no se calcula por optimización: se define como $m+3g+a$ y el programa verifica los ingredientes estructurales que, por el argumento de §6, lo implican. Es razonable (una optimización directa sobre 361034 primos es inviable), pero conviene decirlo así.
* El bloque `potencial()` solo comprueba $2rd\ge d(r+1)$, es decir $r\ge1$, en 981 términos. La desigualdad que de verdad sostiene §3 es la logarítmica $\log\frac{1+r}{1+r-d}\ge\frac d{1+r}$, que no se comprueba. Es correcta de todos modos, la he verificado a mano.

Conclusión: el control es sólido para lo que dice contrastar, y las limitaciones están en su mayor parte declaradas en el propio §7.

## Hallazgos

1. [cosmético] §2: el párrafo sobre potencias primas propias es innecesario. El corolario 1.7 se invoca a través de la conjetura 1.4 del mismo artículo, que ya cuenta puntos con todas las formas primas, no una suma ponderada por $\Lambda$. Reparación: citar la conjetura 1.4 y suprimir el párrafo, o indicar que se recoge el paso ya hecho en el original. Comprobado contra el PDF: sí, el paso está hecho en el original.
2. [wording] §1, consecuencia: la segunda equivalencia, la de ser $O_A(N/(\log N)^A)$ para todo $A>0$, relaciona dos propiedades que ya se saben falsas. De Behrend sale $M(N)\ge N\exp(-c\sqrt{\log N})$, y la propia (1) traslada eso a $G(n)\gg n\exp(-C\sqrt{\log n})$. Igualmente, la primera equivalencia solo es informativa para $\alpha\le1/2$; para $\alpha>1/2$ ambas propiedades son falsas. Reparación: añadir una frase acotando el rango útil de $\alpha$. No afecta a la verdad de lo escrito; una equivalencia entre dos enunciados falsos sigue siendo cierta. Comprobado: sí.
3. [wording] §7: conviene decir que el óptimo entero del ejemplo es el valor que el argumento de §6 asigna a los datos verificados, no un óptimo calculado por el programa. Reparación: una frase. Comprobado: sí.
4. [cosmético] §7: la lista de limitaciones del ejemplo omite tres que son relevantes: $|R|=1$ en vez de $5$, la ausencia total de poda y coloreo de §3, y que la economía de etiquetas de §5.3 no se ejercita. Reparación: ampliar la frase final de §7. Comprobado: sí.
5. [cosmético, empaquetado] El informe cita `../../prior_work/listas-y-primos.md`, y `aristascoste-alcance.md` cita `../../reviews/truncacion/informe.md`, ninguno de los dos en el manifiesto. No he podido cotejar la nota de antecedentes; en su lugar he verificado la aplicación de Green y Tao directamente contra el original, que es más fuerte. Reparación: incluirlos en el manifiesto o retirar las referencias.
6. [alcance, no es defecto del argumento] La dirección (2) descansa por completo en B-114, admitida como premisa. El texto congelado de B-114 declara en su línea 3 «pendiente de revisión independiente» y en su §6 «no hubo revisión entre familias de B-114», mientras que el anexo `aristascoste-alcance.md` afirma que la revisión entre familias terminó sin objeción. La contradicción se explica si la revisión es posterior al congelado del informe, pero el paquete no lo deja claro y yo no he revisado B-114. Toda la mitad (2) de la equivalencia, y con ella la dirección $M\Rightarrow G$ de la consecuencia, hereda ese estado.

No he encontrado ninguna grieta en el argumento de (1), que es la parte original del paquete, ni en la deducción de la consecuencia.

## Veredicto final

**Sin objeción** al teorema y a la consecuencia tal como están enunciados, con los seis apuntes anteriores, ninguno de los cuales es un error ni una laguna reparable: son precisiones de redacción, de empaquetado y de alcance.

«Sin objeción» no es «correcto». En particular, (2) es correcta *dada* B-114, que yo no he revisado.

## Lo que no he comprobado

* La corrección de B-114. La he leído para verificar que (2) se deduce de su §1 con el exponente $11/2$ y con $M(n)$, y he comprobado esa deducción; no he auditado sus §§2 a 5 ni ejecutado su propio verificador.
* B-109, citado por B-114 §3, no está en el manifiesto.
* La nota de antecedentes `listas-y-primos.md`, no incluida; por tanto no he hecho ninguna comprobación de trabajo previo ni de novedad.
* Nada en Lean. El paquete no contiene ninguna declaración formal, y `enunciado.txt` es un esqueleto con `sorry` sobre otras preguntas, no sobre $G$ ni sobre $M$.
* Por disciplina de revisión ciega no he abierto `revision-2350.md`, `688.md`, `688_estado.txt`, `688_map.tsv` ni `195-serial.log`, pese a figurar en el manifiesto, para no leer el veredicto del autor, otras revisiones ni el historial del ítem.
* No he verificado por cálculo las constantes de Green y Tao más allá de la positividad del producto singular y de $\beta_2=4$; no hacía falta, porque solo se usa un $\gg$.
* No he intentado un contraejemplo computacional a (1) en el régimen asintótico: el menor $n$ del régimen real es astronómico y el ejemplo de §7 es, por construcción del autor, de otro régimen.
