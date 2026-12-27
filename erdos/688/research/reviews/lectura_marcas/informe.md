# B-231 · Revisión de las marcas de una tercera familia

Codex, revisión matemática independiente de `lectura_marcas`, 26 de diciembre de 2026. Producción de `marca_alta`, [informe](../../packets/marca_alta/informe.md) y [control de autor](../../packets/marca_alta/verificar.py). El lote 95 se reservó sobre `a5f8035d8083af74c6006a5b3c281dfb067385e0` y la copia `r20/lectura_marcas` parte de `718978d565cf2ff81c3e9c9751707d2218713401`, versiones 69/10/110. Entre ambas solo cambia la reserva en el catálogo, clave `ef691191d9736fdb64c2b25dd2b1de0a523c68cc08555e0e0033c6ffd0b7410b`. La referencia local `main` al empezar coincidía con la copia. Sin remoto configurado.

## Pregunta y plan de refutación

Para cada entero grande $n$ y $1/e\le u<v<1/2$ fijos se escoge una clase por primo de $P=(n^u,n^v]\cap\mathbb P$. En $[1,n]$ con probabilidad uniforme, $I_p$ indica esa clase, $D_S=\sum_{p\in S}I_p$, $s_S=\sum_{p\in S}1/p$, $D=D_P$, $s=s_P$, $w=\mathbb E(D-1)_+$. Pregunto si se justifican la reducción a $H_T=\{D\ge T\}$ y la sustitución por la cola binomial **después** de optimizar las pruebas, hasta la escala anunciada. El objetivo de esta vía para el #688 sería excluir uniformemente $w\to0$ para alguna banda fija.

Empiezo por intentar romper el recorte en las diagonales de grado uno y en un conjunto diminuto. Después busco pérdidas de constantes al proyectar, pasos que usen independencia tras revelar las monedas, intervalos que escapen a la descomposición simultánea, costes en el borde de B-218 y fallos de multiplicidad o centrado en el modelo. Me detendré con el primer paso inválido en cada cadena o con una reconstrucción y sus hipótesis explícitas. Separo las premisas condicionales de B-227 del resto y compruebo el ensayo propuesto al final.

## Dictamen

**Favorable a los enunciados escritos, dentro de los límites siguientes.** Revisé las 591 líneas del informe y las 510 del programa sobre las huellas del §8. La barrera de §6 distingue una muestra aleatoria de una familia elegida al final en una estructura de incidencia. No resuelve el caso aritmético. No hay mejora incondicional de $1/e$.

| Pasaje del autor | Resultado de la revisión |
|---|---|
| §1, (1)–(5) | Válido para el intervalo original, con masas mínimas donde se divide por ellas. |
| §§2.1–2.3, (6)–(9b) | Válido al permitir elegir de nuevo las dos familias. El error del refinamiento con $\Delta_{A,B}$ sigue usando $\Delta$ de toda la banda. |
| §2.4, (9c) y productos escalares | Válido. Solo el sumando que contiene $G$ requiere el factor de Krivine al normalizar los vectores. |
| §§3–4.3, (10)–(14) | Válido con las clases y la reserva fijadas antes de muestrear. Los dos extremos, sus particiones y sus valores pueden elegirse después. |
| §4.4, (14a)–(14b) | Válido para la malla completa en **los dos extremos**. (14b) usa el tercer momento recortado de B-218. |
| §5.1, (15)–(16) | Válido con reserva completa. La vuelta (16) cambia umbral, masa mínima y pruebas. |
| §5.2 y §7.1 | Implicaciones correctas. Las cotas invocadas de B-227 siguen siendo premisas aquí. Falta la uniformidad del margen inferior o de la existencia del corte de poco flujo. |
| §6, (17)–(20) | Válido en el modelo. Los coeficientes alcanzados corresponden al término de diagonal, con $\Delta_{A,B}$ en (20). La malla no preserva la progresión de intersección. |

## 1. Doble centrado y cuantificadores

Con $1\le a_p\le p$ y $j_p=(x-a_p)/p\bmod p$ donde $I_p=1$, cada fila admite una partición en hasta $H_p$ intervalos cíclicos no vacíos, con $1\le H_p\le\lfloor n/p^2\rfloor$. Las máscaras reales $f_i$ tienen módulo a lo sumo uno y son constantes en cada celda $i=(p,J)$. En $S$ de masa positiva, $b_S=\sum_i\alpha_i f_i$, $\alpha_i=|J|/(p^2s_S)$, $y_p=I_p(f_p(j_p)-b_S)$, $X_S=\sum_{p\in S} y_p$. Se toma $A\cap B=\varnothing$, $s_A,s_B\ge\gamma>0$ fija en los máximos $G_\gamma(\phi)=\max|\mathbb E\phi X_A X_B|$, $L_\gamma(H)=\max\mathbb E1_H|X_A X_B|$, con cero si faltan pruebas. El superíndice $C$ exige evitar $C$.

Para $I_i=I_p1_{j_p\in J}$, $R_{ij}=\mathbb E\phi I_i I_j$ y pesos $\beta$ en el otro lado, la matriz que actúa en $f,g$ es
$$
 (I-\alpha{\bf1}^{\mathsf T})R(I-{\bf1}\beta^{\mathsf T}).
$$
Sus márgenes se anulan. Esto fija la orientación de (1) incluso con celdas desiguales. El máximo absoluto de una función afín por coordenada, y también el máximo de la suma de módulos, se realizan en vértices por convexidad separada. Con las pruebas fijas, las dos masas de signos opuestos de $1_H X_A X_B$ suman la norma uno y se diferencian en la integral firmada. Elegir la mayor demuestra (2) para cualquier marca real entre cero y $1_H$. Con $|\phi|\le1_H$ se alcanza la norma uno.

El resto chino da $n/(pq)+O(1)$ para cada pareja distinta, incluida la clase cero. Descontar la diagonal recíproca cuesta $\sum p^{-2}\le n^{-u}s$. La masa $s=s_0+O(1/\log n)$, $s_0=\log(v/u)$, resulta de $\sum_{p\le x}\log(p)/p=\log x+O(1)$ por sumación parcial. El cambio de los suelos del factorial cuesta $O(x)$ por la cota diádica del coeficiente central, y las potencias segundas y superiores aportan $O(x)$ porque $\sum_{j\ge2}\log(j)/(j(j-1))$ converge. Así se obtienen (3) y $\mathbb E D^2=O(1)$ sin periodicidad global.

Escribo $E=\{D\ge2\}$, $\Delta(H)=\mathbb E1_H D$ y análogamente $\Delta_{A,B}$ con $D_A+D_B$. Tenemos $\Delta(H_T)\le2w$ y $(T-1)\Delta(H_T)\le\mathbb E D(D-1)$ para $T\ge2$. En $E$, para coeficientes con $\sum c_p/p=0$ y $|c_p|\le M$,
$$
 \mathbb E1_E\Big(\sum c_p I_p\Big)^2
 \le 2M^2 w-\sum c_p^2/p^2+(\sum|c_p|)^2/n.
$$
Los términos cruzados no cambian al ampliar a todo el intervalo. Con $c_p=1_{p\in S}/s_S-1_{p\in C}/s_C$, para $S=A,B$ y $s_C\ge\gamma$, los dos cuadrados tienen coste $O_\gamma(w+n^{2v-1})$. En $D_C<T$ se cobra $\mathbb E1_{E\cap\{D_C<T\}}D_C^2\le2Tw$. De $2D_A D_B\le D_A^2+D_B^2$ en $E$ se sigue (5). Esto excluye una diferencia de orden uno con la prueba sin marca si $Tw=o(1)$. No excluye los cuantiles altos.

## 2. Reconstrucción de las constantes

### 2.1. Partición escalar y recorte

Sea $S$ un lado, $d=D_S$, $X=X_S$, $V=\sum_{p\in S}y_p^2$. En cada intervalo de razón $3/2$, ordenar por $(m_p(f)-b_S)/p$, con $m_p$ la media de la fila, limita la suma de oscilaciones de los bloques completos por $4/P_0$ si $P_0$ es el extremo inferior. Los últimos bloques incompletos se rellenan con ceros hasta el mismo $k$ par comparable a $\log(2n)$. Cada mitad de un bloque completo tiene al menos $2/5$ de la masa del bloque, pues sus pesos y los de la otra mitad difieren a lo sumo por un factor $3/2$. La pérdida de masa de los incompletos y el error en las semisumas centradas son $O(k\sum P_0^{-1})=O(kn^{-u})$. Por ello todas las mitades tienen masa $\ge\gamma/3$ eventualmente y el cambio en sus centros es $O_\gamma(kn^{-u})$.

Se reparte cada bloque por mitades uniformes, independientemente de los demás. Antes del recentrado, el producto es $X^2/4-Z^2$, $2Z=\sum_p\sigma_p y_p$. En cada bloque las covarianzas entre signos de posiciones distintas valen $-1/(k-1)$ por suma nula, y entre bloques son cero. Por tanto
$$
 4\mathbf E Z^2=\frac{kV-\sum_{\text{bloques}}(\sum y_p)^2}{k-1}.
$$
En cada mitad el recentrado introduce un error de tamaño $O_\gamma(kn^{v/2-u})\sqrt d$ porque $d\le n^v$. La media del módulo de cada suma original es $\ll |X|+\sqrt d$ por la identidad y $V\le4d$. El cambio de producto esperado, incluido el término de segundo orden, es $o_\gamma(1/\log n)(X^2+d)$. Se sigue
$$
 4\mathbf E(X_{S_1}X_{S_2})\ge X^2-V-O_\gamma((X^2+d)/\log(2n)).
$$
Con $V\le(1-b_S^2)d-2b_S X\le d+2|X|$ resulta (9).

En $H\subset H_T$ con $T\ge2$ se tiene $2|X|\le(X^2+D)/\sqrt T$. Sumar en $A,B$ y promediar en $1_H$ da, con $S_2'=X_A^2+X_B^2$ y $\epsilon_n=1/\log(2n)+1/\sqrt T$,
$$
 (1-O_\gamma(\epsilon_n))\mathbb E1_H S_2'
 \le 8G_{\gamma/3}(1_H)+\Delta_{A,B}(H)+O_\gamma(\epsilon_n)\Delta(H).
$$
La división por dos da (6). Para (7), (2) añade a la mitad de esa cota otro $G_{\gamma/3}(1_H)/2$, de donde $5/2$ y $1/4$. Se puede mantener la exclusión de una tercera familia porque cada nueva prueba usa solo un subconjunto del lado de partida. Para comparar **todas** las marcas se fija $H_T$ con independencia del soporte más pequeño. El cambio de pruebas es esencial. Para $T\to\infty$ se verifica así, en particular,
$$
 L_\gamma(H)\le (4+o(1))G_{\gamma/3}(1_H)+(1/2+o(1))\Delta(H),
$$
y para cualquier $0\le\phi\le1_H$ y extremos fijos,
$$
 |\mathbb E\phi X_A X_B|\le(5/2+o(1))G_{\gamma/3}(1_H)
  +\tfrac14\Delta_{A,B}(H)+o(1)\Delta(H).
$$
Los errores relativos son $O_\gamma(\epsilon_n)$. En particular sirve $\phi=1_{D_C\ge t}$ con $H=H_T$ y $t\ge T$.

La cota opuesta $L_\gamma(H)\ge(1/6-o(1))\Delta(H)$ para $T\to\infty$ presupone $H_p\ge2$ y $\gamma<s_0/2$. Las dos constantes de fila $1,-(p-1)/(p+1)$ en los tamaños $(p-1)/2,(p+1)/2$ dan media cero. Asignar cada primo al azar con probabilidades iguales a uno de los dos lados y sortear signos independientes equiprobables da, para $D=d_0$ y $D_A=m$, primer momento absoluto del producto $\ge(1-O(n^{-u}))\sqrt{m(d_0-m)}/3$ por el cuarto momento $\le3$ veces el segundo al cuadrado. Se usa $\sqrt{m(d_0-m)}\ge 2m(d_0-m)/d_0$ y media $d_0(d_0-1)/4$ del radicando. Las divisiones inadmisibles tienen probabilidad $O_\gamma(n^{-u})$ por la varianza de la masa, y su coste se acota **después** de promediar signos, por $O_\gamma(d_0n^{-u})$. Esto conserva escala incluso en un solo sitio.

### 2.2. Intervalo entero, (9a)–(9b)

Escribo $S=X_A^2+X_B^2$, $V=V_A+V_B$, $G=G_{\gamma/3}(1)$. Fuera de $E$ no coinciden dos mitades. La versión anterior a simplificar $V$ da $\mathbb E1_E(S-V)\le8G+O_\gamma(1/\log(2n))\mathbb E1_E(S+D)$. Primero se absorbe usando $V\le4D$ y después se sustituye $\mathbb E1_E S\ll G+\Delta(E)$ en el error. En $H$ se controla $\mathbb E1_H(V-D)$ por arriba con $O_\gamma(T^{-1/2})(G+\Delta(E))$.

En $E\setminus H$, pongo $Z=\pm X_A X_B$. Para un lado de grado $d>0$, maximizar en el centro da $V_S\le d+X_S^2/d$. El presupuesto $d+X_S^2-V_S$ aporta por tanto $X_S^2/2$ si $d\ge2$ y exactamente una unidad si $d=1$. Es cero con grado cero. Si ambos grados son al menos dos, sus contribuciones cubren $2c|Z|$ para $c\le1/4$. Si ambos son uno, cubren $8c\le2$. En el caso mixto se necesita a lo sumo $\max_z(4c|z|-z^2/2)=8c^2\le1$ de la unidad libre. El límite $1/4$ de esta desigualdad puntual se ve al acercar ambos módulos a dos con ambos grados uno. Este caso no prueba que la constante global sea óptima.

Así $V-S-2cZ\le D$ en el complemento. Al añadir $2c\,\mathbb E1_E Z\le2cG$ y descontar el complemento se obtiene
$$
 \mathbb E1_H(S+2cZ)\le (8+2c+o(1))G+(1+o(1))\Delta(E).
$$
Con $c=0$ y $S\ge2|Z|$ sale (9a). Para $0\le\phi\le1_H$, tomando el signo de $Z$ según $\mathbb E\phi Z$, se tiene $2(1+c)\phi Z\le1_H(S+2cZ)$ incluso donde $Z<0$. Con $c=1/4$ salen $(8+1/2)/(5/2)=17/5$ y $2/5$. Si ambos centros son cero, $V\le D$ en todo punto y $S+2Z\ge0$. Sirve $c=1$ con cualquier $H\subset E$, dando $5/2$ y $1/4$.

### 2.3. Extensión vectorial y (9c)

Trabajo con vectores reales de norma a lo sumo uno. Para una matriz fija de coeficientes de (1), completar a norma uno en direcciones ortogonales separadas conserva cada producto cruzado. Las potencias tensoriales impares de ambos lados, con pesos cuadrados $a^{2j+1}/(2j+1)!$, $a=\log(1+\sqrt2)$, y signo $(-1)^j$ en el segundo, dan norma uno por $\sinh a=1$ y producto $\sin(a\langle u,v\rangle)$. Basta una gaussiana en el espacio generado por la lista finita resultante. La probabilidad de signos distintos es el ángulo dividido por $\pi$. El producto medio de signos vale $(2a/\pi)\langle u,v\rangle$ porque $a<\pi/2$. Aplicado a una **forma firmada** el coste de Krivine es $K_*=\pi/(2a)$. Usar solo este paso sobre una marca óptima para la norma uno multiplicaría también la diagonal.

Para evitarlo revisé la existencia de las leyes de (9c). En $k>h(1+\varepsilon)/\varepsilon$ coordenadas activas, sea $U$ el núcleo de las $h$ restricciones. Las matrices semidefinidas positivas de traza uno soportadas en $U$ forman un convexo compacto no vacío. Si ningún $V_0$ cumple $(1+\varepsilon)\operatorname{diag}(V_0)-V_0\succeq0$, el convexo compacto de las diferencias y el cono positivo cerrado se separan estrictamente. El separador $Y$ es semidefinido positivo porque su funcional de traza está acotada inferiormente en todo el cono, cuyo ínfimo es entonces cero. Las proyecciones sobre rectas de $U$ implican que $(1+\varepsilon)\operatorname{diag}(Y)-Y$ es estrictamente negativa en $U$. Se quitan filas y columnas de diagonal nula, que eran nulas por los menores de orden dos. Por congruencia se obtiene $(1+\varepsilon)I-\widetilde Y$ en el resto, con $\widetilde Y\succeq0$ de traza a lo sumo $k$. El índice negativo es a lo sumo $k/(1+\varepsilon)$, pero $\dim U\ge k-h>k/(1+\varepsilon)$. Esto contradice la separación.

Sea $V_0=\sum\lambda_i v_i v_i^{\mathsf T}$ con vectores unitarios. El paso a distancias $a_i,b_i$ hacia las dos caras tiene media condicional cero y segundo momento $a_i b_i v_i v_i^{\mathsf T}$ al ponderar el paso positivo por $b_i/(a_i+b_i)$. Escoger la dirección con peso $\lambda_i/(a_i b_i)$ da un múltiplo de $V_0$. Se fija al menos una coordenada y el incremento está en el núcleo. Con a lo sumo $h(1+\varepsilon)/\varepsilon$ activas se redondean independientemente, conservando las medias. Como el último segundo momento condicional de los incrementos es diagonal y se anulan todos los productos entre tiempos, al sumar se llega a $\mathbf E\sigma\sigma^{\mathsf T}\preceq(1+\varepsilon)I$. El error en las restricciones se debe solo al último paso, de módulo a lo sumo dos por coordenada. Se verifica la cota determinista de (9c) incluso si varias caras se alcanzan a la vez.

Para $\varepsilon=1/\log(2n)$, $m=\lceil\log^4(2n)\rceil$, una matriz gaussiana de varianza $1/m$ tiene probabilidad de fallo $\le2e^{-c m\varepsilon^2}$ en la comparación de normas cuadradas de un vector fijo, por la función generadora $e^{-t}/\sqrt{1-2t}$ de $Z^2-1$. Se usa una lista polinómica por máscara fija con sus valores, todos los $y_p$ y las sumas $X(x)$. La unión y el factor $(1+\varepsilon)^{-1/2}$ permiten no aumentar ninguna de esas normas. No hace falta una proyección universal sobre todas las pruebas.

En la imagen se aplican $h=m+1$ restricciones con columnas $(1,m_p-b_S)/p$, de norma $O(n^{-u})$. Masa y centro de cada mitad se apartan de $s_S/2$ y del centro proyectado en $O_\gamma(n^{-u}\log^5(2n))$. El segundo momento de la suma firmada se controla por coordenadas con (9c), de modo que antes de recentrar cuatro veces el producto medio es al menos $\|X_{\rm proy}\|^2-(1+\varepsilon)V_{\rm proy}$. Importa el signo negativo de $V_{\rm proy}$, para el que basta $V_{\rm proy}\le V$. El recentrado cuesta $O_\gamma(n^{v/2-u}\log^5(2n))(\|X\|^2+d)$, absorbido en $O_\gamma(\varepsilon)(\|X\|^2+d)$. Se recupera la desigualdad de §2.1 para las normas originales. Las desigualdades diagonales usan completar cuadrados y Cauchy. Las formas firmadas, de las mitades o del producto original, pagan $K_*$ en el término $G$ solamente. Esto verifica los cuatro coeficientes de diagonal vectoriales. Para normas máximas $a,b'$ se multiplica todo por $ab'$ por homogeneidad, incluido el caso trivial de factor cero.

## 3. Muestra aleatoria y estimación de la traza

Fijadas clases y $R\subset P$, se incluyen independientemente los primos de $R$ con probabilidad fija $\delta\in(0,1)$, dando $C$. Para una arista ordenada $p,q$ en $x$, las monedas son
$$
 R_e=\{r\in R:I_r(x)=1\}\setminus\{p,q\}.
$$
Es crucial que la exclusión tenga lugar **antes** del sorteo. Si finalmente se usan $p,q\notin C$, el número de éxitos en $R_e$ es $D_C(x)$. La referencia incondicional por arista usa $h_t(|R_e|)=\Pr(\operatorname{Bin}(|R_e|,\delta)\ge t)$, con $h_t(m)=0$ para $m<0$. En un cruce en $R=P$ de grado dos, el umbral uno se alcanza con probabilidad cero si los extremos se conservaron. Descontar solo uno daría $\delta$. Tampoco se puede condicionar en las familias finales y mantener sin prueba la ley producto de las monedas restantes.

Para (11), en el multigrafo bipartito simétrico con $N_0$ vértices, aristas de pesos $b_e\ge0$, masas $m_i\ge\sum_{e\ni i}b_e$, $m_i>0$, defino $g_e$ por la marca menos su referencia. Se suponen $d\le |R_e|<2d$, $d\ge1$, intersección de a lo sumo dos monedas entre sitios distintos y cota $\eta$ para la probabilidad saliente por sitio y por moneda. La potencia par de la norma de la matriz normalizada está dominada por la traza par. En un ciclo de $2l$ pasos, las raíces $\sqrt{m_i m_j}$ se combinan en $\prod m_{i_{\rm salida}}$. Así el coeficiente del producto de los $g_e$ es el producto de transiciones $b_e/m_i$, invariante al invertir el camino.

Sea $b$ el número de apariciones cuyo **sitio** solo aparece una vez. Una de ellas con todas sus monedas privadas anula la media por independencia. Cada una comparte a lo sumo $2(2l-1)$ monedas. Al condicionar en todas salvo las privadas de estas apariciones, las privadas se reparten en conjuntos independientes. Si $d\ge8l$ cada uno tiene al menos $d/2$ monedas. Fijar las compartidas cambia la cola respecto del promedio en a lo sumo $4l$ veces el máximo átomo privado. Para $m$ ensayos ese máximo es $\ll_\delta m^{-1/2}$ al integrar el módulo de la función característica, acotado por $\exp(-2m\delta(1-\delta)\sin^2(\pi x))$ en $[0,1]$. El producto medio tiene módulo a lo sumo $(C_\delta l/\sqrt d)^b$. Si $d<8l$ se agranda la constante y basta $|g_e|\le1$.

En cualquier camino con media no nula cada simple tiene algún vecino con moneda común. Al sumar el número de simples con vecino anterior en ambos sentidos se obtienen al menos $b$. El mejor sentido tiene al menos $b/2$. En ese mismo sentido hay al menos $(2l-b)/2$ repeticiones de sitio, disjuntas de los simples. Fijar el sentido y un patrón de pasos exige a lo sumo $2\cdot3^{2l}$ elecciones. En un paso restringido basta la unión sobre los sitios o monedas ya vistos, con probabilidades a lo sumo $\min(1,2l\eta)$ y $\min(1,4ld\eta)$ respectivamente. Para mayorar el peso se puede olvidar el cierre **tras** la inversión. Con los mínimos se admiten también exponentes semienteros. De ahí el coste
$$
 (C_\delta l/\sqrt d)^b(2l\eta)^{l-b/2}(4ld\eta)^{b/2}
 \le (C'_\delta l)^{3l}\eta^l.
$$
Los patrones, la suma sobre $b$ y el origen dejan (11), con $N_0$ solo una vez. Para $l=\lceil\log n\rceil$, el cociente de Markov en (13) es $\le N_0(C''_\delta/\log n)^l$, suficiente para cualquier potencia y para la unión polinómica. El caso $\eta=0$ es inmediato. Este argumento trata matrices fijadas de antemano y no hace una unión sobre las máscaras.

## 4. Aplicación aritmética

### 4.1. Podas, retornos y particiones

Sea $a=(u-v/2)/8>0$. Dos sitios distintos no pueden compartir tres primos, pues su diferencia tendría módulo al menos $n^{3u}>n$. Si en una familia de $M$ primos hay $J$ sitios con grado $d>2\sqrt M$ y $V$ incidencias en esos sitios, al sumar cuadrados por primo se obtiene $V^2/M\le V+2J(J-1)\le V+V^2/(2M)$. Por tanto $V\le2M$ y $\sum d^2\le2M^2$ en la cola.

Cobrar $D(x)/n$ por extremo quitado basta salvo factor absoluto por las orientaciones y $|y_p|\le2$. Primero se retiran los sitios extremos de toda la banda a coste $O(n^{2v-1})$. Después se retiran los extremos locales de cada bloque diádico con $M$ primos a coste $O(Mn^{v/2-1})$, usando el recorte anterior. En un bloque $(P_0,2P_0]$ quedan a lo sumo $2\sqrt{2P_0}$ incidencias por sitio. Si para una de ellas $D(x)>\sqrt p\,n^a$, ese número es $\ll n^{-a}D(x)$. Retirar tales incidencias cuesta $O(n^{-a})$ por bloque. En toda la cuenta se preservan el grado original y las monedas originales.

Fijado $p$, para cada $r\ne p$ los encuentros se parametrizan por $(h,j)$ con índices $j\equiv j_0+hr\bmod p$. Una celda ordinaria de longitud $\le p^3/n$ da un rectángulo de área a lo sumo $p^2/r$, pues el diámetro horizontal es $\le n/(pr)$. Los determinantes de diferencias son múltiplos de $p$. Si $k>K_p=\sqrt p\,n^{-3a}$ puntos no fuesen colineales, triangular incluyéndolos todos como vértices daría al menos $k-2$ triángulos de área $\ge p/2$, también con puntos sobre los lados al subdividirlos. Es imposible pues $p/(rK_p)\le n^{-5a}$ y $K_p\to\infty$ uniformemente.

La menor separación consecutiva $h'>0$ de abscisas y la diferencia correspondiente $z$ satisfacen
$$
 h'\le2n/(prK_p),\quad |z|\le2p^3/(nK_p),\quad h'r=mp+z.
$$
Para la segunda cota se usa la pendiente común en valor absoluto. Como $p^2r>n$, $h'<p$ eventualmente. Así $z\ne0$. También $|z|\le2p/K_p=o(r)$, lo que fuerza $1\le m\le4n/(p^2K_p)$. El producto de los dos límites de tamaños cuenta $O(p/K_p^2)$ pares enteros porque ninguno es cero. Cada entero positivo $mp+z=O(n)$ tiene $O(1)$ divisores primos $>n^u$. Se obtiene (14) para la unión sobre todas las celdas, aunque se elija una distinta por $r$. Retirar el extremo $p$ donde concurre alguno de estos compañeros cuesta
$$
 \ll \sum_p\frac1p n^{v/2+a+6a-u}\ll n^{-a},
$$
por $pr<n$ y el umbral de grado ya aplicado a $p$.

Para cubrir las particiones adaptativas se corta en cero y en la malla de paso $\lfloor p^3/n\rfloor$. El paso tiende a infinito pues $3u>1$. Los cortes nuevos y antiguos suman $O(n/p^2)$ por fila. En cada pieza los intervalos diádicos ordinarios maximales la particionan y hay a lo sumo dos de cada longitud, pues el padre cruza un extremo. Para cada par de longitudes se crean **todos** los vértices $(p,J)$ admisibles en ambos lados antes del sorteo. Cada índice activo elige a lo sumo uno por longitud. Las aristas de extremos conservados se separan por tamaño diádico $d$ de $R_e$, ignorando los vacíos de contribución idénticamente nula.

Con $m_i=p/n+\sum_{e\ni i}b_e$, $b_e=1/n$, un sitio desde $i=(p,J)$ aporta a lo sumo $\sqrt p\,n^a$ aristas. La moneda de $p$ no participa y cualquier otra se emplea en a lo sumo $K_p$ sitios o en ninguno si el compañero era excepcional. Por tanto basta $\eta=K_p\sqrt p\,n^a/p=n^{-2a}$ para ambas condiciones. El número de vértices por grafo es $\le2n^{2v}$. Basta la unión sobre los $O(\log^3(2n))$ grafos, los $t\le |P|$ y, si se desea, cualquier lista polinómica prefijada de reservas con la ley marginal exigida en cada una. La probabilidad es uniforme para cada asignación previa. No se afirma un mismo suceso para todas las asignaciones o todas las reservas posibles.

Después del sorteo se escogen las familias, celdas y valores. En cada grafo se usa el vector de los valores centrados multiplicados por $\sqrt{m_i}$, nulo fuera de las piezas elegidas. La suma de los pesos de salida está dominada por $\mathbb E D^2$. El suelo $p/n$ se paga solo para $O(n/p^2)$ piezas activas por primo a esa longitud, en total $O(s)$. Al reconstruir cada índice hay exactamente una pieza seleccionada entre todas las longitudes. Así, por (13) y las podas, el error de (10) es
$$
 O(n^{-a}\log^5(2n)+n^{2v-1}+n^{3v/2-1})=O(n^{-\kappa}),
 \qquad \kappa=\tfrac12\min(a,1-2v).
$$
La conclusión es que para cada $J>0$ con probabilidad $1-O_J(n^{-J})$ se cumple
$$
 \left|\mathbb E1_{\{D_C\ge t\}}X_A X_B-
 \mathbb E\sum_{p\in A,q\in B}y_p y'_q h_t(D_R-1_{p\in R}-1_{q\in R})\right|
 \ll n^{-\kappa}
$$
a la vez para todos los enteros $t\ge1$, extremos disjuntos no vacíos que evitan $C$ y máscaras permitidas, donde $y'_q$ usa el centro de $B$. Este paso admite vectores sumando las normas cuadradas por coordenadas y usando Cauchy. También admite los valores sin centrar. El control de (10) corresponde a los umbrales de la muestra. Insertar una marca adicional arbitraria tras el sorteo en cada arista no está justificado por la norma de operador.

#### Contraste del revisor sobre una marca adicional

Una marca real común $|\psi(x)|\le1$ fijada **antes** de lanzar las monedas se puede insertar como factor en ambos promedios de (10). Se multiplica la entrada de cada arista por $\psi(x(e))$. Al tomar módulos de las esperanzas de productos de $g_e$ en la traza, los nuevos factores deterministas se acotan por uno y se conserva todo el argumento, incluido el pago por las podas. Vale para una lista polinómica prefijada de marcas a la vez. Asimismo, por combinación lineal, el umbral original se puede sustituir por una función de $D_C$ de variación total acotada, incluso elegida al final. Para $F(j)=F(0)+\sum_{t=1}^j c_t$ se sustituye la referencia por $F(0)+\sum_{t\ge1} c_t h_t(|R_e|)$ en cada arista, con error multiplicado por $\sum|c_t|$. La constante se cancela exactamente.

En cambio, **la misma referencia multiplicada por una marca adicional elegida tras el sorteo puede fallar en orden constante**. El siguiente ejemplo usa los primos verdaderos. Se parte $P$ en tres subbandas fijas $P_i$ de masas límite $c_i>0$. Con clases independientes uniformes, en cada $x$ la probabilidad de exactamente un impacto de cada subbanda es
$$
 \prod_{p\in P}(1-1/p)\prod_{i=1}^3\left(\sum_{p\in P_i}\frac1{p-1}\right)
 \longrightarrow e^{-s_0} c_1 c_2 c_3>0
$$
por (3) y $\sum p^{-2}=o(1)$. Fijo por promedio una asignación con densidad separada de cero de tales sitios. En $P_1,P_2$ uso las máscaras de dos celdas y media cero del §2.1, admisibles eventualmente. Selecciono antes del sorteo un conjunto $U$ de esos sitios con densidad separada de cero donde el producto de los dos valores incidentes tiene signo constante, cambiando el signo de un lado si hace falta para que sea positivo.

Tomo $R=P$, $\delta=1/2$, $t=1$, $A=P_1\setminus C$ y $B=P_2\setminus C$. Las masas de ambos extremos permanecen separadas de cero con alta probabilidad. En $U$ la fracción esperada respecto del intervalo de sitios cuyos dos primeros primos sobreviven y cuyo tercero es seleccionado es $|U|/(8n)$. Cambiar una moneda afecta esa fracción a lo sumo en $1/p+1/n$. La concentración por diferencias acotadas del §5 da una densidad separada de cero con probabilidad tendente a uno. Para $\psi=1_U1_{D_C\ge1}$, en esos sitios $\psi(1_{D_C\ge1}-h_1(D-2))X_A X_B\ge(1-o(1))/2$, pues $D=3$. En los restantes es cero porque falla la marca o falta un extremo. La diferencia de promedios queda separada de cero. La ley correcta para el producto de dos umbrales usaría el máximo de los dos umbrales en la cola. Esta refutación delimita una extensión de (10), sin objeción al enunciado original. No presupone $w\to0$.

### 4.2. Malla completa en los dos extremos

Para $P_0=(n^\alpha,n^\beta]\cap\mathbb P\subset P$ de exponentes fijos y $A,B\subset P_0\setminus C$, sean $D_0=D_{P_0}$ y $w_0=\mathbb E(D_0-1)_+$. La reserva puede rebasar $P_0$. Se fija $F_0$ antes del sorteo. En un vértice $(p,j)$ la moneda $r\ne p$ aparece a lo sumo en un sitio porque dos obligarían a $p^2r\mid x-y$. Esto usa $3u>1$ incluso para $r$ exterior. En cada grupo $M\le D_0<2M$ y $d\le|R_e|<2d$ con masa $\mu>0$, las $L_0=\sum_{P_0}p$ masas por lado con suelo $\mu/L_0$ suman $2\mu$. Un sitio contribuye a lo sumo $2M$ aristas por vértice. Sirve $\eta=2M L_0/(n\mu)$ sin necesidad de que sea menor que uno. Las dos normas son $\le2\sqrt{2\mu}$ cada una. El coste es $\ll\log^2(2n)\sqrt{M\mu L_0/n}$. Cauchy en los $O(\log^2(2n))$ grupos y $\sum M\mu\le\mathbb E1_{F_0}D_0^3$ dan (14a), usando $L_0\le n^{2\beta}$. Recuperar los dos promedios completos cuesta $O(\mathbb E1_{F_0^c}D_0^2)$ por $|g_e|\le1$. Con solo ternas únicas se obtiene $O(1+n^{3\beta-1})$ para el tercer momento y el ahorro $(2-5\beta)/2$ es positivo para $\beta<2/5$.

### 4.3. El recorte de B-218 y la potencia

Usé [B-218, §§1–4 y apéndice](../../packets/incidencias_altas/informe.md), el [dictamen previo](../lectura_incidencias/informe.md) y su [alcance](../../packets/incidencias_altas/alcance.md). La entrada necesaria se limita a (1) y al caso de pesos uno de (8), con grado del propio bloque. Para $(Q,2Q]$, $Q=n^z$, $1/e\le z\le0{,}37$, denoto por $N_Q$ el número de primos, por $K=\lceil n/Q^2\rceil$ y $B=\sqrt{N_Q K}$ las escalas de allí. Se utilizan todas las $\binom{N_Q}2=n^{2z+o(1)}$ filas de parejas distintas, con puntos $(pq:z_{pq}:1)$ distintos de altura $\le n$. El margen $3z-1>0$ permite un mismo $\eta>0$ en el requisito de tamaño de B-218. La estimación $N_Q\sim Q/\log Q$ del teorema de los números primos es uniforme porque el menor $Q$ tiende a infinito. Los índices ordinarios tienen $K<Q$ y las supresiones en la demostración de (8) cuestan $O(K)=o(B)$ en la media por fila. En particular el término $o(B)$ es **aditivo**. Se recuperan las marcas completas en el recorte, sin imponer los filtros posteriores de B-218.

Como verificación del paso usado, (7) de B-218 para la carta ordinaria, seguida de Cauchy en las $N_Q K$ coordenadas, da para el número medio $\bar m$ de marcas
$$
 \bar m/B\le O(1)+O\!\left(\sqrt{(\bar m/B)\,B n^\epsilon/\sqrt{\binom{N_Q}2}}\right)
                 +O(K/B).
$$
Tomar $0<\epsilon<\min(1/100,\eta/2)$ hace que el factor de $\bar m/B$ bajo la raíz tienda a cero, uniformemente en $z$. Así basta la consecuencia $\bar m=O(B)$, sin la constante refinada. El recuento factorial es dos veces el total de marcas. Para $g_Q=d_Q1_{d_Q\le2\sqrt{N_Q}}$, los momentos menores suman $O(n)$ y queda
$$
 \sum_x g_Q^3\ll n+N_Q^2B\ll n^{(1+3\beta)/2},\qquad
 \sum_x(d_Q-g_Q)^2\le2N_Q^2.
$$
No se puede incluir toda la cola en el tercer momento con esa justificación.

Se cubre $P_0$ con $O(\log n)$ bloques completos empezando por $Q=n^\alpha$ y duplicando, y con el último $Q=n^\beta/2$ si se necesita. Eventualmente todos están en $P_0$, incluido el último, y el solapamiento solo aumenta la suma de grados. En $F_0=\{D_0\le2\sum g_Q\}$ se usa el cubo de la suma de los recortes. En el complemento $D_0\le2\sum(d_Q-g_Q)$ y se usa el cuadrado. Hölder da los dos costes
$$
 \mathbb E1_{F_0}D_0^3\ll n^{(3\beta-1)/2}\log^3(2n),\qquad
 \mathbb E1_{F_0^c}D_0^2\ll n^{2\beta-1}\log^2(2n).
$$
El segundo se absorbe, y la raíz en (14a) produce $n^{(7\beta-3)/4}\log^{9/2}(2n)$ contando el logaritmo exterior. Se justifica (14b) con el exponente logarítmico cinco.

Para $0{,}368=\alpha<\beta'=0{,}3682<\beta=0{,}3685$, se rehace el recorte en la franja menor. Con sus propias $D',F'$,
$$
 0<\log^4(\beta'/\alpha)+o(1)
 =(\mathbb E1_{F'}D'(D'-1))^2
 \le w_0\,\mathbb E1_{F'}(D')^3.
$$
La desigualdad usa $D'^2(D'-1)_+\le D'^3$ y monotonía del exceso. Así $w_0\gg n^{-523/10000}/\log^3(2n)$. El ahorro de (14b) es $841/8000$, superior al doble de $523/10000$ en $21/40000$. El cociente por $w_0^2$ queda $\ll n^{-21/40000}\log^{11}(2n)=o(1)$ para toda elección. Usar $\beta'=\beta$ directamente perdería el margen, pues $(3\beta-1)=0{,}1055$. Esto verifica que la subfranja interior cumple una función real en la deducción.

## 5. Umbrales de una muestra y aplicación condicional

Con $R=P$, en (10) se puede sacar $h_t(D-2)$ de la suma por parejas. Su incremento en $D=j$ es no negativo, se anula antes de $t+2$ y la suma hasta $|P|$ es a lo sumo uno. Telescopar da (15) incluso con máximos adaptativos, pues para cada $j$ el máximo de la derecha admite las mismas familias. Si el grado es constante $d_*$ en los cruces salvo masa $\epsilon$ de parejas, cambiar la cola por la constante $h_t(d_*-2)$ cuesta $\le4\epsilon$. En la ventana $|D-d_*|\le h\le d_*/2$, añadir un ensayo cambia la cola en $\delta$ veces el átomo anterior en $t-1$. El coste es $\ll_\delta h/\sqrt{d_*}$ para $d_*\to\infty$ por $\mathbb E D^2\ll1$. Dividir un empate asignando una fracción común es una combinación convexa de umbrales, mientras que seleccionar sitios arbitrarios del empate excede (10).

Para (16) se requiere $\delta=1/3$, $0<\gamma<s_0/4$ y $T\ge12$ entero. Para cada $T\le|P|$ escojo antes de los colores un maximizador de $L_\gamma(H_T)$, si existe. En uno de sus lados $S$ vale $\mathbb E1_{H_T}X_S^2\ge L_\gamma(H_T)$. Con las tres clases de colores equiprobables se escribe $Y_i$ para la suma de $y_p$ del color $i$ en $S$ manteniendo el centro inicial, y $h=h_{\lfloor T/4\rfloor}(D-2)$. El tercer color forma $C$ en toda la banda. La esperanza antes de revelar los colores verifica
$$
 \mathbf E\,\mathbb E hY_1Y_2=\tfrac19\mathbb E h(X_S^2-V).
$$
Una pareja ordenada distinta cae en los dos colores indicados con probabilidad $1/9$. El soporte de $h$ está en $H_{\lfloor T/4\rfloor+2}$, por lo que $\mathbb E h V\le4\Delta(H_{\lfloor T/4\rfloor+2})\ll1/T$. En $H_T$ el riesgo de fallo es a lo sumo $32(T-2)/(T-8)^2$ por Chebyshev en $T-2$ ensayos, usando el margen $(T-8)/12$ respecto de $T/4$. Con $\mathbb E X_S^2=O(1)$ se consigue $L_\gamma(H_T)/9-O(1/T)$ como cota inferior de la esperanza.

Cambiar el color de $p$ altera la forma con $h$ determinista en $O(\mathbb E I_p D)=O(1/p)$, porque $p|P|/n\le n^{2v-1}$. La misma cota sirve para las masas y numeradores de las medias. El argumento exponencial por diferencias acotadas da probabilidad $\le2\exp(-c b^2 n^u)$ por cantidad para error $>b$, pues $\sum p^{-2}\ll n^{-u}$. Con $b=n^{-u/4}$ se cubren todos los $T$ por unión finita, las dos masas de las subfamilias de $S$ exceden $\gamma/4$, $s_C\ge\gamma$ y recentrar cuesta $O_\gamma(b)$. Ahora se usa el suceso simultáneo de (10), sin ninguna independencia adicional, y $b\le n^{-\kappa}$. La proyección del suceso bueno en los tres colores a la variable $C$ implica la desigualdad para el **máximo** que evita $C$. Para $T>|P|$ o sin pruebas a la izquierda es trivial. Con probabilidad tendente a uno queda (16) para todos esos $T$,
$$
 L_\gamma(H_T)\le9G^C_{\gamma/4}(1_{\{D_C\ge\lfloor T/4\rfloor\}})
                  +O_\gamma(1/T+n^{-\kappa}).
$$
El error $1/T$ es del orden de $w$ si $Tw$ tiende a una constante positiva.

### Qué se utiliza de B-227

Leí en [B-227](../../packets/energia_espectral/informe.md) la notación, el argumento hasta (19c) y (19f), la prueba de signos y el ensayo de §8.1. Este dictamen comprueba la aplicación, manteniendo **condicionales** las dos estimaciones. El cálculo con coeficientes constantes del §1 de esta revisión ya da $G_{\gamma/3}(1_{H_T})\ll w+n^{2v-1}$ para máscaras constantes por primo y cualquier otra marca de módulo $\le1$ en el recorte, sin B-227.

Para particiones generales, sean $\theta=\min(3u-1,1-2v)/1000$ y $\lambda=\max(n^{-\theta},\max_{p\in P}H_p p^2/n)$. En (19c) se toma $M_{ij}=f_i g_j$, coste $\le1$, y $M^0_{ij}=(f_i-b_A)(g_j-b_B)$. Vale $w_{A\cup B}\le w$. La marca $1_{H_T}$ es común y puede depender del grado de todos los primos. Para aplicar (19f) sin marca se toma directamente la matriz $M^0$, coste $\le4$ y media de referencia cero. Si el máximo de $H_p p^2/n$ en $A\cup B$ es menor que en $P$, el cambio de parámetro conserva la cota, pues $x\log^3(2/x)$ crece cerca de cero y en el resto del rango basta una constante. Las dos premisas darían respectivamente
$$
 G_{\gamma/3}(1_{H_T})\ll w+\lambda\log^3(2/\lambda),
 \qquad G_{\gamma/3}(1)\ll\lambda\log^3(2/\lambda).
$$
La segunda, junto con (9a) y $\Delta(E)\le2w$, bastaría también para excluir una norma uno de orden uno con $w\to0$. Se necesita $\lambda=o(1)$ en estas vías. El presupuesto $\lfloor n^{1-\theta}/p^2\rfloor$ es eventualmente positivo y lo cumple. Usar la malla completa en (14a) no autoriza a hacerlo en esas premisas.

## 6. Prueba de esfuerzo, (17)–(20)

### 6.1. Incidencias y reparación

Contrasté la construcción con [campoTernas, §§1–2](../../../concentracion/ronda8/campoTernas.md). Con $q=2^{8m}$, $r=\sqrt q$, $K=\mathbb F_{16}\subset F_r\subset F=\mathbb F_q$, $n=q^{19}$, $P_*=q^7$ y $\ell=q/4$, se usan $\ell$ parámetros no nulos, con $q^6$ etiquetas por parámetro. La alternancia asegura $W^{\mathsf T}JW=0$ también en característica dos. La ecuación $U_6=0$ deja $q^{19}$ sitios y cada fila deja libres cinco coordenadas de $V$, las seis de $W$ y $Z$, dando $q^{12}$ incidencias. Para $t\ne s$, interpolar $z=U+tV+t^2W$ deja un término $tsW$ en $U$, con coeficiente no nulo, luego fija $W_6$. Las condiciones en $Y,Z$ son independientes. Quedan $q^5$ encuentros. Una terna de parámetros distintos fija la interpolación y por tanto a lo sumo un sitio.

Los dos coeficientes de $(Y-U^{\mathsf T}JW)+t(Z-V^{\mathsf T}JW)$ se anulan conjuntamente en $q^{17}$ sitios $H_0$ de grado $\ell$. En esta sección $H_0$ designa el núcleo del modelo. Cada fila toca $q^{11}$ de ellos. El resto del intervalo tiene grado a lo sumo uno antes de reparar. Para $M=4q^5$, potencia de dos, $\ell M=q^6$. En los gráficos de $ax^2+bx+c$ hay $q^5$ elecciones de $a$ y, para dos abscisas distintas, una solución única en $b,c$ por elección. Tres abscisas distintas dan a lo sumo un gráfico por Vandermonde. Para abscisas iguales se usan posiciones exclusivas de grado dos, de modo que nunca se crea una terna repetida. Ninguna reparación mezcla parámetros.

La cuenta exacta es
$$
 N_{\rm graf}=\ell q^5 M^2=4q^{16},\qquad
 N_2=\ell^2\binom M2 q^5=q^{17}/2-q^{12}/8 .
$$
Hay al menos $3n/4$ huecos iniciales. Por fila se requieren $(2M-1)q^5$ incidencias simples retirables frente a $q^{12}-q^{11}$ disponibles. Las obligaciones son compatibles, pues los sitios simples de distintas filas son disjuntos. Para $3\le T\le\ell$, $H=H_T$ tiene $q^{17}+4q^{16}$ sitios y
$$
 \Delta(H)=\frac1{4q}+\frac1{q^2},\qquad
 w=\frac1{4q}+\frac1{2q^2}-\frac4{q^3}-\frac1{8q^7}.
$$
En particular se verifica (17). Aunque aquí $P_*$ es común, el reparto de §2 solo usa pesos de tamaño $1/P_*$ con número de filas $O(P_*)$. Un único bloque de tamaños comparables con sus subdivisiones de $k$ basta para el modelo.

### 6.2. Orden de los sorteos en (18)

Primero se sortean índices independientes por incidencia en $H$. La media por fila e índice es $O(q^4)$, frente a la capacidad $q^5$. La cota de unión sobre $q^5$ selecciones da probabilidad $\le(O(1)/q)^{q^5}$ por vértice. Para un par de filas y un índice fijo en la primera, la probabilidad de doce usos o más entre los encuentros de $H$ es $\le\binom{q^5}{12}q^{-84}\le q^{-24}$. Hay $O(q^{14})$ y $O(q^{21})$ consultas, respectivamente. Rellenar el resto conserva exactamente $q^5$ usos de cada índice, sin modificar $H$.

Para extremos y máscaras fijos, la media aleatoria del producto en $H$ sustituye los valores por medias de fila. Con esas medias el producto firmado en el intervalo entero tiene integral cero por el doble centrado y los tamaños exactos de las intersecciones. Fuera de $H$ cuesta $O(N_2/n)=O(q^{-2})$. Hay $O(q^{17})$ contribuciones independientes acotadas por $O(q^{-17})$ con el peso incluido. La desviación $q^{-5/4}$ cuesta $\le2\exp(-c q^{29/2})$, que admite la unión sobre $\exp(O(q^{14}))$ pruebas de signos incluso con un signo por residuo. Se fija un resultado que da simultáneamente este control y los dos de multiplicidad. La existencia se demuestra antes de condicionar o rellenar, así que no se requiere independencia tras esas operaciones.

Después se muestrea $C$ en las etiquetas. Cada vértice tiene suelo de masa $q^{-14}$ y cada arista pesa $q^{-19}$. Desde un vértice una moneda puede figurar en a lo sumo once sitios con a lo sumo $\ell$ aristas por sitio, dando $\eta=11\ell q^{-5}=O(q^{-4})$. Dos sitios comparten como mucho dos monedas. El número de monedas por arista vale $\ell-2$ en todo $H$. Las masas totales por lado son acotadas por los recuentos de parejas. Así (13) con parámetro $q$ deja $O(q^{-2}\log^2 q)$ para comparar con $h_t(\ell-2)$ veces la matriz de $H$, simultáneamente en $t$. Fuera de $H$ no se alcanza $t\ge3$. Esto establece ambas partes de (18), incluida la adaptación de los extremos.

### 6.3. Carácter y cuota exacta

El carácter $\chi$ es no trivial y trivial en $F_r$. El emparejamiento $(x,y)\mapsto\chi(xy)$ es no degenerado por la biyectividad de multiplicar por $x\ne0$. Como $K\subset F_r$, se tiene $F_r\subset U_0=K^\perp$. Los espacios $U_1,U_2$ y las clases laterales prescritas existen para $m$ grande. En $H_0$ las dos coordenadas $v_0=V_6,w_0=W_6$ son independientes uniformes. En $A,B$ de parámetros $t_0+U_i,t_0+\tau+U_i$ la media por familia es cero al recorrer todas las etiquetas. Para una fila incidente el signo es $\chi(v_0+tw_0)$. Sumarlo sobre cada clase lateral da, para $k_i=|U_i|$,
$$
 X_A X_B=k_i^2\,1_{U_i^\perp}(w_0)\chi(\tau w_0).
$$
Fuera de $H_0$ no se mezclan esos parámetros. Para $i=1$, la norma uno es $k_1/q^2=1/(8q)$ y $\Delta(H)/2=1/(8q)+O(q^{-2})$. Por (18) esto satura el primer coeficiente de diagonal.

Para $i=0$, $U_0^\perp=K$ y $\chi(\tau\omega)$ tiene ocho valores de cada signo allí porque $\tau\notin U_0$. Quedan $q/8$ parámetros, repartidos en $q/(8r)$ clases laterales de $F_r$. Bastan nueve de ellas para los grupos parciales. Las masas son $1/16,1/16,(m_0+9)/q$ con $m_0=q/8-8r-2$, ya que cada grupo de $r$ aporta una unidad de parámetro en promedio y los dos extras otra. De aquí $T=m_0+9$ y $Tw\to1/32$.

Para un negativo $\omega$, el grupo $t_\omega+F_r$ aporta una unidad cuando $w_0-\omega\notin bF_r$, por independencia de las dos rectas sobre $F_r$. En la excepción aporta $r$ o cero según si $v_0$ pertenece a la clase lateral $-t_\omega(w_0-\omega)+bF_r$. Para $w_0\in K$ solo puede ser excepcional el grupo del propio $w_0$. Los parámetros extra aportan uno entonces, pues $\chi(a_* w_0)=1$ y $\chi(a_*\omega_*)=-1$. Así la probabilidad condicional de la marca en los positivos de $K$ vale uno y en los negativos $1/r$. La integral de (20) es
$$
 \frac{k_0^2}{q^2}\frac8q(1-1/r)=\frac{1-1/r}{32q}.
$$
Aquí $\Delta_{A,B}(H)=2k_0(q^{-2}+4q^{-3})$ porque la reparación es uniforme por parámetro. Se alcanza el coeficiente $1/4$ de la diagonal de **los dos extremos**. Frente a la diagonal total el cociente tiende a $1/8$.

**Contraste exacto adicional del revisor.** Los ocho conjuntos $\omega+bF_r$ son disjuntos, ya que $F_r\cap bF_r=\{0\}$. Cada uno contiene $r/2$ valores de cada signo de $\chi(a_*w_0)$, porque la restricción del carácter a $bF_r$ es no trivial y $a_*\in F_r^\times$. Para cada signo la fracción excepcional es por tanto $8/r$. En el signo positivo los dos extras dan uno, y en el negativo dan cero o dos con igual probabilidad, incluso condicionando en la clase lateral excepcional de $v_0$ o su complemento. En efecto $\chi(v_0)$ queda equilibrado en toda clase lateral de $bF_r$. La probabilidad de pasar entre los casos ordinarios es $(1+1/2)/2$, y entre los excepcionales es $(1/r+1/2+1/(2r))/2$. Todos los cruces de $A,B$ están en $H_0$ con multiplicidad constante, de modo que la cuota exacta es
$$
 (1-8/r)\frac34+\frac8r\left(\frac14+\frac{3}{4r}\right)
 =\frac34-\frac4r+\frac6{r^2}.
$$
Esta cuenta recupera el límite del autor. La muestra da $o(w)$ mientras esta selección especial da orden $w$. El ejemplo separa las afirmaciones a esa escala en el modelo, sin dar una sucesión de clases de enteros ni contradecir el error $O(1/T)$ de (16).

## 7. Primer obstáculo para el #688

Si $w\to0$, entonces para $T=\max(12,\lceil s_0^2/(2w)\rceil)$ se tiene $Tw\to s_0^2/2$ y $\mathbb E1_{H_T}D(D-1)\ge s_0^2/2-o(1)$ porque el complemento cuesta a lo sumo $(T-1)w$. Por (3) $w>0$ eventualmente. La masa de parejas es distinta de una correlación centrada. **Falta forzar esta última en tamaño constante** para todas las asignaciones de pérdida pequeña con los presupuestos admisibles. En particular (10) controla la diferencia aleatoria con la referencia, sin dar esa cota inferior. La separación en §6 es de orden $w$, que se anula en el régimen crítico.

Con el margen inferior hipotético de $L_\gamma(H_T)$, (6) y (4) darían un margen en $G_{\gamma/3}(1_{H_T})$ incompatible con (19c) de B-227 bajo $\lambda=o(1)$. Entonces existiría $c_0>0$ con $w\ge c_0$ eventualmente para toda asignación, por contradicción en una subsucesión. Para cada $\exp(-1-c_0)<\xi<1/e$ la banda entera está permitida, también si $u=1/e$. La pérdida no disminuye al añadir clases. Una cobertura requeriría al menos $(1+c_0)n$ incidencias, frente a $(-\log\xi+o(1))n$ por masas y un redondeo por primo. Por monotonía del corte se obtendría $\limsup\varepsilon_n\le\exp(-1-c_0)$. El antecedente sigue abierto.

### Verificación del ensayo de §7.1 y paso siguiente

Sea $H=H_T$, $Z=\sum_H D^2$, $\mu(x)=1_H(x)D(x)^2/Z$. Se escoge en $x$ una etiqueta activa uniformemente. Su marginal es $m_i=Z^{-1}\sum_{x\in H}D(x)I_i(x)$, distinta del peso $\alpha_i$ de la malla. La probabilidad del paso dirigido $x,i,y$ para ambos sitios incidentes es $D(x)D(y)/(Z^2m_i)$ si $m_i>0$, recuperando la fórmula del autor. Para $U\subset H$, $p=\mu(U)$, $a_i=\Pr(U\mid i)$, el flujo es
$$
 F(U)=\sum_i m_i a_i(1-a_i)=p(1-p)-\operatorname{Var}_m(a).
$$
Con $p\in[1/4,3/4]$ y $F(U)\le1/16$ queda $\operatorname{Var}_m(a)\ge1/8$. La covarianza bajo $\mu$ de $1_U$ y $X_P(a)/D$ es $\operatorname{Var}_m(a)$ por esperanza condicionada. La resta del centro según $\alpha$ desaparece por ser constante. Esto verifica el ensayo. Se puede cuantificar usando la máscara admisible $f_i=2a_i-1$ y un valor arbitrario en las etiquetas de masa nula. Cauchy da
$$
 \mathbb E1_H X_P(f)^2\ge\frac Zn\,
 \frac{4\operatorname{Var}_m(a)^2}{p(1-p)}\ge\frac{Z}{4n}.
$$
El reparto de un solo lado del §2.1, con masa de cada mitad $\ge(2/5)s_P-o(1)>s_0/3$, daría $G_{s_0/3}(1_H)\ge s_0^2/32-o(1)$ en una sucesión con $w\to0$. Esta cuantificación adicional es del revisor y presupone la existencia del corte.

**Paso siguiente.** En la banda corta del autor, fijadas las celdas ordinarias casi iguales de tamaño determinado por $H_p=\lfloor n^{1-\theta}/p^2\rfloor$, examinar primero prefijos $U=H\cap[1,z]$ con masa central. Existen tales prefijos eventualmente porque $\max_x\mu(x)\le n^{2v}/Z=o(1)$ en la sucesión crítica. Para cada uno el flujo es la suma por etiqueta del producto de las dos sumas parciales de grados dividido por $Z$ y por la suma total de grados de esa etiqueta. Buscar una cota para ese mínimo sobre $z$ usando $x-y=p(hp+r')$, $|r'|<|J|$ para sitios de la misma celda. La estimación (14) es por compañero y carece de los dos pesos de grado. No justifica el flujo pequeño, ni lo hace la mera existencia del prefijo.

## 8. Procedencia y reproducción

La producción `marca_alta` declara la base `aabd0dbbd7db06d9d6ca693ae0bdbea6e9b7d228`, copia `83459a3856e55d4c83e29c9d3518f68541edfb3d`, versiones 66/9/106. Cotejé los dos objetos de la revisión con su relevo. Los doce archivos siguientes también coinciden byte a byte con `main` local en `edff57505cb47d0b32c90f96e8ad4fa4a0e2be71`, versiones 70/10/112, y en `cedf16ea88153fa1ac753758536ab0bf31962225`, versiones 70/10/114. Se conserva la base asignada 69/10/110. Huellas SHA-256 desde la raíz de la copia.

~~~text
71bcfb712205487f9d7e99931e2d74f5a5d4227d3c393a78223eeae5126bfcce  research/packets/marca_alta/informe.md
a9735229967bfdcaae66649e0b9b37b591c5d8c5e724b9cf9d5a36d87d50f689  research/packets/marca_alta/verificar.py
8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03  research/packets/energia_espectral/informe.md
70e8df110926784f3d1123392dbcc2877cc2814d28a00258f8f1548c93dfb743  research/packets/energia_espectral/verificar.py
f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d  research/packets/incidencias_altas/informe.md
43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37  research/packets/incidencias_altas/verificar.py
696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4  research/packets/incidencias_altas/alcance.md
c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec  research/reviews/lectura_incidencias/informe.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
f257fe51dc0af9a703b07baf494dadfb9a9f64c5e0998f709c16f42d2b8a2fb9  research/packets/ecos_traslados/alcance.md
286ed9a869cd813f829bc31fe0eb90d87f3be911b0a53dd4d822fa36074b8832  research/packets/restriccion/alcance.md
~~~

El [control independiente](control.py) tiene SHA-256 `77c772bed3e9e9526f73fb42cf52ff5a1c48a64d50ec3d5996968ed12dfa1211`. Linux x86_64, Python 3.12.14 y Git 2.56.1. Comandos reproducibles desde la raíz.

~~~sh
for opt in '' '-O'; do
  for archivo in research/packets/{energia_espectral,marca_alta,incidencias_altas}/verificar.py research/reviews/lectura_marcas/control.py; do
    python3 -B $opt "$archivo"
    echo codigo=$?
    python3 -B $opt "$archivo" --self-test
    echo codigo=$?
  done
done
for archivo in research/packets/marca_alta/verificar.py research/reviews/lectura_marcas/control.py; do
  python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$archivo"
done
git diff --check
for archivo in research/reviews/lectura_marcas/{informe.md,control.py}; do
  git diff --no-index --check /dev/null "$archivo"
  echo codigo=$?
done
python3 tools/check_public.py
~~~

Los cuatro programas devolvieron `CONTROL_OK` con código 0 y rechazaron sus mutaciones con `VIOLATION` y código 10. Los resultados coincidieron con y sin optimización. En B-227 se reprodujeron las 60 pruebas de marcas y el fallo de normalización de (9). En B-218, entre otros, las 5.547 marcas y 35.005 pares con sitio, y el fallo por pendiente módulo 11. Estas reproducciones son controles auxiliares. La revisión de los antecedentes está delimitada a los pasos pertinentes especificados arriba.

~~~text
CONTROL_OK umbrales (9, 273, 1536, 91) bloques (708, 70) cuadrados (18225, 4, 132) retornos (14274, 17719, 2569) mallas (33, 8004, 258252) trazas (4, 9700, 3280, 604) gráficos (1024, 8128, 57344) modelo (65536, 6144, 6151, '24067/32768', '255/536870912')
VIOLATION: descuento de los extremos 397 4 1 -4700/81 -17860/243
CONTROL_OK reparto (223, 90, 496, 50) vectores (692224, 12, 60, 9216) mallas (2080, 718, 4476, 1740, 113, 1920) privadas (4500, 184, 328, 60, 1596) colores 2142 potencias ('841/8000', '523/10000', '21/40000') modelo (65536, 6151, '24067/32768', '255/536870912') extra (4224, 827, 61)
VIOLATION: covarianza condicional de (9c) 6 0 0 5269/18000 437/300
~~~

* El control propio usa solo la biblioteca estándar, sin importar código del autor. En (9c) construye una ley con $h=2$, nueve columnas $(1,\pm1)$ y $\varepsilon=1/2$. Usa una base ortogonal de suma cero en el grupo activo mayor, prueba 223 elecciones de dirección, 90 de ellas asimétricas, y acumula exactamente la distribución en 496 signos finales distintos. Verifica los órdenes matriciales por eliminación simétrica racional y una discrepancia máxima al cuadrado de 50. La mutación escoge direcciones equiprobables omitiendo los factores de distancias. Ya falla la proporcionalidad del segundo momento condicional en el grupo de seis.
* En las 692.224 parejas de vectores agregados se comprueban las desigualdades diagonales para dos coordenadas, con 12 saturaciones de producto no nulo y 60 violaciones al ensayar $c=1/3$. Se incluyen 9.216 pruebas con centros nulos.
* En $n=2107$, siete primos de la banda $(0{,}37,0{,}49]$ en exponentes, dos asignaciones y dos reservas, se recorren las muestras y umbrales con extremos disponibles. Se reconstruye el producto centrado por los intervalos diádicos elegidos después de conocer la muestra y por una segunda cuenta directa con colas de parámetro $2/5$. Hay 2.080 comparaciones, 718 diferencias no nulas con la referencia, 4.476 casos de fila con celda que cruza cero y 1.920 contrastes del telescopado. Las 1.740 aristas sobre las distintas escalas se forman de antemano. Las 113 consultas distintas de moneda por vértice individual se cuentan sumando los cuatro grafos de partida.
* En 4.500 recorridos cerrados de seis pasos se contrasta la integración condicional de las monedas privadas con el promedio completo de las 1.024 muestras en 184 multiconjuntos de aristas. Se detectan 328 casos no nulos que requieren invertir el sentido, 60 con anulación por una aparición aislada y 1.596 no nulos con número impar de simples. Para (16) se cuentan los colores por recurrencia de sus primeros momentos y su producto, con 2.142 contrastes hasta grado 64.
* Para contrastar la marca adicional del §4.1 usé dos centros en seis primos y un séptimo con representante igual al primo. El primer ensayo con $z=320$ dejó vacío $U$ porque $320\equiv1\pmod{29}$. Se filtraron los casos en que una fila del segundo centro alcanzaba también el primero. En las 33 asignaciones restantes hubo 61 sitios seleccionados en total y 4.224 elecciones de muestra contando todas las asignaciones. La diferencia firmada con marca exterior fija $1_U$ tiene media cero en cada asignación. Con marca exterior $1_U1_{D_C\ge1}$ es positiva en 827 casos y su promedio es exactamente $1/16$ del producto integrado de las dos máscaras originales en $U$.
* El modelo se evalúa en el cociente binario por $X^{16}+X^{12}+X^3+X+1$. Se comprueba que las potencias de $X$ recorren todos los elementos no nulos, se usa la traza absoluta y se suman los caracteres por la transformada de Walsh en las 65.536 frecuencias. Se cuentan las fibras de $v_0$ por las clases laterales de $bF_r$ y el signo de traza, sin enumerar los $q^{19}$ sitios.

Los dos análisis estáticos estrictos dieron cero errores y avisos. `git diff --check` pasó. La prueba adicional contra el fichero vacío en los dos archivos nuevos dio el código uno por su contenido distinto, sin diagnóstico de espacios. El control público de la copia dio `2221 archivos, 406 módulos, 226 lemas y objetivos, 91 investigaciones y 4 reservas. Control local OK.` Los cálculos finitos comprueban identidades y detectan errores concretos. La separación convexa general, los límites y la simultaneidad asintótica descansan en la prueba escrita. No ejecuté Lean ni modifiqué las fuentes, el catálogo o el estado matemático.
