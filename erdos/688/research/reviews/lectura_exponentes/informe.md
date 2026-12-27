# Lectura independiente de B-228 y su aplicación a B-229 §8

## Prerregistro

Para todo entero $n$ grande, una clase por primo $n^c<p\le n$, examinar si $\varepsilon_n^*-\varepsilon_n\gg n^{-(3/e-1)/2}/\sqrt{\log n}$ y si en la ventana indicada por B-228 toda asignación deja la cuota anunciada de huecos. Primero reconstruiré el salto estricto del dual al salir un primo. Intentaré romper la transferencia con pesos en el borde y colas concentradas. Pararé cada deducción en la primera hipótesis incumplida o tras verificar su aplicación al mismo $n$, incluidos los cuantificadores de B-229 (21). La separación por sí sola no cambia la cota de primer orden del #688.

## Dictamen

**Sin objeción matemática** a la [prueba escrita de B-228](../../packets/brecha_entera/informe.md), de `brecha_entera`, sobre las fuentes fijadas al final. También se cumple la hipótesis (21) de [B-229 §8](../../packets/brecha_parejas/informe.md), del orquestador. Esta última deducción solo necesita (12) de B-228, incluida su condición para llegar a la raíz. Determino en §7 qué afirmaciones siguen condicionadas al número de huecos.

Escribo $L=\log n$, $\alpha=1/e$, $\delta=(3\alpha-1)/2$, $a_n=n^{-\delta}/\sqrt L$, $c_*=\varepsilon_n^*$ y $h_n(c)$ para el mínimo de huecos enteros a corte estricto $c$. Con $J=0{,}14923041$, $R=1{,}650015$, $Q=0{,}937$ y $A=(1-\log 2)\sqrt{3/(8\alpha)}\exp(-3\alpha J/2)$, las expresiones que valido son

$$
 \liminf_n\frac{h_n(c_*-\kappa a_n)}{na_n}
 \ge \frac{(AQ^{3/2}-\kappa/\alpha)_+}{R},
 \qquad
 \liminf_n\frac{c_*-\varepsilon_n}{a_n}
 \ge\alpha AQ^{3/2}>0{,}09520 .
$$

La primera vale para cada $\kappa\ge0$ fijo. Por monotonía, para todo $n$ suficientemente grande en todos los cortes $c\ge c_*-0{,}04a_n$ quedan al menos $0{,}0909na_n$ huecos. Para $c\ge c_*-0{,}09a_n$ valen $0{,}0085na_n$. La comparación es con el **supremo fraccionario del mismo tamaño**. El resultado no implica que haya huecos en $c=1/e$ para todo $n$ grande. De hecho [B-107](../../packets/fraccional/informe.md) con $0<e\xi<0{,}14$ fijo da $c_*\ge \alpha+\xi/L$ eventualmente, así que las ventanas anteriores quedan por encima de ese corte.

| Parte de B-228 | Dictamen y dependencias |
|---|---|
| §§2–4 | Válidos (2)–(16), incluido (12a). Para $v=0{,}43$ el lema 3 es uniforme sin restricción de exceso. Para $v=1/2$ se conserva la premisa $W_1=o(n)$ en esa banda. |
| §§5–6 | Válida (1) con el certificado de B-106 y el corolario 1.3 de Guth y Maynard. Omitiendo (12a) y §5.2 se obtiene el factor $1/\sqrt R$ y la brecha con coeficiente superior a $0{,}08171$. |
| §7.1 | Sin ese corolario, con el teorema clásico de los números primos con resto, el mismo certificado y el lema 2, el coeficiente supera $0{,}03510$. |
| §7.2 | Válido (25) por medios elementales, con constantes positivas sin especificar y escala menor $b_n=n^{-\alpha/2}/\sqrt L$. |
| §8 | Los ensayos finitos y la aritmética de los certificados concuerdan. El dictamen es de prueba escrita, sin formalización nueva ni ejecución de Lean. |

## 1. Qué ocurre exactamente al salir un primo

Sea $K_c$ el conjunto de vectores de grados fraccionarios en $I=\{1,\ldots,n\}$. Es la suma de las envolventes convexas de los indicadores de clases para cada primo disponible, de modo que su soporte en la dirección $v$ vale $\sum_p M_p(v)$. Sea $F_n(c)$ la mayor coordenada mínima. Para $t>F_n(c)$, la distancia positiva de $K_c$ al ortante $[t,\infty)^n$ se alcanza en $x,y$. Entonces $y_i=\max(t,x_i)$ y $v=(y-x)/\|y-x\|_1$ es no negativo. Por proyección $\sup_{z\in K_c}v\cdot z\le v\cdot x<v\cdot y=t$. La otra dirección se obtiene promediando las coordenadas contra cualquier probabilidad. Así resulta el mínimo dual de (2), con mínimo alcanzado por compacidad. Las opciones uniformes por primo y por sitio dan, respectivamente, los dos extremos de (2).

En compactos interiores $S_n(c)=\sum_{n^c<p\le n}1/p=-\log c+O(1/L)$. Por (2), para dos cortes $\alpha\pm C/L$ con $C$ fijo suficientemente grande hay factibilidad fraccionaria en el inferior e imposibilidad en el superior. El conjunto de primos cambia solo en los exponentes $\log p/L$, en cada uno de los cuales ya falta $p$. Por tanto $p_*=n^{c_*}$ es primo y $F_n(c_*)<1\le F_n(c_*-)$, admitiéndose igualdad en el límite izquierdo. Al evaluar el mínimo con un primo más en el óptimo $v$ de la derecha,

$$
 1-F_n(c_*)\le F_n(c_*-)-F_n(c_*)\le M_{p_*}(v).
$$

Si $B_n=n\max_i v_i$, sumo $M_p(v)-1/p\ge (B_n-1/\theta)/n$ en $(\theta n,n]$. Por Chebyshev se puede elegir $\theta>0$ con $\gg n/L$ primos ahí. La suma total de excedentes está entre cero y $\pi(n)/n$, luego $B_n=O(1)$. Así $M_{p_*}(v)\le B_n(1/p_*+1/n)=o(a_n)$.

Para $w_i=h^{-1}\sum_{j=0}^{h-1}v_{i-j}$ con extensión por cero, la masa exacta es $\tau=h^{-1}\sum_i v_i\min(h,n-i+1)$. De ahí $1-\tau\le B_n(h-1)/(2n)$. Cada preimagen por un traslado es parte de una clase y la contribución de un origen a cada residuo difiere de su reparto uniforme en menos de $v_i/h$ cuando $v_i>0$. Esto da las dos desigualdades de (4). Las diferencias de ventanas contiguas son diferencias de dos entradas divididas por $h$.

En (5), con $G$ los huecos, el grado entero total $D_T$ da la identidad
$\sum_G w=\tau+\sum w(D_T-1)_+-\sum wD_T$.
El segundo término solo disminuye al restringir las clases. El último se paga por $F_n(c_*)$ para las antiguas y por $\tau/p+1/h$ para las nuevas, **incluido** $p_*$ cuando $c<c_*$. Si $v$ está concentrado en $n$, se tiene $\tau=1/h$. Con $n=3$, $h=2$, $v=(0,1,1)/2$ el máximo módulo dos pasa de $1/2$ a $2/3$ al renormalizar y a $3/4$ con traslación circular. Se necesitan el control de altura y la truncación sin renormalizar en (5).

## 2. Reconstrucción del determinante y de la poda

Uso $P=n^u$, $\alpha\le u\le0{,}37$, $b>1$ fijo, $S=(P,bP]\cap\mathbb P$, $s=|S|$, $K=\lceil n/P^2\rceil$, $B=\sqrt{sK}$. Una fila distinta por par no ordenado tiene punto $(M_e,z_e)=(pq,z_e)$ con $1\le z_e\le M_e$. Su índice $t$ en $y=z_e+tM_e\le n$ satisface $0\le t<K<P$. Si un tercer primo $r$ acierta, $t$ está determinado módulo $r$ y por ello como entero. Dos sitios distintos no comparten tres primos, por $P^3>n$. Si $j$ sitios superan $H=2\sqrt s$ en grado $d_S$ y suman grado $V$, las incidencias por primo en ellos tienen suma de cuadrados entre $V^2/s$ y $V+2j(j-1)$. Se sigue $V\le2s$ y $\sum_{d_S>H} d_S^2\le2s^2$. No se deduce un control cúbico comparable. Con un centro común, el único centro aporta $s^3$ al cubo.

Para (9) rehice [B-218 §§2–4 y apéndice](../../packets/incidencias_altas/informe.md). Para una pendiente fija y un primo $r$ se usa $L_t=Y+tX-a_r Z$ en el espacio de formas homogéneas de grado $T$. En una componente de grado fijo $d_0$ con ecuación primitiva $G$ se pasa al cociente por $G$. La dimensión en grado $j$ es $h(j)=\binom{j+2}2$, restando $\binom{j-d_0+2}2$ en la componente, con términos de grado negativo nulos. La reducción módulo $r$ conserva esas dimensiones. Si $L_t$ no divide la reducción de $G$, multiplicar por $L_t$ es inyectivo en el cociente, incluso si la reducción se descompone.

Los niveles de divisibilidad por $L_t^i$ tienen dimensión $h(T-i)$ y pierden a lo sumo $D_0=T+1$ en el plano o $D_0=d_0$ en la componente. Una base adaptada se levanta por múltiplos enteros de esas potencias y se completa en el espacio total por múltiplos de $G$ que al evaluar dan cero. El cambio inverso admite denominadores primos a $r$. Por expansión en esa base, cada menor sobre $v$ filas de la misma pendiente gana al menos $\sum_{j<v}\lfloor j/D_0\rfloor\ge v^2/(2D_0)-v$ factores $r$. Laplace en las filas disjuntas de distintas pendientes permite sumar ganancias aunque sus bases difieran. Se hace por separado en cada $r$. Este es el contenido usado en (9). La proposición 4.1 de [Xu, v1, pp. 7–8](https://arxiv.org/pdf/2612.26206v1#page=7) pide incidencias en **todos** los puntos y otras restricciones de tamaño. Su prueba inspira el cambio triangular. Su conclusión sobre una recta rica no es una premisa aquí.

En una etapa con $N_i>n^{0{,}39}$ y $T=\lfloor\sqrt{N_i}n^{-\epsilon}\rfloor$, $0<\epsilon<\min(0{,}01,\eta/2)$, se tiene $n^{0{,}16}\le T<P$ eventualmente. Al agotar las bases del plano queda una curva de grado a lo sumo $T$. En cada factor complejo irreducible de grado $d_0$ que no sea proporcional a su conjugado hay a lo sumo $d_0^2$ puntos reales por Bézout. En los reales de grado grande basta el [teorema 1 de Binyamini, Cluckers y Novikov, v2, p. 2](https://arxiv.org/pdf/2302.04209v2#page=2). Para un polinomio irreducible real, altura por coordenada $\le U$, $U\ge2$, da $O(d_0^2 U^{2/d_0}(\log U)^\kappa)$ con constantes universales. Aquí $U=n$ por $b^2P^2<n$. Tomando $d_0>4/\epsilon$ se absorben los logaritmos. Se obtiene en total $O_\epsilon(T^2n^\epsilon)$ por $\sum d_0^2\le T^2$.

También comprobé la vía sin ese teorema del apéndice de B-218. Fijado $k<d_0$ y $\mu=\binom{k+2}2$, los numeradores de los wronskianos iniciales y derivadas de la gráfica tienen grado $O_k(d_0)$. En un arco regular, una dependencia lineal de los monomios contradiría Bézout y la eliminación por órdenes iniciales distintos da el wronskiano no nulo como función. Las intersecciones de corte suman $O_k(d_0^2)$. El exceso de ramas por raíces múltiples queda acotado por el grado $O(d_0^2)$ del resultante de $G,G_Y$ en $Y$, porque la nulidad de la matriz especializada domina la suma de multiplicidades menos una en esas raíces y minora el orden de anulación del determinante. Fuera de los cortes, Rolle tras dividir por el primer monomio da a lo sumo $\mu-1$ ceros por combinación. A distancia $h'$ de los extremos, diferencias finitas en el sentido de módulo creciente acotan las derivadas de orden $j<\mu$ de los monomios por $O_k(U^k/(h')^j)$. En longitud $\ell$, pasar a diferencias divididas y limpiar denominadores cuesta $O_k(U^{3k\mu}(\ell/h')^{\mu(\mu-1)/2})$ en el determinante entero. En escala $\ell/h'\le c_k U^{-6k/(\mu-1)}$ esto excluye $\mu$ puntos. Las puntas de longitud $U^{-2}$ tienen $O(1)$ abscisas por separación. Las escalas diádicas dan el exponente $12/(k+3)$ con un logaritmo, suficiente al fijar $k$ grande.

Para grado acotado y más de $d_0T$ puntos asignados, Bézout deja una única ecuación en grado $d_0$ salvo escala. Los menores proporcionan una primitiva de altura $n^{O_\epsilon(1)}$. En grado $T$ las relaciones son sus múltiplos y se extraen bases del cociente hasta dejar $\le d_0T$ puntos. Si $d_0\ge2$, una recta modular $Y=c+aX$ obliga a anular todos los coeficientes de $G(X,c+aX,1)$. El primero y el último son polinomios no nulos, uno en $c$ y otro en $a$. Si alguno es constante bastan sus divisores. En otro caso, en cada par de raíces complejas alguno de los coeficientes restantes no se anula. Una combinación entera de tamaño acotado evita esos $\le d_0^2$ hiperplanos. El doble resultante es así no nulo, de altura polinómica y divisible por los primos malos salvo los de caída de grado que se pueden excluir también. Solo se pierden $O_\epsilon(1)$ primos por componente. Para una recta vertical no hay coincidencia modular. En otra recta con ordenada $c$ en el origen se pierden los denominadores y los divisores del numerador de $y-c$ si $y\ne c$. El único posible $y=c$ cuesta a lo sumo $H$. En total por fila $O_{\epsilon,b}(K+H)=O_{\epsilon,b}(K)=o(B)$. Aquí no se reintegran esas marcas en la norma.

## 3. Celdas de producto y norma de los pesos

Con $N\ge n^{1-u+\eta}$, $N_0=N$, el resto de cada etapa es $N_{i+1}\ll_\epsilon N_i n^{-\epsilon}$. Al dividir por $N$ los recuentos en $(r,t)$, el último resto de $\le n^{0{,}39}$ filas aporta en norma a lo sumo $n^{0{,}39}\sqrt s/N=o(1)$. Un determinante de tamaño $J_0$ y grado $T_i$ satisface $|\Delta|\le J_0!n^{J_0T_i}$. En (9) se acota $\log_n r$ por abajo en el cuadrado y por arriba en el término lineal. Con $2D_0/J_0\le(4+o(1))/T_i$ se obtiene $4/u+o(1)+5\bar m_{J_0}/T_i$ para la norma al cuadrado de las frecuencias del grupo. Sea $M_i$ la suma de marcas **previas** a la poda en las filas agrupadas de la etapa. Por convexidad, completando con ceros, su contribución a la norma global es a lo sumo
$$
 \frac{N_i}{N}\big(\sqrt{4/u}+o(1)\big)+
 \sqrt{\frac{5N_iM_i}{N^2T_i}} .
$$
Como $\sum N_i/N=1+o(1)$, $\sum N_i/(NT_i)\ll n^\epsilon/\sqrt N$ y $\sum M_i\le N\bar m$, Cauchy da el error $O(\sqrt{\bar m n^\epsilon/\sqrt N})$. La cuenta de $sK$ coordenadas y la poda dan $\bar m\le B\|V\|_2+O_{\epsilon,b}(K)$. Para $x=\bar m/B$ queda $x\le O(1)+o(1)\sqrt x$ por $Bn^\epsilon/\sqrt N\ll_b n^{\epsilon-\eta/2}/\sqrt L$. De aquí $\bar m=O(B)$ y el error anterior tiende a cero. Solo hace falta afinar la constante en la primera etapa.

Pongo $\lambda=0{,}102$ y $\eta=0{,}001$. Las dos holguras son $\lambda-0{,}1=0{,}002$ y $3\alpha-1-\lambda-\eta>0{,}000638$. Por la segunda, una celda con $N\ge n^{2u-\lambda}/L^4$ supera el umbral anterior. Allí $\rho=\log_n T_0\ge u-\lambda/2-\epsilon-o(1)$. En el plano, con $m$ el suelo del extremo izquierdo, el cambio $X\mapsto X-m$ es unimodular sobre los monomios de grado $\le T_0$. Se conserva el **mismo** entero $\Delta$ y se aplica (9) en las coordenadas originales. Desplazar el índice aritmético sería injustificado. Los factoriales descendentes dan otro cambio triangular y extraen $\prod i!j!$, coprimo con los $r$ porque $T_0<P$. Cada suma de exponentes vale $T_0J_0/3$ y $\log(i!)\ge i\log T_0-O(T_0)$ de forma uniforme. Por tanto
$$
 \log_n\frac{|\Delta|}{\prod i!j!}
 \le (4u-\lambda-2\rho)\frac{T_0J_0}{3}+o(T_0J_0).
$$
El factor $J_0!$ cuesta $O(J_0)$ en esta base. Al multiplicar por $2D_0/(uJ_0^2)$ queda a lo sumo
$$
 \frac{4(4u-\lambda-2\rho)}{3u}+o(1)
 \le \frac83(1+\epsilon/u)+o(1).
$$
En la componente basta el cálculo sin traslado. Los monomios que evitan el principal para un orden por grado son cerrados hacia abajo. Se extraen los factoriales y la suma de grados vale $T_0 J_0/2+O_{d_0}(J_0)$. Ahora $2D_0/J_0\sim2/T_0$ y el coeficiente $(2u-\rho)/u\le1+(\lambda/2+\epsilon)/u+o(1)$ queda por debajo de $8/3$. Así se justifican (10) y (11). La reducción de altura en el plano compensa exactamente la pérdida de grado debida a la anchura de la celda.

Las celdas restantes reúnen $O_b(n^{2u}/L^4)$ filas. Se completa su unión con pares distintos hasta $\lceil n^{2u}/L^3\rceil$, admisible por $s\asymp_b n^u/L$. La positividad permite usar $\bar m=O(B)$ para la familia ampliada. El coste agregado es $o(s^2B)$, aun si todas las marcas de la familia inicial estuvieran allí.

En una marca de celda grande $0\le y-1-tm\ll_b P^2+K(P^2n^{-\lambda}+1)=o(h)$ por $2u\le0{,}74$ y $1-\lambda=0{,}898<0{,}9$, donde $h=\lfloor n^{0{,}9}\rfloor$. Bajo (6), con $0\le f_i\le C$ y $|f_{i+1}-f_i|\le C/h$ para $C$ fijo, sustituir $f_y$ por $F_t=f_{1+tm}$ cuesta $o(1)$ por marca, de media $o(B)$. Fuera de $I$ pongo $F_t=0$. En cada bloque completo de longitud $m$ el error de $F_t^2$ frente a la media es $O_C(m/h)$, y en el último incompleto basta $C^2$. Luego
$$
 \sum_{t<K} F_t^2\le (n/m)q_f^2+O_C(n/h+1)\le K(q_f^2+o(1)),
 \qquad q_f^2=n^{-1}\sum f_i^2 .
$$
Aun para $q_f$ pequeño, $\sqrt{q_f^2+o(1)}\le q_f+o(1)$ con error aditivo. Cauchy contra la tabla $\omega_rF_t$, $0\le\omega_r\le1$, da (7) por (11), con $\epsilon$ fijo al sumar los errores uniformes, seguido de $\epsilon\downarrow0$. Se usa la media de todas las filas por celda. La estimación no da un error relativo pequeño para una subfamilia arbitrariamente escasa.

## 4. Del segundo momento al factor de (12a)

Tomo $v=0{,}43$ o $1/2$ y las bandas $(P,n^v]$ y $(P,n^{0{,}43}]$ con grados $D,D_0$ y masas recíprocas $m,m_0$. Sea $W_f=\sum f_i(D(i)-1)_+$, y $W_1$ su versión sin ponderar. En $\Omega=\{D\ge2\}$, $\sum_\Omega fD\le2W_f$. Para demostrar (12) por contradicción basta considerar $d=n^{-1}\sum f_i$ separado de cero y $W_f\le n^{0{,}97}$, pues $d^2/q_f\le d$ y la potencia pedida es menor que $0{,}97$. Si $d\to0$, el factor de (12a) también tiende a cero por concavidad.

En cada clase módulo $l$ la masa de $f$ vale $nd/l+O_C(n/h)$ por partición en bloques de longitud $l$ y cobro del último incompleto. Para coeficientes reales $c_p$ de la banda corta con $\sum c_p/p=0$, los términos cruzados están soportados en $\Omega$ y por el resto chino su principal es $-nd\sum c_p^2/p^2$. De ahí
$$
 \sum_\Omega f\Big(\sum c_p I_p\Big)^2
 \le 2W_f\max c_p^2+O_C\big((n/h)(\sum|c_p|)^2\big).
$$
Con todos los coeficientes uno, sin centrar, el principal cruzado pasa a $ndm_0^2+O_C(n/P)$ y los mismos errores dan (13). Con $0<\xi<b-1$ fijo y $S_0=(P,(1+\xi)P]\cap\mathbb P$, defino $X=\sum_{p\in S_0}I_p$, $Y=\sum_{r\in S}(P/r)I_r$, $a=\sum_{p\in S_0}1/p$ y $g=\sum_{r\in S}P/r^2$. Los centrados $X-aD_0/m_0$ e $Y-gD_0/m_0$ tienen error cuadrático $O_C(W_f+n^{0{,}96})=o(n/L^2)$.

Para $v=1/2$ el resto ponderado bruto sería demasiado grande. La cuenta **sin peso** para $D-mD_0/m_0$ cuesta $O(W_1+n/L^2)=o(n)$. Después se multiplica el cuadrado por $f\le C$ y, al centrar $X,Y$, por $(a/m)^2,(g/m)^2=O(L^{-2})$. La desigualdad triangular da (15). Para $v=0{,}43$ la diferencia de grados es cero.

Los sitios con $D<L^3$ cuestan $\le2L^3W_f$ en masa cuadrática sobre $\Omega$. Para que $X\sim aD/m$ e $Y\sim gD/m$ uniformemente se descartan errores relativos mayores que una tolerancia que tienda a cero, por ejemplo la raíz cuarta del error cuadrático total de (15) en unidades de $n/L^2$, más $1/L$. Esto cuesta $o(n)$ por $a,g\asymp1/L$. En lo restante $D\ll L X\le L d_S$, de modo que la cola $d_S>H$ cuesta $O(L^2s^2)=o(n)$. Así se conserva masa $dnm^2+o(n)$ y $X,Y\to\infty$ uniformemente. La suma de $fD$ retenida es positiva y $\le(1+o(1))W_f$.

Al elegir dos de los $X$ primos en orden y el tercero con $\omega_r=P/r$, excluir los primeros resta a lo sumo dos al peso $Y$. Cada par no ordenado se contó dos veces. Cauchy sobre los sitios retenidos da para el doble del total de marcas ponderadas el minorante
$$
 (1-o(1))\frac{a^2g}{m^3}\frac{(dnm^2)^2}{W_f}.
$$
Por (7), con $s_0=|S_0|$ y $\sum\omega_r^2=Pg$, el mayorante es $(\sqrt{8/3}+o(1))q_f s_0^2\sqrt{KPg}$. Se absorbe el error para $\xi,b$ fijos porque $s_0\asymp s$, $Pg\asymp s$ y $q_f\ge d$. Al sustituir $a/s_0\sim\log(1+\xi)/(\xi P)$, $g\sim(1-1/b)/(uL)$ y $K\sim n/P^2$, el coeficiente ante $n^{3/2}/(P^{3/2}\sqrt L)$ queda
$$
 (1-o(1))\frac{d^2}{q_f}m
 \left(\frac{\log(1+\xi)}{\xi}\right)^2\sqrt{\frac{3(1-1/b)}{8u}} .
$$
Primero se toma el límite inferior en $n$, luego $\xi\downarrow0$ y luego $b\to\infty$. El teorema de los números primos da (14) por suma parcial, uniformemente en el compacto de $u$ para cada par fijo de parámetros.

**Cambio de pesos.** Para $\zeta>0$ fijo pongo $b_i=f_i/(f_i+\zeta)^{2/3}$ y $l_i=f_i/(f_i+\zeta)^{1/3}$. Las derivadas en $[0,C]$ están acotadas en función de $\zeta$. Las medias quedan separadas de cero cuando $d$ lo está y $W_l\le\zeta^{-1/3}W_f$. En la eliminación anterior basta $W_l=O_\zeta(n^{0{,}97})$. En el conjunto retenido mediante **$l$** aplico
$$
 \Big(\sum l_iD^2\Big)^2\le\Big(\sum f_iD\Big)\Big(\sum b_iD^3\Big).
$$
El primer factor derecho se paga con $W_f$ por $D\ge L^3$ y el segundo se controla contando marcas con **$b$**. Así queda $d_l^2/q_b$. Tanto $l_i$ como $b_i^2$ difieren de $f_i^{2/3}$ en $O(\zeta^{2/3})$ uniformemente, separando $f_i\le\zeta$ y usando $1-(1+x)^{-a}\le ax$ en el resto. La media de $f^{2/3}$ es al menos $d/C^{1/3}$. Hacer $\zeta\downarrow0$ después del límite en $n$ da (12a), sin presuponer convergencia de las medias. Hölder confirma que el factor mejora o iguala $d^2/q_f$.

## 5. Cota de los pesos duales y los dos niveles

### Entradas sobre primos y sobre el perfil

Cotejé [Guth y Maynard, *New large value estimates for Dirichlet polynomials*, v2](https://arxiv.org/pdf/2405.20552v2#page=2), pp. 2–3 y la deducción en §13.2, pp. 50–51. El corolario 1.3 es uniforme para **todo** intervalo con $x^{17/30+\epsilon}\le y\le x^{0{,}99}$ y da
$$
 \pi(x+y)-\pi(x)=\frac y{\log x}
      +O_\epsilon\big(y\exp(-(\log x)^{1/4})\big).
$$
Con $\epsilon=1/10$ el umbral inferior es $2/3$. Las tres aplicaciones efectivas tienen exponentes de longitud $4/5$, $(e-1)/2$ y $1-\delta$, estrictamente interiores. Redondear extremos altera el recuento en $O(1)$ y deja esas holguras.

Para la versión principal este mismo corolario basta para el resto clásico usado aquí. En $[X,2X]$ se toman bloques de longitud $\lfloor X^{4/5}\rfloor$, con error trivial $O(X^{4/5})$ en uno incompleto. Reemplazar $1/\log x$ por $1/\log t$ integrado dentro de cada bloque cuesta en total $O(X^{4/5})$. El resto del corolario suma $O(Xe^{-(\log X)^{1/4}})$. Sumando por tramos diádicos hasta $\sqrt x$ y acotando el resto trivialmente se obtiene $\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)$. En la reserva de §7.1 del autor se puede tomar este último enunciado clásico directamente. Aplicado por suma parcial, el error de $S_n(c)+\log c$ es $O(L^{-2})$ en compactos interiores. Tomo los teoremas de primos como entradas, sin volver a demostrar la estimación de densidad de ceros.

En [B-106 §§2–5](../../packets/perfil/informe.md) se usa un solo perfil $U$ continuo lineal por tramos, no negativo y normalizado. Revisé su [programa](../../packets/perfil/verificar.py). Para longitud fija se puede llevar un término al nudo por maximización afín por tramos y luego completar la progresión. La simetría justifica las 30 anclas. Los eventos $a/d$ con $d\le1550$ distintos se separan en al menos $1550^{-2}$. Al bajar el paso $T$ el salto de recta es $c_j(a-dT)$ más la altura si entra un extremo. Entre eventos, cuando las ganadoras en los extremos difieren y una tercera las supera en su cruce, su pendiente está estrictamente entre las otras dos. Así se termina la subdivisión y el redondeo de cada trapecio es hacia arriba. En la cola de pasos menores que $1/M$ se pagan la altura del borde por $1/(2(M-1))$ y la variación de pendiente del perfil normalizado por $1/(32M^2)$. Para esto último cada salto positivo aporta a lo sumo $t^2/8$ por unidad al error del trapecio y la suma de saltos positivos es la mitad de la variación. Se resta un minorante de $\log M$. Se reproduce $J(U)<J$ sin depender del optimizador.

Aplicando (2) a $U(i/n)$ dividido por $n+O(1)$, la suma de cada clase antes de normalizar es $\le M_U(p/n)$. El exceso $M_U(t)-1/t$ es acotado por la variación de la extensión por cero y continuo salvo a lo sumo en recíprocos de enteros. En $[\rho,1]$ el teorema de los números primos da la integral contra $dt$ tras multiplicar por $L/n$. El tramo omitido cuesta $O_U(\rho)$ en límite superior. La normalización cuesta $O(L/n)$ en (18). Esto demuestra (18) con $c_*$ variable. Con el salto de §1 se obtiene $-\log c_*\ge1-J/L+o(1/L)$ y por ello (19). Para (20), en la cuenta de altura de §1 con $\theta=30303/50000$ se resta ahora la suma recíproca exacta sobre $(\theta n,n]$. Así
$$
 B_n\le \frac{J+\log(1/\theta)}{1-\theta}+o(1)<R
$$
eventualmente. El margen del término constante respecto a $R$ es pequeño y positivo.

### Reconstrucción de (22)–(22c)

Solo para estimar la distribución de alturas uso $U_i=nw_i/\tau$ y $M=\max U_i$. Aquí $1\le M\le R+o(1)<2$ y el coste extra de normalizar en $L\sum_{n/4<p\le n}(M_p(w/\tau)-1/p)$ es $O(1-\tau)=o(1)$ por (4), (18) y $L\sum_{n/4<p\le n}1/p=O(1)$. Esta banda está incluida en el corte. Para $1\le j<n$, $T_j$ es el máximo de $M$ y las sumas $U_i+U_{i+j}$, y $T_n=M$. El exceso $G_j=(T_j-n/j)_+$ se anula hasta $n/4$. En los primos $G_p\le nM_p(w/\tau)-n/p$. Si $j\le n-2$, al menos uno de los dos extremos de una pareja se puede mover para aumentar el paso en uno y en sentido inverso siempre se puede reducir. El máximo con $M$ conserva la cota $O(1/h)$ sobre el cambio de $T_j$. Se aísla $j=n$ pues en $n-1$ ya puede fallar ese argumento. En los bloques completos de longitud $\lfloor n^{4/5}\rfloor$ la oscilación de $G_j$ es $O(n^{-1/10})$ y el número de primos es $(1+o(1))\lfloor n^{4/5}\rfloor/L$ uniformemente. Al pagar el extremo y el bloque sobrante por $O(L n^{-1/5})$, se obtiene (22).

Con $e_n(r)=n^{-1}\#\{j:n/j\le r<T_j\}$, la integral hasta $2M$ es la media de $G_j$. Para $1\le r<M$ todos los $j\ge n/r$ cuentan, lo que aporta al menos $M-1-\log M$ a la integral. Queda (22a). Para $x,y<1$ no negativos, $1\le x+y<2$, tomo $E_x=\{i:U_i>Mx\}$ y análogamente $E_y$. Ambos contienen un máximo. Las listas $\min E_x-E_y$ y $E_x-\min E_y$ se tocan solo en la diferencia de mínimos. Al quitar el cero y olvidar el signo hay al menos $(|E_x|+|E_y|-2)/2$ pasos positivos. Cada uno cumple $T_j>M(x+y)$ y menos de $n/(M(x+y))$ pueden fallar la otra desigualdad. Esto prueba (22b), incluso con niveles repetidos, sin usar el extremo vacío $x=1$.

Sea $\sigma=1/3$, $w_0(x)=\sigma^{-1/3}-(2/3)x^{-1/3}$ y $a(x)=|E_x|/n$. El minorante lineal de $t^{2/3}$ en $[0,\sigma]$ unido a la función exacta en $[\sigma,1]$ tiene la representación integral de B-228. Al promediar en $t=U_i/M$ queda $M^{1/3}Q_n\ge \sigma^{-1/3}-M\int_\sigma^1w_0 a$. Aquí $Q_n=n^{-1}\sum_i U_i^{2/3}$. Con $\Delta w=w_0(x+\sigma)-w_0(x)\ge0$ los dos cargos al aplicar (22b) en $[\sigma,2\sigma)$ son
$$
 \begin{split}
 &\frac{2w_0(x)}{2x+\sigma}+\frac{\Delta w}{2x+2\sigma},\\
 &2M w_0(x)e_n(M(2x+\sigma))+M\Delta w\,e_n(M(2x+2\sigma)).
 \end{split}
$$
También se paga $O(1/n)$. El segundo uso de (22b) lleva dos copias del mismo nivel, por lo que su cargo se divide por dos. Al cambiar las dos variables, $dr=2M\,dx$ en ambos casos, se recupera exactamente $\Phi$ de (22c). En el solapamiento $[4/3,5/3]$, $w'_0((t-2\sigma)/2)/w'_0((t-\sigma)/2)\le(3/2)^{4/3}<2$ y la suma crece. Antes crece solo el primer sumando y después decrece el segundo. El máximo por la izquierda en $5/3$ es menor que $3/4$.

Verifiqué $C_0$ por una cuadratura distinta. En $[\sigma,1]$ se tiene $0<w_0<1$, $0<w_0'<1$ y $-4<w_0''<0$. Para el primer cargo, los dos sumandos tienen segundas derivadas acotadas en valor absoluto por $32$ y $16$, respectivamente, derivando los cocientes con denominadores $\ge1$. Con 64 subintervalos de ancho $r=\sigma/64$, el error del punto medio es $\le48\sigma r^2/24$. Sale $C_0\ge1{,}114134$. Para
$$
 F(M)=1{,}114-\tfrac34(J-M+1+\log M)-0{,}937M^{1/3}
$$
en $[1,2]$, $0<F''(M)\le 3/4+2\cdot0{,}937/9<1$. Se calcula un minorante de $F$ en la malla de paso $1/128$ y se resta $1/(8\cdot128^2)$ para el error de interpolación lineal. Queda $F\ge0{,}000222$. De (22a), (22c) y $\tau\to1$ sale (21) para **cada** minimizador. No se necesita que el minimizador sea único.

## 6. Volver a los huecos y las dos reservas

Con $\kappa>0$ fijo pongo $x=p_*\exp(-\kappa La_n)$, $y=p_*-x\sim\kappa p_*La_n$. Entonces $\log y/\log x\to(\alpha-\delta)/\alpha=(e-1)/2$. Por el corolario 1.3 la cantidad de primos de $(x,p_*]$ es $(\kappa/\alpha+o(1))p_* a_n$. Como $p_*/h=o(1)$ y $x\sim p_*$, el coste completo en (5) es $(\kappa/\alpha+o(1))a_n$. Para $\kappa=0$ la suma está vacía. La pérdida de masa $1-\tau=O(n^{-1/10})$ es $o(a_n)$.

Basta una subsucesión con $|G|=O(na_n)$, pues de lo contrario no hay fallo a escala acotada. El exceso sin peso de todas las clases es a lo sumo $n(S_n(c)-1)+\pi(n)+|G|=o(n)$ en $c=c_*-\kappa a_n$. Esto garantiza la hipótesis hasta la raíz en $u=\max(c_*,\alpha)$. Para $f=nw$, (12a) aporta $Q^{3/2}-o(1)$, la masa recíproca tiende a $1-\log2$ y (19) da
$$
 n^{(1-3u)/2}/\sqrt L\ \ge\
 (\exp(-3\alpha J/2)-o(1))a_n .
$$
Por tanto el exceso ponderado de (5) es al menos $(AQ^{3/2}-o(1))a_n$. Al dividir por $B_n/n\le R/n$ cuando el minorante es positivo se obtiene la cuota del dictamen. Si $\kappa<\alpha A Q^{3/2}$ quedan huecos en todo corte superior por inclusión de las familias de primos. Luego $\varepsilon_n\le c_*-\kappa a_n$ eventualmente. Se aproxima el extremo por debajo **después** del límite inferior. No se presupone que los umbrales de tamaño sean uniformes en $\kappa$. Sin (12a) ni (21), $d=\tau$ y $q_f^2\le R\tau$ dan $1/\sqrt R$ en el mismo cálculo.

**Criba de §7.1.** Para $Y$ enteros consecutivos mayores que $\sqrt Y$, $z=\lfloor\sqrt Y/\log Y\rfloor$, las fracciones reducidas de denominador $\le z$ están separadas en el círculo al menos por $z^{-2}$. La matriz de exponenciales tiene producto por su adjunta de norma $\le Y+O(z^2\log(2z))$ por suma absoluta en cada fila y serie armónica en ambas direcciones. Si hay $N$ primos, la suma sobre residuos reducidos de denominador $d$ de sus transformadas es $N\mu(d)$ por ser cada primo una unidad. Cauchy da la cota inferior $N^2\sum_{d\le z}\mu(d)^2/\varphi(d)$ de la energía. Agrupar $1/j$ por su radical da $\sum_{d\le z}\mu(d)^2/\varphi(d)\ge\sum_{j\le z}1/j$, incluido $d=1$. Por tanto $N\le(2+o(1))Y/\log Y$, también si $N=0$. Con $Y=p_*-\lfloor x\rfloor$ y $\log Y\sim(\alpha-\delta)L$ basta pagar $(2\kappa/(\alpha-\delta)+o(1))a_n$. El coeficiente de brecha es $(\alpha-\delta)A/(2\sqrt R)>0{,}03510$. Con el recuento sin celdas de B-218 la pérdida se paga por $R$ en vez de $\sqrt R$. Si además se omite B-106, (2) da $J=1$ con el teorema de los números primos y en (20) sirve $R=4$ tomando $\theta=1/2$. Se recalcula $A$ con ese $J$.

**Versión elemental.** Los primos de $(m,2m]$ dividen el binomial central, que a su vez tiene valoración en cada primo a lo sumo el número de sus potencias hasta $2m$. Así, por suma diádica para la cota superior y $4^m/(2m+1)$ para la inferior, $\vartheta(x)\asymp x$ tras quitar las potencias de orden $\ge2$ de coste $O(\sqrt x\log x)$. Resulta $\pi(x)\asymp x/\log x$. En el factorial, quitar suelos cuesta $O(\psi(x))=O(x)$ y las potencias altas cuestan $O(x)$ por convergencia de $\sum_{j\ge2}\log j/(j(j-1))$. Así $\sum_{p\le x}\log p/p=\log x+O(1)$ y la suma parcial da la precisión $O(1/L)$ de §1.

Con $h=\lfloor n^{4/5}\rfloor$ y $P=\max(p_*,n^\alpha)\asymp n^\alpha$, se elige $b$ fijo grande para tener $s\asymp P/L$. Para la segunda franja $(n^{0{,}38},n^{0{,}39}]$ de grado $D'$ la masa recíproca tiende a $\log(39/38)>0$. Por (4) y el resto chino, $\sum w d_S D'\gg1/L$ y $\sum w (D')^2=O(1)$, con error $O(n^{0{,}78}/h)=o(1/L)$. La parte de $d_S>H$ cuesta por Cauchy $O(s/\sqrt n)=o(1/L)$ en el cruce. Donde $1\le d_S\le H$, todo $D'$ cuenta como exceso. Se obtiene $\gg1/(L\sqrt s)\gg b_n$. Ahora $1-\tau=O(n^{-1/5})=o(b_n)$ y al bajar el corte en $\kappa b_n$ la criba precedente, con $\log Y\sim(\alpha/2)L$, cuesta a lo sumo $(4\kappa/\alpha+o(1))b_n$. Una constante $\kappa>0$ pequeña fija deja margen. Así se prueba (25) sin usar los teoremas de primos en intervalos cortos, los perfiles ni los determinantes.

## 7. Aplicación exacta a B-229 §8

En esta sección uso la notación de B-229, con $Q=n/L$, $R=n^{1-\delta}/\sqrt L$, $\nu=R/Q$, $h=\lfloor n^{9/10}\rfloor$, $a_n$ el máximo de la primera diferencia relativa en coberturas fraccionarias completas y $C=(1-\log2)\sqrt{3/(8\alpha)}$. El corte inferior es ahora $P=n^\alpha$. Para $D$ de $(P,\sqrt n]$ y $G=(D-1)_+$, tomo $W=\sum G=o(n)$. Para cualquier peso de (21) con media $\bar f=d+o(1)$, $0\le f_i\le1$ y $|f_{i+1}-f_i|\le1/h$, se tiene $q_f^2\le\bar f$. Aplicar (12) con $u=\alpha$, $v=1/2$ da
$$
 \sum f_iG(i)\ge(Cd^{3/2}-o(1))R .
$$
Si $\bar f=0$ o tiende a cero basta la no negatividad. La estimación es uniforme bajo $W/n\le r_n\to0$, pues una familia de fallos daría una sucesión contradictoria. Para $E\subset I$ de tamaño $dn$ se toma $f_i=h^{-1}\sum_{j<h}1_E(i+j)$, $0\le j<h$. Su media difiere de $d$ en $\le h/n$ y las ventanas contiguas difieren en $\le1/h$. Al cambiar el orden de suma se obtiene el refuerzo de (2) de B-229. No se necesita un óptimo dual ni (12a).

Revisé el uso posterior en el informe y el [dictamen previo](../lectura_brecha_parejas/informe.md). Para las tres reservas, el gasto por celda de paso está acotado por uno y la densidad por término con velocidad $v+jd_0\ne0$ es $wd_0/(2\cdot10^{14}|v+jd_0|)$ para cada orientación. El recorte en uno conserva la velocidad. Los redondeos por defecto en densidad y exceso en el techo de $\log N-b_0$ hacen de (15) una cota suficiente. Se reproducen sus tres techos. Para pasar a primos basta fijar un radio $\eta<1/(4N)$ pequeño, emparejar por orden en el intervalo de pasos y promediar traslaciones. El error de posición es $o(1)$ por $j\le N$ fijo y $2\lfloor\eta n\rfloor<p$. En el interior la convexidad de la parte positiva permite promediar el déficit de (15) y en los bordes basta la reserva uniforme, de coste $O_N(\eta)$ en la media normalizada. Su holgura deja (8) para todo $E$ con el mismo plan.

Cada sitio nuevo que cubren los primos superiores recibe exactamente un testigo. Los primos bajos corresponden a $(P,n/2]$ y los superiores a $(n/2,n]$. Para todo reparto entero y topes $0\le b_p\le1$ que cumplan $V+\sum_{p\in J}(1-b_p)\le kR$, donde $J$ son los superiores con dos sitios y $V$ los huecos finales, se cumple $W=o(n)$ por la capacidad total. Al trasladar las clases, solo los $j$ primeros sitios carecen de preimagen. Conservar el primer testigo de cada pareja y el segundo con probabilidad $b_p$ paga a lo sumo $V+\sum(1-b_p)+(h-1)/2$ en (9). Se obtiene **una misma distribución** para todos los precios finitos no negativos tras fijar reparto, plan y topes. No se afirma unicidad ni un minimizador común. La reserva de proporción $t\nu$ de cada primo deja $(t/2+o(1))R$ para depósitos individuales. En (10), $h=o(R)$ y el factor $1-t\nu$ del exceso altera su minorante en $o(R)$. El máximo de $tb_0z^2-Cz^3$ para $z\ge0$ ocurre en $2tb_0/(3C)$. De ahí
$$
 k<t(1/2-a)-4(tb_0)^3/(27C^2).
$$

| Plan | $t$ | $k$ válido en B-229 (1) |
|---|---:|---:|
| 48 | 0,857 | 0,21439 |
| 50 | 0,822 | 0,21467 |
| 19 | 2,29 | 0,16884 |

En concreto la masa total de parejas de cada diferencia $p\in J$ queda acotada por $(1-t\nu)b_p$ y solo se usan desplazamientos permitidos de las parejas del reparto. Cada fila puede requerir otra distribución.

* Para cualquier subconjunto de superiores de tamaño $M$, con los bajos hasta $n/2$, el paso de clases completas de B-229 §4 conserva el factor $1-t\nu$ en el coste de sus $H$ huecos. Escribo $H$ para el mínimo de huecos enteros y $H^*$ para el mínimo del defecto agregado fraccionario en esa misma familia. Si $H^*>0$, al llenar carencias se descarta la rama cero de la cota y se obtiene $(H-H^*)/R\ge t((H+M)/Q-a)-4(tb_0)^3/(27C^2)-o(1)$. Si $H/n$ queda separado de cero basta $H^*=O(Q)$ y $\nu H=o(H)$. Si $H=o(n)$ vale el control de $W$ ya usado. Por [B-222 §3](../../packets/paresfinales/informe.md) y [B-224 (9)](../../packets/defecto_mitad/informe.md), el defecto fraccionario anterior a la mitad superior es $H_0^*>0{,}537282Q$. Cada superior reduce el defecto en a lo sumo dos, así que $H+M\ge H_0^*/2$. Con la reserva uniforme y $t=0{,}417$ se obtiene **$H>H^*+0{,}07475R$ si $H^*>0$**. Si $M=0$, el plan 19 da **$H>H_0^*+0{,}25421R$**. Con todos los primos $H^*=0$ eventualmente por B-107 y esta comparación no excluye cobertura.
* Para cualquier conjunto $T$ de superiores con precio fraccionario mínimo $P_n^*(T)>0$ y $V\le kR$, quitar de $J\cap T$ hasta $kR-V$ unidades de masa, permitiendo una última fracción, no puede agotar todas las diferencias. De lo contrario el nuevo precio sería cero. Resulta $|J\cap T|+V\ge kR+P_n^*(T)/(1-t\nu)$. Para $T=(n/2,a_n n]\cap\mathbb P$ la factibilidad proviene de B-107. Hace falta al menos una pareja porque $H_0^*>0{,}537282Q$ y hay $(1/2+o(1))Q$ superiores. Hay finitos primeros primos posibles. El mínimo del precio se alcanza por compacidad y es positivo por maximalidad de $a_n$. Abrir el extremo derecho permitiría precio cero. Con el plan 50, **$|J\cap T|+V>0{,}21467R$** para todo reparto, trivialmente también si $V>0{,}21467R$.
* Con **$V=o(R)$**, el intervalo cerrado de longitud $0{,}2146n\nu$ que termina en $a_n n$ contiene $(0{,}2146+o(1))R$ primos por el corolario 1.3. Su inicio es comparable con $n$, $\log x/L\to1$ y la longitud es $x^{1-\delta+o(1)}$. Incluir el extremo inicial cuesta a lo sumo uno. Como no se repiten diferencias, quedan **más de $0{,}00006R$** parejas estrictamente antes de $(a_n-0{,}2146\nu)n$.
* En el mismo régimen, para $T_1=(n/2,n]\cap\mathbb P$ y $T_{3/4}=(n/2,3n/4]\cap\mathbb P$, el exceso $|J\cap T|+V-P_n^*(T)$ supera, respectivamente, **$0{,}25421R$ y $0{,}21760R$**. Se usa $1/(1-t\nu)\ge1+t\nu$ y los minorantes $0{,}037282Q$, $0{,}0035738Q$ de B-224 (9). Las sumas exactas de coeficientes son $0{,}25421578$ y $0{,}2176076636$. El reparto entero es común. Las cuotas pueden solaparse y no se suman.

Se mantienen las hipótesis sobre $V$ allí donde se usan. La existencia de elecciones enteras con $V=o(R)$ queda abierta. La comparación de primeras diferencias es finita y no altera el límite de $a_n$.

## 8. Evidencia y límites de la revisión

Revisión de Codex, agente `lectura_exponentes`, 26 de diciembre de 2026. La asignación B-228 de revisor figura con base `c3f963cf8e8107994270c551a4c0ff5ed1487eaa` y clave `2e4d164ef099ea0754e67d58f1841d3856a34a201dc8414daee181dbd160bc01`. La copia `ba52922b408b084c871ec6578fafd0805bf71de5`, versiones **68/9/107**, solo añade la reserva frente a esa base. Sin remoto configurado. Al inicio `main` coincidía con la copia. Al cotejar `main` en `f851ef628fbff6bd8701a5c10534b990c90633c2`, versiones **68/10/109**, las fichas, reservas y relevos de B-228 y B-229 seguían idénticos y no cambió ninguna fuente usada aquí.

Leí las seis fuentes de B-228, el informe y el verificador de producción, B-106 y las partes pertinentes de B-218, incluida la prueba de recuento en curvas. Los textos de la ronda 6 y el desarrollo de segundo orden de B-213 son antecedentes. La prueba necesita la dualidad finita, que se demuestra directamente. La idea de suavizar el minimizador procede de `lectura_incidencias` y el paso sin peso hasta la raíz, del orquestador. Para B-229 leí su informe y programa, la aplicación de su dictamen previo y los argumentos de B-107, B-222 y B-224 para factibilidad, precios y definición de primera pareja. Este examen no constituye un segundo dictamen global de esos antecedentes. No repetí búsquedas de perfiles ni optimizaciones.

| Fuente | SHA-256 |
|---|---|
| [B-228 informe](../../packets/brecha_entera/informe.md) | `91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585` |
| [B-228 verificador](../../packets/brecha_entera/verificar.py) | `59cfa15c4f98b46691d5ece41b63fa7427238cb8f4f4ef542617035084c70dc0` |
| [B-229 informe](../../packets/brecha_parejas/informe.md) | `ebe9e6f295751374ca8c0e15def8889d3c91c46b92230a90c788487c5bdedaf3` |
| [B-229 verificador](../../packets/brecha_parejas/verificar.py) | `74cf6e6481c067f5fbc5c689701cb938c0734e75d11ebd9ba09309a23f564bb8` |
| [B-229 revisión anterior](../lectura_brecha_parejas/informe.md) | `235a77ce827791a290fa2a8dbbe988c8110fbd6848da2dd5622614a55ab0817f` |
| [B-218 informe](../../packets/incidencias_altas/informe.md) | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| [B-106 informe](../../packets/perfil/informe.md) | `96d95b2be87923e95e72d2526984f12881b9174a18a6bca80abc20c9cca26421` |
| [B-106 verificador](../../packets/perfil/verificar.py) | `9336a9702470f23c9cf41b84e53b0b4b9026b874e1a4ab2c5f5d4539e28c8878` |
| [B-107 informe](../../packets/fraccional/informe.md) | `ce39e406215285ddef1c0c98d027976006a675f8e3939b9649b9c4192ffac999` |
| [B-222 informe](../../packets/paresfinales/informe.md) | `a85272d3f3f121c7f8706cabf58872b051ac62a2c9300b659fc117a52ed802c9` |
| [B-224 informe](../../packets/defecto_mitad/informe.md) | `87e6e801e15e22590cb7848578abb53c1ef44e5af2d31151da1ffa57e1cb8290` |
| Guth y Maynard, PDF arXiv 2405.20552v2 | `915392cf7d0ecd108479814a9a1481e23423ef63415776471cec3975ae482cae` |
| Xu, PDF arXiv 2612.26206v1 | `c4e2c7cb71b5b0416aa5411e41b1a1d25b93193141a0bf959566a45c2ae641d6` |
| Binyamini, Cluckers y Novikov, PDF arXiv 2302.04209v2 | `bf87250c4af45e5a7f2d924312d1b3c04a5c28a0014457a10fb0b159c95a202d` |
| [Control de esta revisión](control.py) | `1812457fc607b083137f0b54bce23bd232f4aa5a31498f1b4f5e8bc493b2d380` |

Cotejé los SHA-256 de las seis fuentes de la ficha y las evidencias de los dos productores contra el catálogo. Concatenando por ruta ordenada cada huella, dos espacios, ruta y salto LF, las huellas SHA-256 de las tres listas son, en ese orden, `d6b192ba9b6494b61a43974cf4930570f3e6a9eaedf81a65e8b14d4db3c5b83f`, `cd8935cf6c794a1e250a5985a4a5056018e51da164363cffe821b5a77121cb72` y `219dab1ce56a1db5852dfc181c2d395c1bb2ea4fbddeb8826ae9d03d1b473d59`.

### Controles

En Python 3.12.14 ejecuté desde la raíz de la copia estas órdenes para `PROGRAMA` igual a `research/reviews/lectura_exponentes/control.py` y a `research/packets/NOMBRE/verificar.py` con los siete nombres de la tabla. Los positivos dieron código 0 y `CONTROL_OK`. Las alteraciones dieron código 10 y `VIOLATION:`. Se reprodujo cada salida con y sin optimización.

```sh
python3 -B PROGRAMA
python3 -B PROGRAMA --self-test
python3 -B -O PROGRAMA
python3 -B -O PROGRAMA --self-test
```

| Nombre | Evidencia positiva | Alteración rechazada |
|---|---|---|
| `brecha_entera` | 5.992 promedios, 360 pruebas de salto y 1.596 determinantes | Capacidad de clase al cerrar el ciclo |
| `incidencias_altas` | 3.231 perfiles y 5.547 marcas | Valoración por pendiente |
| `perfil` | 239.380 intervalos y $J(U)<0{,}14923041$ | Suma directa en la fase 0 |
| `brecha_parejas` | Techos por $10^9$ de 370.748.838, 124.460.052 y 108.460.631 | Presupuesto del plan 19 |
| `paresfinales` | 80.364 y 32.242 intervalos | Suma en una fase |
| `fraccional` | 24.684 filas y margen superior a 0,148821703710 | Margen exigido mayor que uno |
| `defecto_mitad` | Seis tablas y sus márgenes | Presupuesto de paso |

El [control independiente](control.py) no importa los programas anteriores. Sus dos salidas son

```text
CONTROL_OK saltos 297 n23 [23, 21, 17] ventanas 3549 niveles (3270, 17693, 3270) celda (10, 38, [2, 8], [16]) cotas ([1114134, 222], [952016, 817130, 351014, 1568379, 909407, 85693, 2143943, 2146769, 1688438, 2542196, 747502, 2542157, 2176076])
VIOLATION: falta el primo del salto 3 (2, 1) 1
```

* En $n=3$ el valor a la izquierda es exactamente uno y en el corte vale $1/3$. Se comprueban también los dos óptimos de $n=6$. La mutación omite en la cobertura de $n=3$ la clase del 2 que cubre 1 y 3. En (5) la masa de los huecos sería $0\ge2/3$. La primera versión de mi ensayo de $n=3$ reutilizaba por error la clase del 3 de la cobertura en el problema que solo admite el 3. El contraste con el dual la rechazó y se corrigió a la distribución uniforme para ese problema.
* En $n=23$ se enumeran las clases hasta 11. Para los cuatro primos restantes se maximiza el número $k$ de parejas disjuntas de huecos con diferencias distintas. Con $H$ huecos se cubren exactamente $\min(H,4+k)$ en el óptimo de la continuación. En efecto un reparto da esa cota superior y después de elegir las parejas se dedica cada primo sobrante a un sitio libre mientras lo haya. Se recuperan los máximos $23,21,17$ y el test fraccionario de grado $74394429/74364290$.
* Se ensayan 3.549 ventanas de indicadores y 3.270 perfiles de alturas en $\{0,1,3\}$. En cada perfil se verifican (22b) para todos los niveles reales particionando en 17.693 tramos en total y el balance por capas. En cada rectángulo de niveles las cardinalidades son constantes, se subdivide la suma de umbrales en los saltos de $e_n$ y se toma el límite por la izquierda del extremo alto de cada tramo. Para (12a) se usan $f=(r^3-1)/64$, $\zeta=1/64$, $r\in\{1,2,4\}$, lo que deja racionales los tres pesos.
* Para $n=3^{19}$ y $P=3^7$ se construyen diez pares disjuntos en la primera celda de anchura exacta $P^2n^{-0{,}102}$. En 2203 se fuerzan cinco marcas de índice 23 y cinco de índice 24. En 2207 se fuerzan las diez de índice 120. Se escogen los orígenes por el resto chino y se leen de ellos las clases de los extremos. Hay 38 marcas en esas filas. Se comprueba el traslado, la suma por bloques para el peso $\min(h,i,n+1-i)/h$, Cauchy y los factores $2203^2\,2207^8$ del determinante de grado tres tras quitar factoriales. En otra prueba, sintética, se exige $7^{16}$ en la base de grado cuatro sobre $Y=1+(X-1003)^2$. El ensayo no presupone que una celda finita alcance el umbral asintótico.
* Las dos primeras cotas son pisos de minorantes a escala $10^6$ para $C_0$ y el margen en $M$. A escala $10^7$ siguen las tres brechas, las cuotas de huecos para $\kappa=0,0{,}04,0{,}09$, los planes 48, 50, 19, los defectos antes de la mitad superior y con subfamilia arbitraria y los dos precios. Las raíces se encierran por potencias enteras. Para $\log x$ se usa la serie de $-\log(1-z)$ con $z=1-1/x$ y 48 términos, acotando el resto por $z^{49}/(49(1-z))$. Para la exponencial positiva se suma hasta grado 16 y se domina la cola por la geométrica de razón $x/18$. Se calcula $e$ elevando a la cuarta la estimación en $1/4$. Ninguna comparación usa coma flotante.

Pasaron `git diff --check` y `python3 tools/check_public.py` en la copia asignada con 2.212 archivos y `Control local OK`. Ejecuté además `git diff --no-index --check /dev/null RUTA` para los dos archivos nuevos. En ambos casos devolvió 1 por la diferencia con el vacío y ningún diagnóstico de blancos. Solo se añadieron los dos archivos de esta revisión.

**Primer paso siguiente.** A partir de la alternativa dual finita, formalizar (4)–(5) para dos familias anidadas de módulos y una subfamilia sobre la que se mide el exceso. Conservar como término separado el coste de todas las clases añadidas y contrastar el tipo con el ejemplo de $n=3$. La revisión no da un umbral efectivo de tamaño ni una ganancia de potencia frente a (12). Ambas preguntas originales siguen abiertas.
