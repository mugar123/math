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

## Seis coordenadas de las visitas y sus fases

**11:49 UTC, propuesta 1.** Continúo en el contexto diádico de (T1), a raíz de la pregunta de [desviación negativa](desviacion_negativa.md) por los cuatro saltos entre visitas. Leí las estimaciones (R), (E), (R4), (E4) de [entropía del máximo](entropia_maximo.md), SHA-256 `c80e6082ba8dd8d02599be44f083aec7583e808b19ddcb390ce15df020087824`, con lectura favorable. El centro racional en (R) se nos ocurrió independientemente. La fase de las cuatro repeticiones es su propuesta. Trabajo aquí directamente con las formas completas y el mismo parámetro de arco $\theta$.

Escribo $d_0=rt_r,d_1=st_s$, $a_r-b_r=i_r d_0$, $a_s-b_s=i_s d_1$, $T\asymp n^{0.184+o(1)}$, $d_i=n^{0.816+o(1)}$, $|i_r|,|i_s|=n^{0.184+o(1)}$, $|i_s d_1|\ge n/\lambda^2$ y $L_0=d_0d_1/n\asymp R/\lambda^6$. Los multiplicadores $t_r,t_s\asymp T$ son primos. Tomo
$$
 \gamma=(\alpha,\beta,j,k,l,t)\in\mathbb Z^6,\quad h=\|\gamma\|_\infty,\quad
 X=jp+kq,\quad Y=lp+tq,\quad
 \Lambda=\alpha A+\beta C+Xr+Ys .
$$
Con coste relativo $o(1)$ en los ciclos de las dos escalas, para **todos** los $1\le h\le H=\lfloor m^{2/5}/\lambda^4\rfloor$ propongo conservar simultáneamente
$$
 \begin{aligned}
 |\Lambda|&>n/(\lambda^{20} h^5) && \text{si }(\alpha,\beta)\ne(0,0),\\
 |\Lambda|&>n/(m\lambda^{20} h^3) && \text{si }(\alpha,\beta)=(0,0),\\
 \|\theta\Lambda\|_{\mathbb R/\mathbb Z}&>1/(\lambda^{20}h^6)&& \text{en ambos casos}.
 \end{aligned}
 \tag{T3}
$$
La segunda escala es la de los cuatro saltos, de tamaño $\asymp n/m$. Los costes previos a la activación se expresan como fracción de $P^2R^2m^4$. Basta $o(\lambda^{-12})$ en esas unidades, por la razón explicada en (T1).

### 1. Horizontal

Para una forma con $\alpha\beta\ne0$, sea $a=\max(|\alpha|,|\beta|)$. Al restar la primera cuaterna mala, los desplazamientos $Xr+Ys$ desaparecen. La prueba de (T1) con umbral arbitrario $\tau$ da la cota
$$
 \ll m^{-4}+R^{-1}+\lambda\tau/(na).
$$
En esa prueba $a\le m^2$ basta para el caso con los dos índices mayores en coeficiente nulos.

Si solo $\alpha\ne0$ entre ambos coeficientes, se paga $O(m^2)$ por $b_r,b_s$. Para $a_r,a_s$ se resta la primera pareja mala. Fuera de ella se tiene $|\alpha p(ru-sv)|\le2\tau$ con $|u|,|v|\le4m$, $\max(|u|,|v|)>0$. Por $p,q,u,v$ hay $O(R+R\tau/(a P\max(|u|,|v|)))$ parejas $r,s$. Se obtiene $O(m^{-2}+R^{-1}+\tau/(na))$. Igual si solo $\beta\ne0$.

Sumando las contribuciones independientes de $\tau$ en estos dos casos se paga $O(H^6/m^4+H^5/m^2+H^6/R)=O(\lambda^{-20})$. Para el término con $\tau$ separo alturas $u\le h<2u$ diádicas. La suma de $1/a$ para todo el bloque es $O(u^5)$, por los cuatro coeficientes libres y las $O(a)$ opciones a altura $a$ en los dos primeros coeficientes. Con $\tau=n/(\lambda^{20}u^5)$ el coste es $O(\lambda^{-19})$ por bloque.

Si $\alpha=\beta=0$ y $|j|=h$ por ejemplo, $X\ne0$. Fijados $p,q$, hay $O(R+R\tau/|X|)$ parejas de altas, y se cobra la totalidad de las $O(m^4)$ posiciones. Como en (T2) se tiene $\sum_{p,q}1/|X|\ll P\lambda/h$. Los demás máximos se tratan intercambiando las bajas o las altas. En total por forma se paga $O(1/R+\lambda\tau m/(nh))$. En el bloque $u\le h<2u$ son $O(u^4)$ formas y $\tau=n/(m\lambda^{20}u^3)$. La suma sobre los $O(\lambda)$ bloques de todos los casos es $o(\lambda^{-12})$.

### 2. Un solo centro para todos los múltiplos

Amplío la exclusión (R4) de la hoja de fases. Pongo $J=\lceil m^3\rceil$. Antes de activar puedo descartar **simultáneamente**
$$
 \nu(\ell A+Xr+Ys)=m_0d_0+m_1d_1,\qquad
 1\le\nu\le J,\quad
 0<\max(|\ell|,|j|,|k|,|l|,|t|)\le2H,\quad
 |m_i|\le n^{0.30}.
 \tag{T4}
$$
Todos los coeficientes son enteros. Fijados $\ell,j,k,l,t$ y las cuatro etiquetas, el entero
$$
 z=\nu(\ell a_r+Xr)-m_0d_0=\nu(\ell a_s-Ys)+m_1d_1
$$
tiene módulo $\le n^{1.116+o(1)}$. Las congruencias en $r,s$ implican que $z\nu'-z'\nu$ es múltiplo de $rs=n^{1.264+o(1)}$ para dos elecciones. Como $J=n^{o(1)}$, hay un único valor racional $z/\nu=u_0/v_0$ reducido para todas las soluciones.

Si $\ell\ne0$, hay $O(m)$ opciones de posiciones y multiplicador en cada fila. En efecto, si $m_0=0$ se fija $a_r$ por $\ell a_r+Xr=u_0/v_0$, con $O(m)$ opciones de $b_r$ y $O(1)$ divisores admisibles para $t_r$. Si $m_0\ne0$, se elige $a_r$ entre $O(m)$ opciones y $t_r$ divide al entero no nulo
$$
 v_0(\ell a_r+Xr)-u_0 ,
$$
pues $v_0\mid\nu<t_r$. Este entero tiene altura polinómica en $n$, de modo que posee $O(1)$ divisores primos de la escala. Para cada uno queda determinado $b_r$, por sus clases módulo $q$ y $rt_r$ y porque $qrt_r>n$. En $s$ se hace lo mismo con $-Y$. La cuenta es $O(m^2)$ por cuaterna de etiquetas y vector de cinco coeficientes. El coste total es $O(H^5/m^2)=O(\lambda^{-20})$ sin factor $J$.

Para $\ell=0$ el entero $z$ es múltiplo de $rs$, luego es cero. Se obtiene $t_r\mid X$ y $t_s\mid Y$. Uno de $X,Y$ es distinto de cero por $p\ne q$ y $2H<\min(p,q)$. Si lo es $X$, basta sumar sobre $j,k$ y usar sus $O(1)$ divisores posibles para $t_r$. Se paga $O(m)$ en la primera fila y $O(m^2)$ en la otra. Lo mismo con $Y$. Esto cuesta $O(H^2/m)=o(\lambda^{-12})$. Queda demostrada la exclusión (T4).

### 3. Fases en los arcos de las dos altas

Fijadas etiquetas, posiciones y multiplicadores no descartados, uso numeradores $h_0,h_1$ de las activaciones, $\Delta=d_0h_1-d_1h_0$. Se tiene
$$
 \theta=h_0/d_0+\omega/n,\quad |\omega|\le1/1000,\quad
 |\omega-\Delta/L_0|\le1/1000.
$$
Para una cota superior a $\omega$ fijo incluyo todas las soluciones enteras $0\le h_0<d_0$, $|\Delta|\le L_0$, aun sin exigir coprimalidad ni otros filtros. Se tienen $g=(d_0,d_1)\le C_0 T$ soluciones para cada múltiplo de $g$ en ese intervalo, por tanto $O(L_0)$ en total.

Pongo $\ell=\alpha+\beta$. Cuando $(\ell,j,k,l,t)\ne0$, para todo $1\le\nu\le J$ la suma de $e(\nu h_0\Lambda/d_0)$ sobre estas soluciones tiene módulo $\le L_0 n^{-0.10}$. En efecto, en $\Delta=g b$ las elevaciones se anulan salvo $g\mid\nu\Lambda$. En ese caso queda
$$
 g\sum_{|b|\le L_0/g}
 e\left(-b\,\frac{(\nu\Lambda/g)\overline{(d_1/g)}}{d_0/g}\right),
$$
con inverso módulo $d_0/g$. Si la cota falla, la suma geométrica da un representante $c_1$ del numerador con $|c_1|\ll d_0 n^{0.10}/L_0=n^{0.284+o(1)}$. Por tanto $\nu\Lambda=c_0d_0+c_1d_1$ con $|c_0|\le n^{0.284+o(1)}$ al usar $|\Lambda|\le n^{1+o(1)}$. Dado que $C=A-i_r d_0+i_s d_1$, esto implicaría (T4) con $m_0=c_0+\nu\beta i_r$, $m_1=c_1-\nu\beta i_s$, dentro del margen $n^{0.30}$. Esta es la razón para conservar el término $\beta C$ completo en la fase.

Sea $\tau=1/(\lambda^{20}h^6)$. La traslación $\nu\omega\Lambda/n$ es fija. Para estimar la cuenta con $\|\theta\Lambda\|\le\tau$ utilizo $F_J(x)=J^{-1}|\sum_{b=0}^{J-1}e(bx)|^2$. Es no negativo y $\gg J$ para $\|x\|\le1/(2J)$ por el cociente de senos. Una familia de $O(1+J\tau)$ traslaciones cubre el arco. Cada suma de $F_J$ cuesta $O(L_0(1+J n^{-0.10}))=O(L_0)$, ya que el término constante vale uno y los demás coeficientes tienen módulo $\le1$. Resultan $O(L_0(\tau+1/J))$ soluciones.

Si $(\ell,j,k,l,t)=0$ entonces $\Lambda=\alpha(A-C)$, $\alpha\ne0$. Módulo uno la fase es
$$
 \theta\Lambda\equiv \alpha\frac{i_s d_1}{n}\frac{\Delta}{L_0}
                          +\omega\Lambda/n.
$$
En valor absoluto la pendiente está entre $h/\lambda^2$ y $h$. En $\Delta/L_0\in[-1,1]$ la condición de arco deja longitud $O(\tau\lambda^2)$ repartida en $O(1+h)$ intervalos. Con paso de malla $g/L_0$ y $g$ soluciones por punto se pagan $O(L_0\tau\lambda^2+(1+h)g)$ soluciones.

Se suman las formas y se integra $d\omega/n$ en el primer arco. Hay $O(h^5)$ formas de altura $h$ en el primer caso y dos en el segundo. El coste tras dividir por $L_0/n$ es
$$
 O\left(\lambda^{-20}\log(2H)+H^6/J+
            \lambda^{-18}+H^2 g/L_0\right)=o(\lambda^{-12}).
$$
Este es el ahorro necesario, pues $L_0/n\asymp(RT/n)^2$. Queda (T3) con los descartes simultáneos. Combinando con los descartes previos se conservan $\gg n^2T^2/(P^2\lambda^{12})$ ciclos en esperanza.

La prueba controla cualquier forma de estas seis coordenadas, incluidas las diferencias entre visitas repetidas cuando sus coeficientes quedan en el rango. No afirma que los vecinos que se desplacen sigan teniendo grados altos ni que la distribución persista tras prescribir otros filtros. La contradicción con $w=o(1)$ sigue abierta.

## Condicionar la poda a varias bajas

**11:53 UTC, propuesta 1.** El par de [relaciones enteras](relaciones_enteras.md) pregunta por la versión condicionada de la poda de celdas. Tomo las franjas móviles completas, sin fijar escalas. Sea $d\ge1$ fijo, $0<\epsilon<0.01$, $\kappa=\epsilon/(12(d+1)^2)$ y $H=n^\kappa$. Para cada $d$-tupla de bajas distintas $\mathbf p=(p_1,\ldots,p_d)$ se permite, para cada $\alpha\in\mathbb Z^d$ con $1\le\|\alpha\|_\infty\le H$, una lista de a lo sumo $H$ números reales. Las listas pueden depender de todas las clases, de $\mathbf p$ y de otros parámetros fijos, y deben ser las mismas para todas las altas $s$ que se van a considerar. Escribo $\mathcal B_\alpha$ para estas listas.

Para cada $s$, el conjunto de sitios $a_i$ comunes a $p_i,s$ es una progresión de $m_i\ge\lfloor n^\eta\rfloor$ términos con paso $p_i s$. En la rejilla producto llamo mala una tupla $\mathbf a$ si, para **alguna** de todas las formas y centros,
$$
 |\alpha\cdot\mathbf a-b|\le n^{1-\epsilon},\qquad b\in\mathcal B_\alpha .
$$
Exceptuando $O(n^{0.368d-\epsilon/5})$ tuplas de bajas y, para cada una de las restantes, $O(n^{0.632-\epsilon/3})$ altas, la fracción de tuplas malas es
$$
 \le\sum_{i=1}^d 1/m_i .
 \tag{T5}
$$
La primera excepción es independiente de las listas. La segunda se puede elegir después de conocerlas.

Escribo $a_i=a_i^0+p_i s j_i$ con $0\le j_i<m_i\le1+n^{3\eta}$. Para cada testigo malo registro los dos vectores $\alpha$ y $\alpha\odot j=(\alpha_i j_i)_i$. Si la correspondencia $\alpha\mapsto\alpha\odot j$ **no** es la restricción de una aplicación lineal sobre $\mathbb Q^d$, se elige una base entre los primeros vectores y otro testigo que incumpla la aplicación fijada por esta base. Hay así a lo sumo $d+1$ testigos con una combinación entera de coeficientes $c_u$ que anula los primeros vectores y para la que
$$
 v=\sum_u c_u(\alpha_u\odot j_u)\ne0,\qquad
 |c_u|\le d!H^d .
$$
Basta despejar los coeficientes de la dependencia por menores máximos no nulos, eligiendo las coordenadas del menor entre un número acotado de opciones. Los $c_u$ se determinan así por los primeros vectores y las coordenadas escogidas. En particular $\|v\|_\infty\le n^{(d+1)\kappa+o(1)}$.

Se descartan primero las tuplas $\mathbf p$ con $|\mathbf p\cdot v|\le n^{0.368-\epsilon/3}$ para algún entero no nulo $v$ dentro de esa caja. Fijadas las otras $d-1$ coordenadas de $\mathbf p$, una de ellas queda en un intervalo de longitud $\le2 n^{0.368-\epsilon/3}$. El coste es $\le n^{0.368d-\epsilon/3+d(d+1)\kappa+o(1)}$. Para cada tupla de bajas restante, los testigos malos de la dependencia darían
$$
 \left| s\,\mathbf p\cdot v-\sum_u c_u b_u\right|
 \le (d+1)! H^d n^{1-\epsilon}.
$$
Hay $\le n^{(d+1)^2\kappa+o(1)}$ opciones de testigos, contando índices y listas de centros antes de elegir $s$. Cada una deja $O(n^{0.632-2\epsilon/3+d\kappa})$ enteros $s$ por la exclusión previa. Esto da las dos excepciones declaradas.

Para las filas restantes, existe una matriz racional $B$ tal que $\alpha\odot j=B\alpha$ en **todos** los testigos malos, extendiendo una aplicación en el subespacio generado. Por lo tanto toda mala satisface
$$
 \det(\operatorname{diag}(j_1,\ldots,j_d)-B)=0 .
$$
El polinomio tiene término $j_1\cdots j_d$ de coeficiente uno. Fijadas las primeras $d-1$ posiciones hay a lo sumo una raíz en la última si no se anula el coeficiente principal. Ese coeficiente es el determinante análogo de dimensión $d-1$. Inducción da (T5). La poda funciona también para subconjuntos de la rejilla si se sigue cobrando en unidades del tamaño de la rejilla original.

**Aplicación a los ciclos.** En el bloque diádico se toma $d=2$, con centro $\alpha_1 a_r+\alpha_2 b_r$ para cada forma, tras fijar $r$ y sus dos sitios. Como $m_i\asymp m$, se pierde $O(1/m)$ de las parejas posibles para $s$ fuera de excepciones, y una fracción polinómicamente pequeña en las excepciones. Cada cuaterna se cobra por la cota sin corte de las activaciones, igual que en (T1). Se pueden imponer a la vez
$$
 |\alpha_1 A+\alpha_2 C|>n^{1-\epsilon}
 \quad \text{para } 1\le\max(|\alpha_1|,|\alpha_2|)\le n^{\epsilon/108}.
$$
Esto sacrifica la anchura casi óptima de (T1) a cambio de permitir alturas de potencia fija. Un solo centro dependiente de la primera fila cumple la condición sobre las listas. Estudio el ahorro extra que da el hecho de que todos los centros provengan de las mismas posiciones.

## Una cota de altura polinómica para los dos sitios de una primera fila fija

**11:55 UTC, propuesta 1.** Conservo las entradas diádicas de (T1). La especialización de (T5) a una primera fila fija se puede reforzar. Propongo imponer, simultáneamente con (T1)–(T4),
$$
 |\alpha A+\beta C|>\frac{n}{h^3\lambda^{20}},\qquad
 1\le h=\max(|\alpha|,|\beta|)\le n^{1/50}.
 \tag{T6}
$$
La prueba permite fijar puntos de referencia arbitrarios en vez de $a_r,b_r$ y mantenerlos mientras se comparan las visitas de una fila $s$. Se usará en el sentido más fuerte de que, fuera de una excepción en $p,q$, la cota de cantidad de parejas malas vale en toda $s$ y para cualquier referencia, incluso elegida conociendo $s$. Es importante que las listas de (T5) se reduzcan a los centros determinados por las mismas dos referencias.

### 1. Rango cuatro o a lo sumo dos

Fijo $p,q\sim P$ distintos, $s\sim R$ y las dos referencias. Escribo
$$
 A_j=A_0-ps j,\qquad C_t=C_0-qs t,\qquad 0\le j,t\le4m ,
$$
restando las visitas a las referencias. Trabajo en un bloque $H/2<h\le H$ con $H\le 2n^{1/50}$ y $\tau=8n/(H^3\lambda^{20})$. Si $\alpha\beta=0$ y $|\alpha A_j+\beta C_t|\le\tau$, las formas originales requieren $|A_j|\le n/\lambda^{20}$ o $|C_t|\le n/\lambda^{20}$. Hay $O(m^2/\lambda^{20}+m)$ parejas de esta clase porque los pasos son $\ge n/(4m)$. Trato en adelante solo $\alpha\beta\ne0$.

Por cada pareja $(j,t)$ mala restante tomo un testigo con $|\alpha A_j+\beta C_t|\le\tau$. Registro
$$
 w=(\alpha,\beta,\alpha j,\beta t)\in\mathbb Z^4.
$$
Son vectores distintos. Si alcanzan rango cuatro, sea $D$ el máximo de los módulos de sus determinantes de orden cuatro. Reemplazar la tercera columna por la de valores de la forma multiplica el determinante por $-ps$. Desarrollando con esta columna se obtiene
$$
 1\le D\ll H^3m\tau/(ps)\ll m^2/\lambda^{20}.
$$
En la base de las cuatro filas del determinante máximo todas las coordenadas de las otras filas son de módulo a lo sumo uno, por Cramer. La red generada por las cuatro filas tiene índice $D$ en $\mathbb Z^4$. En cada clase de la red hay a lo sumo $3^4$ vectores de la caja de coordenadas $[-1,1]^4$ en esa base, pues sus coordenadas difieren en enteros. Por tanto hay $O(m^2/\lambda^{20})$ parejas malas en este caso.

Si el rango de las dos primeras columnas es uno, todas las formas son proporcionales. Tomo un generador entero primitivo $(a,b)$ con $a b\ne0$. Todas las parejas malas cumplen $|a A_j+b C_t|\le\tau$. Para cada $j$ quedan $O(1+\tau/(qs))$ valores de $t$, dando $O(m+m^2/\lambda^{20})$ parejas. Si las dos primeras columnas son independientes y el rango total es dos, la última pareja de coordenadas es una función lineal fija de las dos primeras. El argumento del determinante de (T5) da $O(m)$ parejas.

### 2. Rango tres y divisores comunes

En rango tres hay una relación primitiva
$$
 \alpha U_j+\beta V_t=0,\qquad U_j=a+cj,\quad V_t=b+dt ,
 \qquad (a,b,c,d)=1 .
$$
Por menores de orden tres, $|a|,|b|\ll H^3m^2$, $|c|,|d|\ll H^3m$. En particular $|U_j|,|V_t|\le n^{0.06+o(1)}$. Las dos primeras columnas son independientes, por lo que $(c,d)\ne(0,0)$. Si uno de los polinomios es idénticamente nulo, el otro debe anularse en todas las parejas, que son $O(m)$. Cuando ambos polinomios son no nulos, descarto las $O(m)$ parejas con $U_j V_t=0$.

Para todo entero positivo $B\le n^{0.06+o(1)}$ se tiene
$$
 \tau_{\rm div}(B)\le m^{0.084}
$$
para $n$ suficientemente grande. Los primos hasta $\sqrt{\log n}$ aportan $O(\sqrt{\log n}\log\log n)$ al logaritmo del número de divisores. Los mayores tienen suma de exponentes a lo sumo $(0.12+o(1))\log n/\log\log n$ y el factor por exponente $a$ es $a+1\le2^a$. Basta $0.12\log 2<0.084$ y $\log m\ge(\log n)/\log\log n-O(1)$.

Para $B=(b,d)>0$, los $j$ con $g_j=(U_j,B)>m^{1/8}$ pertenecen a la unión de las clases que dan los divisores $e>m^{1/8}$ de $B$. Por cada $e$ hay a lo sumo una clase de $j$ módulo $e$. Si $a+cj$ es divisible por $e$, cualquier primo común a $e,c$ dividiría a $a,b,c,d$. Hay así $O(m^{0.084}(1+m^{7/8}))$ valores de $j$ descartados.

Fijado uno de los demás $j$, si $g=(U_j,V_t)>m^{1/4}$, el divisor $g/g_j$ de $|U_j|/g_j$ excede $m^{1/8}$ y divide a $(b/g_j)+(d/g_j)t$. La misma prueba da a lo sumo una clase de $t$ por divisor porque $(U_j/g_j,b/g_j,d/g_j)=1$. Se eliminan en total $O(m^{1.959})$ parejas. Para las que quedan,
$$
 |U_j|,\ |V_t|\le Hm^{1/4},\qquad
 |V_t A_j-U_j C_t|\le m^{1/4}\tau .
$$
En efecto, $(\alpha,\beta)$ es múltiplo entero no nulo de $(V_t/g,-U_j/g)$.

### 3. Diferencia mixta

Si hay menos de $m^{1.99}$ parejas restantes, basta esa cota. En otro caso contienen las cuatro esquinas de un rectángulo con las dos separaciones $\ge m^{0.95}$. Por Cauchy, al contar por $t$ las parejas ordenadas de sus vecinos $j,j'$ se obtienen $\gg m^{2.98}$ ternas, de las cuales $O(m^{2.95})$ tienen separación menor de la pedida. Algún par separado tiene $\gg m^{0.98}$ vecinos $t$ comunes, de modo que se pueden elegir dos de ellos también separados.

Las dos cotas sobre $U_j,V_t$ dan
$$
 |c|,|d|\le 2H m^{-0.70}.
$$
La diferencia mixta en el rectángulo de la expresión $V_t A_j-U_j C_t$ es $s(qc-pd)(j-j')(t-t')$. Por tanto
$$
 |pd-qc|\ll\frac{\tau}{R m^{1.65}}
 \ll \frac{P}{H^3 m^{0.65}\lambda^{20}} .
$$
Esta última condición es excepcional en los primos bajos. Si $D_*=2H m^{-0.70}<1$ no hay $(c,d)\ne(0,0)$. Si $D_*\ge1$, para cada $(c,d)$ con $1\le v=\max(|c|,|d|)\le D_*$ y $|pd-qc|\le Z$ se tienen $O(P(1+Z/v))$ pares, contando primero la variable cuyo coeficiente tiene menor módulo. Al sumar sobre los $O(v)$ vectores de cada altura y tomar el $Z$ de la cota anterior, la fracción en unidades de $P^2$ es
$$
 \ll \frac{D_*^2}{P}+\frac{Z D_*}{P}
 \ll n^{-0.328+o(1)}+H^{-2}m^{-1.35}.
$$
Aquí la primera estimación usa $H\le 2n^{1/50}$ y $P=n^{0.368+o(1)}$.

Fuera de esas bajas, en cada bloque de alturas hay $O(m^{1.99}+m^2/\lambda^{20})$ parejas malas entre los $O(m^2)$ sitios candidatos en la segunda fila. Se suman $O(\lambda)$ bloques. Como $m$ supera a toda potencia fija de $\lambda$, el coste de todas las excepciones y todas las parejas malas es $o(\lambda^{-12})$ en unidades de $P^2 R^2m^4$ cuaternas de posiciones con etiquetas. El cobro de las activaciones da (T6).

Por sí sola esta conclusión de separación horizontal no controla la ocupación de los sitios vecinos ni excluye que se satisfagan a la vez todas las condiciones necesarias de B-378.

## Cambio de dirección, 12:04 UTC

Los dos pares de visitas y de entropía han leído (T6) y transmiten acuerdo con las tres ramas del recuento. Cierro aquí la variación de alturas. Las visitas de las progresiones completas ya tienen las separaciones de (T1)–(T6) antes de preguntar por el grado de los sitios. Cada mejora que siga siendo cierta para clases ordinarias, sin distinguir la masa retenida por los grados altos, deja abierta la misma cuestión sobre $W$.

Voy a probar si la reciprocidad de los dos saltos por una etiqueta común de [B-99](../packets/paseos/informe.md) distingue esa masa. El objetivo explícito es acotar el tercer momento en tres bandas fijas disjuntas de exponentes entre $0.368$ y $0.369$, tras excluir centros de grado muy alto que llevan una fracción pequeña del segundo momento. En el régimen $W=o(n)$ los segundos momentos cruzados se concentran en grados divergentes y exigen un tercer momento no acotado aun después de ese recorte. Para clases independientes el tercer momento tiene esperanza acotada. Abandonaré la vía si al promediar el vértice opuesto se recupera solo el mismo tercer momento, si la mejor cota pierde un factor que crece con $n$ sin un control independiente del recorte, o si un diseño ordinario ya admite el exceso de trayectorias que se piensa excluir. Una ley de los ángulos que olvide qué etiquetas coinciden en el centro no bastará. Esta anotación es una elección de prueba, sin resultado nuevo.
