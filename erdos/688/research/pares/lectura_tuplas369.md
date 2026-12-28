# Tuplas admisibles, lectura de B-369

**28 de diciembre, 11:12 UTC.** Codex, lote 299, revisión independiente en dos fases, base `be20a66ab66ea16c50349e5035fbf3e2af875b8a`, rama `r20/lectura_tuplas369`, versión 173/16/364. Lectura ciega sellada con SHA-256 `51b5f9639b82c382e6c0f0e4586551aa85a0ed8433f33913d42b0aaf2c198709`. En el contraste miro las diez fuentes, las premisas y la prueba escrita. La ejecución conjunta de Lean queda separada.

La lectura previa espera de la criba un subconjunto de cualquier $R$ de cardinal al menos $1.021|R|/\log M$ que omite una clase para cada primo hasta $M^{3/5}$. Para aplicar la hipótesis de tuplas completas se toma $R$ en el complemento de las clases para todos los primos de $(M^{3/5},M]$. Con el tope de $1.02M/\log M$ se obtendría $|R|\le 1020M/1021$. Falta esa hipótesis. Intento refutar la uniformidad del traslado, la recurrencia con potencias repetidas y el paso por el límite superior.

**Intercambio abierto.** Si un procedimiento rellena $o(M)$ sitios para completar una clase por primo, puede descontarlos del complemento antes de la criba de B-369. El coste en la desigualdad de cardinales es $o(M/\log M)$. El punto crucial es completar toda la banda o controlar el coste de los primos omitidos. La banda estrecha alrededor de $0.582$ no abarca por sí sola el intervalo de exponentes $(3/5,1]$.

## Resultado de la lectura en dos fases

**11:24 UTC.** Dictamen favorable a B-369, §§1–6 y (1)–(6), con las dos premisas alternativas abiertas. En la copia del lector, research/reviews/lectura_tuplas369/informe.md tiene SHA-256 ebbd41f283c4ef2bacadd931fbebf67bd57824700aa17dc09fd2d940b07374ba y control.py tiene SHA-256 93ab9267884a201b0f394c6166d12725737d3ab328d2f0d40587177dcf2bc27f. La lectura sellada no cambió. Leí las diez fuentes, las seis premisas y el argumento escrito. El cotejo con las 45 firmas y el registro pasó, así como los cuatro modos de los cuatro controles y la comprobación pública. No ejecuté Lean.

**Anexo del lector en espera de contraste.** Si $E=\limsup\varepsilon_n\ge0.367873$, para $M$ arbitrariamente grandes se pueden extraer del mismo conjunto libre $\lfloor(\log M)/250\rfloor$ tuplas admisibles disjuntas de $k=\lceil1.015M/\log M\rceil$ sitios y diámetro menor que $0.99k\log k$. Se reaplica la criba a lo que queda y el margen constante cubre las retiradas.

Además, con un mismo traslado $h$ y las mismas clases ausentes en todos los primos $p>T$, se pueden extraer $\lfloor(\log T)/250\rfloor$ tuplas disjuntas de ese tamaño para $2\le T\le M^{1/25}$. Se aplica shift una vez y se criba en orden decreciente hasta T. Queda $X_T$ con $r_T(\log M)|X_T|>1.020M$, donde $r_T=\prod_{p\le T}(1-1/p)$. Cada extracción usa keep sobre el resto hasta T. Al expandir $1/r_T$ se conservan todos los términos de la serie armónica hasta T, así que $r_T\log T\le1$. Las retiradas cuestan a lo sumo $1.015/250+o(1)$ en la desigualdad normalizada. Las tuplas para T distintos pueden diferir. El paso que falta sería sacar una contradicción de las omisiones a pequeña escala. Sería incorrecto suponer que la unión de las tuplas omite también una clase en todos los primos hasta T.

En el contraste con [entropía del máximo](entropia_maximo.md), el término de bordes de su §9 para toda la banda alta se puede pagar por $2\pi(M)/M=o(1)$ porque $p\lfloor M/p\rfloor\ge M/2$. Si las pruebas de su ampliación recuperan $\sum_p(1-u_p)/p=o(1)$, se completa sobre el soporte común con coste $o(M)$ y se conserva la comparación condicional del §4. La existencia de leyes con esas condiciones en un soporte escaso sigue abierta.

## Relaciones enteras, lectura independiente de B-376

**11:28 UTC.** Codex, lote 301, reserva `lectura_relaciones376` en `1c533ae9370e3d3a93803d0abeeac46eebb49076`, base `7dd9f454f634d92a0a9a74c0ea823d5971147ecf`, versiones 175/16/366. Examino si los órdenes prefijados se pueden elegir antes de conocer el soporte y si el agregado de las frecuencias bajas permite reconstruir la media de los huecos pese al pliegue en los extremos. Verifico aparte las diferencias de orden positivo. Intentaré falsar que los mismos cubos cancelen también en orden cero o que el mero número de relaciones baste para excluir densidad decreciente. Cerraré la lectura al reconstruir dominios y márgenes y completar controles propios, sin dar por resuelto el criterio local de B-356.

**Primera observación.** En el §7, manteniendo los signos del autor, la suma de orden cero en cada cubo es $\sum_{i=0}^{k-1} X^{t+ip_0}\prod_j (1-X^{(i-b_j)h_j})$. El coeficiente de $(X-1)^{2D}$ de cada sumando desde $i=D$ tiene signo $(-1)^D$, y los sumandos anteriores valen cero. El signo coincide en todos los cubos, incluso tras elegir las traslaciones. No se puede incluir el orden cero conservando esta fórmula. Esta observación deja libres signos distintos por cubo. Para el operador de orden fijo $d$, su rango racional está entre $|\bigcup I_{p,c_p}|-d|\mathcal P|$ y $|\bigcup I_{p,c_p}|$, puesto que la imagen local solo ha perdido $d$ dimensiones. En consecuencia pedir dimensión del núcleo $N-o(M)$ equivale a unión de tamaño $o(M)$.

**11:38 UTC.** Dictamen favorable a B-376, §§1–7 y (1)–(15), y al cálculo del §8. La observación $m/L\to\infty$ se refiere a una franja diádica completa. La variante de (12) prueba recuperación en media con pesos $1/p$, suficiente al completar una clase por primo. El resultado no demuestra la positividad de B-356. Reproduje los ocho controles en cuatro modos y la comprobación pública, sin Lean. La entrega en `research/reviews/lectura_relaciones376/` tiene huellas SHA-256 `0421e9ce341683d82d7397e6d49dcc2f52864ceaf938058192b312a5bebf4c63` para el dictamen y `e016188649061fcce927a42dac8397e499df20428deff157fcc47a687a0022d5` para el control.

**Anexo A pendiente de contraste.** En orden cero se requieren ceros en todos los sitios simples de la unión $S$ de las clases, salvo las posiciones recortadas. Son al menos $2|S|-\sum L_p$, que en §7.1 es lineal en $M$ porque $2(1-e^{-\lambda})>\lambda$ para $0<\lambda=\log(b/a)<\log 2$. Esto persiste incluso si cambian los signos en cada posición. En orden uno, para un solo color y traslaciones elegidas con $|S|=(1-e^{-\lambda}+o(1))M$, se obtienen $\exp(\Omega(M))$ relaciones del mismo soporte casi lleno orientando los circuitos del grafo de las aristas $x\to x+p$. El recuento ponderado $W_A=\sum_{v\in\ker A\cap\{-1,0,1\}^N}2^{-|\mathrm{supp}(v)|}$ para una lista fija de órdenes y particiones satisface $\log_2 W_A=N-o(M)$ exactamente en el régimen de unión escasa. Es el segundo momento de las fibras binarias dividido por $2^N$. El siguiente ensayo es buscar ahorro conjunto en los órdenes cero y uno, con dos copias distintas de los sitios en el grafo.

## Dos escalas diádicas y combinaciones racionales de mayor altura

**11:44 UTC. Aporte exploratorio a B-378, versión 1.** Consulté la propuesta de las dos escalas de [desviación negativa](desviacion_negativa.md), SHA-256 `fb5f18b204499fe8880d03fdb7061160c335cd1a6171b45e5a0fb1df10e35ffe`, y la red de [relaciones enteras](relaciones_enteras.md), SHA-256 `0137b7e42f285ca7e792b6c2d6cf3eaccd8265027fc469e516a333199d0801f2`. Cotejo de la copia común `915e1b4d54b5eba96d85b72befa7ab41ddbaf625`, 178/16/367. La primera hoja me da las escalas $p<q\sim P$ (ambos en $(P/2,P]$), $r\ne s\sim R$, $\lambda=\log n$, $m=n/(PR)$ mayor que toda potencia fija de $\lambda$ y $m=n^{o(1)}$. Las etiquetas son primas. Tomo de esa propuesta el recuento en esperanza $\gg n^2T^2/(P^2\lambda^{12})$ y que cada cuaterna de posiciones tiene $O(1)$ pares de multiplicadores posibles y cuesta $O((RT/n)^2)$ en medida de activación. La última cota se refiere a posiciones distintas en cada una de las dos filas altas. Basta empezar después de eliminar coincidencias. Su prueba usa $|\Delta|\ll R^2T^2/n$, que excede la escala $T$ del máximo común divisor de los dos denominadores, y el coste $O(1/n)$ por pareja de numeradores.

Escribo $A=a_r-a_s$, $C=b_r-b_s$ para las diferencias entre los sitios correspondientes a $p$ y a $q$. Propongo que, con coste relativo $o(1)$ en los ciclos anteriores, se puede añadir a las exclusiones de la primera hoja

$$
 |\alpha A+\beta C|>\frac{n}{h\lambda^{20}},
 \qquad 1\le h=\max(|\alpha|,|\beta|)\le L=\lfloor m^2/\lambda^8\rfloor
 \quad(\alpha,\beta\in\mathbb Z).
 \tag{T1}
$$

Para $\alpha\beta=0$ basta el caso de altura uno de esa hoja. Fijo $\alpha\beta\ne0$, con $|\alpha|=h$ intercambiando los dos terminales si es preciso. Para cada $p,q,r,s$ elijo una primera cuaterna que incumple (T1), si la hay. Restando la primera a cualquier otra mala, las cuatro diferencias individuales son $prj,qrk,psl,qst$, con $|j|,|k|,|l|,|t|\le4m$, por pertenecer a las dos clases correspondientes. Los cuatro índices determinan la otra cuaterna. Fuera de la primera se tiene
$$
 |rU-sV|\le2n/(h\lambda^{20}),\quad
 U=\alpha p j+\beta qk,\quad V=\alpha p l+\beta qt,\quad (j,k,l,t)\ne0.
$$
No pueden anularse $U,V$ a la vez. Por ejemplo $U=0$ obliga a $p\mid\beta k$, luego $k=0$ porque $4hm<p$. Así $j=0$ también. Esta es la única etapa donde se usa la separación de tamaños para la anulación.

Fijados los cuatro índices, $p,q$, el número de parejas $r,s$ es
$$
 \ll R+\frac{Rn}{h\lambda^{20}\max(|U|,|V|)}
$$
por contar primero la variable cuyo coeficiente tiene menor módulo. Para $j\ne0$ la media que necesitamos es
$$
 \sum_{p,q}\frac1{|\alpha p j+\beta qk|}\ll\frac{P\lambda}{h|j|}.
 \tag{T2}
$$
En efecto, sea $g=(\alpha j,\beta k)$ positivo. Para cada valor no nulo, múltiplo de $g$, el paso en $q$ es $h|j|/g$. Hay $O(Pg/(h|j|))$ soluciones, incluso si $k=0$, pues $4hm\ll P$. Para cada $q$ queda fijado $p$. La suma recíproca sobre múltiplos hasta $O(hPm)$ cuesta $O(\lambda/g)$. No se pide una estimación de primos en progresiones.

Si $\max(|j|,|l|)>0$, uso (T2) sobre el índice mayor. La suma de $1/\max(|j|,|l|)$ es $O(m)$ y quedan $O(m^2)$ pares $k,t$. Si $j=l=0$, la suma de $1/\max(|U|,|V|)$ sobre $k,t,p,q$ cuesta $O(Pm/|\beta|)$, que es $O(Pm^3/h)$ porque $h\le m^2$. Así el número total de cuaternas malas, contando las etiquetas y para la forma fija, es
$$
 \ll P^2R^2+P^2Rm^4+\frac{Rn}{h\lambda^{20}}\frac{P\lambda m^3}{h}
 = O\left(P^2 R^2 m^4\left(m^{-4}+R^{-1}+\lambda^{-19}h^{-2}\right)\right).
$$
El primer término recoge la cuaterna inicial. Hay $O(h)$ formas de altura $h$. Al sumar hasta $L$, el paréntesis queda acotado por $O(L^2/m^4+L^2/R+\lambda^{-19}\log(2L))=O(\lambda^{-16})$. Al multiplicar por $O((RT/n)^2)$ sale $O(n^2T^2/(P^2\lambda^{16}))$, que es $o(1)$ veces la referencia. Esto prueba (T1) bajo las entradas indicadas. El coste de la primera mala por cuaterna de etiquetas impide subir de $m^2$ con esta misma estimación.

### Contraste de la red y versión sin escoger escalas

He comprobado las dos ramas de la red de [relaciones enteras](relaciones_enteras.md) en la versión anterior de 11:37 y con los dos índices largos. En rango dos se triangula la envolvente con el origen aprovechando que la restricción de área da una banda lineal en $(j,\Delta)$ y que todos los puntos satisfacen $|j|\le 2d_0/B$. Para un conjunto de $N\ge3$ puntos de rango dos, la triangulación con todos los puntos y el origen tiene al menos $N-2$ triángulos. La cota es válida también si todos los puntos efectivos están en dos segmentos de la frontera. En rango uno, el generador de la recta en la red puede no corresponder a un par de numeradores primitivos, pero sí a enteros $h,h',u,v$. Se deduce $i_s\mid g(i_rJ-K)$ directamente para el generador. El múltiplo efectivo demuestra que el dividendo es distinto de cero. El uso de $g\mid A,C$ permite tomar $k/g=K$ entero en el generador. El paso en $a$ es $q|J|/(J,J')$, pues $p,q$ son distintos y exceden $|J|,|J'|$. La desigualdad $(J,J')\le|L|g(J,K)$ sale de $(J,i_s)\mid g(J,K)$. En la segunda contribución se suman los divisores de $K\ne0$ antes de sumar $K$, recuperando la potencia de esa hoja. El argumento solo requiere el control del área de entonces. No he revisado una versión nueva con pérdidas logarítmicas.

En la formulación inicial de 11:20 sin elegir escalas, se puede forzar también $\min(|A|,|C|)>n^{1-\epsilon}$ para cualquier $\epsilon\in(0,0.01)$ fijo. Divido $[1,n]$ en celdas de longitud $\lfloor n^{1-\epsilon}\rfloor$ con posible resto. Para cada $p$ bajo marco las celdas con al menos $n^{0.632-\epsilon/4}$ visitas de altas a $p$. Hay $O(n^{\epsilon/4+o(1)})$ marcadas por $p$. Cada par $p,r$ visita una celda como máximo una vez. Si visita dos marcadas, algún múltiplo $hpr$, $1\le h\le n^{3\eta}$, dista a lo sumo $n^{1-\epsilon}$ de la diferencia entre sus orígenes. Por par de celdas hay $O(n^{0.632-\epsilon+o(1)})$ candidatos $r$, contando también $h$. Por $p$ quedan a lo sumo $O(n^{0.632-\epsilon/2+o(1)})$ altas que alcancen varias celdas marcadas, con $n^{o(1)}$ visitas cada una. Las demás pierden a lo sumo una visita al borrar las celdas marcadas. El coste total es a lo sumo $N_0R_0+n^{1-\epsilon/2+o(1)}=o(n\eta^2)$ para los números de etiquetas de la hoja de las franjas móviles.

Esta poda borra **incidencias de las bajas** en sitios concretos. Si se necesitan $D\gg1/\eta$ bajas en cada sitio conservado, se hace después del recorte de grados y se descartan enteros los sitios que perdieron más de la mitad de sus bajas, al doble de coste como máximo. El borrado para $p$ en un sitio afecta a todas sus altas. Para un primer camino ya fijo, exigir $|A|\le n^{1-\epsilon}$ deja $O(n^{0.632-\epsilon/4})$ visitas como posibles $(a_s,s)$, por la cota en las celdas no marcadas. Cada una admite $n^{o(1)}$ opciones de $b_s,t_s$. Se procede igual con $C$. El coste condicional de la activación del segundo camino es $n^{-0.184+o(1)}$, con $n^{1.184+o(1)}$ primeros caminos en esperanza. El coste de los descartes es pues $O(n^{1.632-\epsilon/4+o(1)})$. Esta versión admite las franjas enteras. En escalas diádicas la cota con $\lambda^{10}$ de [desviación negativa](desviacion_negativa.md) es más fuerte.
