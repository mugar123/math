# B-332 · Revisión de los cruces simultáneos en dos tramos

**Dictamen favorable a (1)–(16) como prueba escrita en los dominios del autor.** Se conserva en particular (4) para una lista finita prefijada, con una misma traslación, un solo reparto y emparejamientos comunes a toda la lista. La cota suficiente opuesta a (13) sigue sin demostración. La cota general permanece en $1/e$ y el criterio de $0{,}36$ tiene una hipótesis adicional. El anexo A es trabajo de este lector, pendiente de otra revisión.

Firma de Codex, agente independiente `lectura_dos_tramos`, 27 de diciembre de 2026 UTC, lote 224, rama `r20/lectura_dos_tramos`. El autor del [informe](../../packets/reciprocidad_cruces/informe.md) y del [verificador](../../packets/reciprocidad_cruces/verificar.py) es el orquestador de Codex, lote 222. Leí íntegros esos dos archivos. Las huellas SHA-256 son, en ese orden,

~~~text
bb857d5c19cc874a6da6b6d536047a564458b5186cb3d0da6911f028ddfc6d36
1d20c0414a475c8eda3c2c50f6603a31894b4509123ff1a0022551daa3239552
~~~

El primer ensayo buscó productos distintos compatibles con los mismos modos y el mismo entero centrado en (8). Existen. Para refutar la prueba hacía falta que su número excediese lo presupuestado, que al borrar conflictos se perdiese una fracción fija de las cuotas o que el paso a las fases alterase el orden de las elecciones. Reconstruí esas cuentas antes de ensayar la cota superior. La regla de parada era identificar el primer fallo o comprobar todas las implicaciones y aislar lo que falta para excluir los dos tramos.

## 1. Qué se ganaría en cada corte

En $I=[1,n]\cap\mathbb Z$ se elige exactamente una clase por primo $n^c<p\le n$. El número de huecos es $n+W-\sum_I D$ tanto si se cubre como si no. Para $1/3<c<1/2$ fijo, la suma de las longitudes de clase es $(-\log c+o(1))n$ uniformemente. En efecto, por el binomial central, sumando los intervalos diádicos se obtiene $\theta(x)=\sum_{p\le x}\log p=O(x)$ y de ahí $\pi(x)=O(x/\log x)$ al separar en $\sqrt x$. En el logaritmo de $\lfloor x\rfloor!$ se puede reemplazar la contribución primaria por $x\sum_{p\le x}\log p/p$ con error $\le\theta(x)$. El resto es a lo sumo $x\sum_{j\ge2}\log j/(j(j-1))=O(x)$. La comparación integral y la sumación parcial contra $1/\log t$ dan la fórmula del autor, uniforme en extremos de exponentes en $[c,1]$. Vale para cualquier $0<c<1$ fijo en la cuenta de capacidad. El error entero conjunto es $\le\pi(n)$.

Para $r_0$ aciertos bajos en $x$, el peso es exactamente $r_0(r_0-1)$ más, por cada acierto alto $q$, el número de aciertos bajos hasta $n/q$. Se sigue $J/r_0\le(D-1)_+$, entendiendo cero donde $r_0=0$. Cobrar aparte cada $q$ alto con su propio número de compañeros como denominador también es válido cuando este número es positivo. Cada pareja orientada cuesta un error de a lo sumo uno al aplicar el resto chino. Hay $O_c(n/\log n)$ parejas por la cota de $\pi(n/p)$ y la masa baja acotada. Quitar el término $p=q$ cuesta $o(1)$ en el principal normalizado. La suma interior de recíprocos es $\log((1-t)/c)+O_c(1/\log n)$ antes de quitarlo, con $t=\log p/\log n$. Otra sumación parcial da la integral $J_c$ escrita en §1. Separar $r_0\le7$ de $r_0\ge8$ da exactamente (1).

En $c=9/25$ recalculé la integral directamente. Con $x=(t-c)/(1/2-c)$, $\xi=7/18$ y $\rho=7/32$ queda
$$
 \int_0^1\frac{\xi}{1+\xi x}
       \big(\log(16/9)+\log(1-\rho x)\big)\,dx .
$$
El [control](control.py) integra el producto de los truncamientos de grados 40 y 28. Si $a\le\log(16/9)\le b'$ son los extremos certificados, el error queda bajo
$\xi(b'-a+\rho^{29}/(29(1-\rho)))+b'\xi^{42}$ por el resto geométrico y por estar la aproximación del primer factor en $[0,\xi]$. Los tres logaritmos positivos usan cien términos de la serie en $1-1/x$ con cola geométrica. Confirmo los intervalos de $J_c,H_c,J_c-7H_c$ y los dos cocientes, incluido
$$
 0.00077559799 < J_c-7H_c < 0.00077559801 .
$$
Por ello bastaría una cota superior eventual, o un límite superior, de $0.00077559$ para $n^{-1}\sum_{r_0\ge8}J(1-7/r_0)$. El factor $1/7$ se aplica después a la diferencia. Una cota uniforme sobre las asignaciones daría incluso un margen lineal de huecos. Falta esa cota.

El contraejemplo del origen común al tercer momento sin recorte sí es pertinente. Por las partes enteras en la valoración de $\binom{2m}m$, cada primo aporta a lo sumo $\log(2m)$ al logaritmo. El coeficiente máximo es $\ge4^m/(2m+1)$, luego $\pi(y)\gg y/\log y$. Hay $\asymp\sqrt n/\log n$ etiquetas bajas en ese origen, con $o(n)$ parejas y $\gg n^{3/2}/\log^3 n$ ternas. Una diferencia no nula de dos sitios no tiene tres divisores primos mayores que $n^c$.

## 2. Qué se reparte antes de trasladar

Conservo las notaciones del autor. Las bandas de primos son $R=(n^u,n^v]\cap\mathbb P$, $Q=(n^v,n^b]\cap\mathbb P$ con $(u,v,b)=(0.36790,0.36795,0.36800)$ y sus masas tienden a $\sigma_R=\log(v/u)>0$ y $\sigma_Q=\log(b/v)>0$. Se consideran todas las elecciones enteras, aun con huecos. Se supone únicamente a lo largo de una sucesión $n\to\infty$ que $w=E(r+d-1)_+\to0$ para $r=D_R$, $d=D_Q$. Para cada sucesión de enteros $k\to\infty$ con $kw\to0$, $k\le n^{0.001}$ y cada lista fija finita de intervalos como en §2, se ha de producir una realización por tamaño. El entero $k$ se fija antes de la selección. Los errores pueden depender de estas sucesiones y de la lista. Siempre hay un $k$ admisible, tomando la parte entera de $\min(w^{-1/2},n^{0.001})$ con $0^{-1/2}=+\infty$.

Para $A=\{r+d\ge2\}$ y $G=\{r\ge k,\ d\le 2\lambda r\}$ con $\lambda=s_Q/s_R$, el segundo momento de $r+d$ es $O(1)$ por parejas. Al centrar con $\lambda$, la parte de etiquetas distintas de $E1_A(d-\lambda r)^2$ tiene principal
$-\sum_Q q^{-2}-\lambda^2\sum_R p^{-2}$ y error $O(n^{2b-1})$. El indicador no altera esos productos. La diagonal está acotada por $2\max(1,\lambda^2)w$. En $d>2\lambda r$ se acota $d^2+r^2$ por un múltiplo constante de $(d-\lambda r)^2$. En $d\le2\lambda r$, $r<k$, basta $O(k)(r+d)$ sobre $A$. Así la parte de $A$ fuera de $G$ pierde $o(1)$ del segundo momento. En $G$ se compara $d^2$ con $\lambda^2 r^2$ por Cauchy y se pagan los lineales por $O(w)$. Fuera de $A$ ambos factoriales valen cero. Esto da las dos partes de (5).

Para una terna $p,q,l$ se tiene $pql>n$. Por tanto $0\le a_{pe}\le1/k$ en (6). Para un vértice $q$ fijado se paga $(d-1)/r\le2\lambda$ por sitio de $p,q$, con $O(n^{1-u-v})$ sitios. En toda la clase de $p$ se paga a lo sumo $2\lambda^2 r$ por sitio, y $\sum_I X_p r=O(n/p+|R|)=O(n/p)$. El error de la primera relación de (5) puede repartirse entre los $p$ de cada sitio con pesos $X_p/r$ porque donde $r=0$ ambos términos son cero. El valor de referencia por $p$ resulta ser
$$
 \frac{\lambda^2}{2}\sum_{nJ\cap I} X_p(r-1)
   =c_n |J|\,n/p+O(n/p^2+|R|),\qquad c_n=\frac{s_Q^2}{2s_R}.
$$
Los errores suman $o(n)$ incluso con extremos cerrados. Es crucial que la estimación es en suma de valores absolutos, que es lo que después permite pasar a excepciones de masa recíproca pequeña.

## 3. La dispersión de tres y cuatro módulos

Escribo $B=\lfloor n^{0.296}\rfloor$, $H=\lfloor n^{0.999}\rfloor$, $L=n^b$, $\beta=\sqrt{L/n}$. Para trasladar por $T=U_1-U_2$ con $U_i$ independientes uniformes entre 0 y $H-1$, la esperanza del carácter es el cuadrado del módulo de una suma geométrica normalizada, de donde (7). El peso triangular de selección en los nuevos restos da
$$
 |\widehat F_q(h)|=\left|B^{-1}\sum_{a=1}^B\mathrm e(ha/q)\right|^2,\qquad
 \sum_{h\bmod q}|\widehat F_q(h)|=q/B .
$$
La segunda igualdad usa $B<q$. El valor máximo de $\beta F_q$ tiende a cero. Solo las monedas condicionadas por $T$ son independientes. En uno y dos módulos la ley de $T$ tiene error relativo $O(n^{2b}/H)$ por periodicidad al fijar $U_2$. La no negatividad de $F_q$ permite trasladar ese error a sus promedios.

Para $s=3,4$ módulos y producto $P$, el paso de los modos centrados $h_i$ al entero centrado $j$ de $\sum h_iP/i$ es biyectivo. Se recupera $h_i$ reduciendo $j(P/i)^{-1}$ módulo $i$. Tras extraer la constante, la suma absoluta de las contribuciones domina $\Delta$. Los restos iniciales solo introducen factores de módulo uno. A entero $j\ne0$ fijado el peso del traslado se acota por $\min(1,(n^{sb}/(2H|j|))^2)$. Esta mayorante suma $O(n^{sb}/H)$ por separación de la cola a la altura $n^{sb}/H$.

**Tres.** Para $q,l$ fijos agrupo por $j,h_m$. En los términos efectivos $|j|,|h_m ql|=O(n^{3b})$. Si $h_m ql-j\ne0$, cada posible $m$ lo divide, por lo que su número está acotado por una constante absoluta, pues $m>n^v$. Se puede entonces extender las sumas sobre $j,h_m$ por las mayorantes. Para $|\widehat F_m(h_m)|$ uso $\min(1,(n^b/(2B|h_m|))^2)$ en modos no nulos, con valor uno en cero, por la serie geométrica. Su suma es $O(n^b/B)$. Si $j=h_m ql\ne0$, los modos de $q,l$ son nulos y el coste por $m$ es $O(m^2/H^2)$ al sumar $1/h_m^2$. El total es
$$
 O(n^{4b}/(BH)+n^{3b}/H^2)=O(n^{0.177}).
$$
Esta prueba controla también la suma absoluta de cualquier subconjunto de modos no constantes.

**Cuatro.** Si $h_qh_l\ne0$, dados $h_q,h_l,j$ se conoce $mm'$ módulo $ql$, pues sus residuos son $j(h_q\,l)^{-1}\bmod q$ y $j(h_l\,q)^{-1}\bmod l$. Hay a lo sumo $1+n^{2b-2v}$ productos posibles en el rango y cada producto entero determina una pareja no ordenada. Los modos de $m,m'$ se recuperan entonces de $j$ y sus coeficientes tienen módulo a lo sumo uno. Por ejemplo, $7\cdot11$ y $13\cdot19$ difieren en $2\cdot5\cdot17$. Ese caso ilustra por qué se cuenta una progresión de productos posibles. El coste es
$$
 O\big((1+n^{2b-2v})(n^b/B)^2 n^{4b}/H\big)=O(n^{0.6171}).
$$
Si $h_q=0$, el entero centrado es exactamente $q$ veces el entero centrado para $l,m,m'$. El carácter del traslado y los otros tres factores no cambian. Fijado $m$, se aplica la cota absoluta de tres con fijos $l,m$ y libre $m'$. Sumar en $m$ cuesta $O(n^{0.545})$. Funciona también si $h_l=0$ a la vez. El otro caso se cubre intercambiando $q,l$. Queda probado (8) sin cancelar unos errores contra otros.

## 4. De la varianza a un único reparto

Para cada $p,e$, los vecinos con un vértice común cuestan a lo sumo
$O(\beta^3(n^{0.26415}+n^{0.177}))$ por los dos posibles extremos de $e$, (6) y (8). Esto prueba (9) y da (12) al ponderar por $a_{pe}$ y sumar, pues $\beta^2\sum_p A_p=O(L)$. Para los disjuntos el error absoluto por $e$ es $O(\beta^4 n^{0.618})$. Al centrar $V_p$ en $\beta^2 A_p$ se añade un error $O(\beta^4 A_p^2 n^{2b}/H)$ por el primer momento. La diagonal más los vecinos cuestan $O(\beta^2 A_p)$. Dividiendo (10) por $(L/p)^2$ obtengo la cota uniforme
$$
 O\big(n^{v-b}+n^{0.618+v-1}+n^{2b-0.999}\big)=o(1).
$$
El primer término tiene exponente $-0.00005$, que exige conservar la diferencia de exponentes entre $p$ y $L$. Por Cauchy se suma con pesos $L/p$. La desviación de las medias cuesta $\beta^2 o(n)$ por (6). Así resulta (11).

Para el tamaño de $S$ se usa $\mathbf E|S|\ll n^{0.052}/\log n$. En $s_S$ la diagonal cuesta $O(\beta n^{-v})=o(\beta^2)$ y el segundo momento fuera de la diagonal tiene el principal indicado. Fijar dos restos y retener ambas etiquetas cuesta $O(\beta^2/B^2)$ por periodicidad y las dos probabilidades condicionales. Para tres, en $|T|<H$ hay a lo sumo una solución porque $2H<n^{3v}$ finalmente. Su probabilidad es $\le1/H$ y aún hay que multiplicar por $O((\beta n^b/B)^3)$. La repetición de algún resto tiene probabilidad $O(n^{2b}\beta^2/B)=o(1)$.

Para (3) fijo $K=\lfloor n^{0.105}\rfloor$ y $D_0=n^{0.260}$. Con restos distintos, los dos enteros a dividir de §5.1 son no nulos por reducción módulo $l$. Basta que cada factor de $h(b_q-b_l)m$ sea no nulo módulo $l$ en el primer caso, y lo mismo sin $m$ en el segundo. El producto $h(b_q-b_l)$ puede superar $l$. Para un mismo $l$ basta $2K<q$. El conteo con tres restos, dos modos y $O(1)$ divisores cuesta $O(n^{0.103})$, y con dos restos, un modo y $O(D_0)$ valores centrados cuesta $O(n^{0.101})$. Se borran las aristas implicadas en cualquier orientación. El tope $n^{0.1035}$ se cumple con probabilidad tendente a uno y sacrifica $O(n^{0.1035+1-2v})=O(n^{0.3676})=o(L)$ incidencias.

Los demás descartes también cuestan $o(L)$ simultáneamente.

* Fuera de $G$ se usa (5) y la probabilidad de dos etiquetas. Se protegen ambos lados de cada extremo mediante tramos fijos de longitud $H+O(1)$ en la recta original. Esto incluye los sitios que vienen desde fuera de $I$. La esperanza por tramo es $O(\beta^2(H+n^{2b}))=o(L)$. El desplazamiento negativo no requiere una hipótesis distinta.
* En un sitio con $j\ge3$ etiquetas de $S$ se paga $\binom j2\le3\binom j3$, con coste conjunto $O(|S|^3)=o(L)$ al contar por ternas. En un sitio de $G$ cada pareja distribuyó una unidad en total. Por tanto los borrados cuestan $o(L)$ también en la suma de errores absolutos de los $V_p$.
* Markov y la finitud de la lista permiten escoger una misma realización de las monedas con esos errores, (11) y la suma de conflictos de (12) a lo sumo $Ln^{-0.04}$. Para una esperanza $o(L)$ se puede tomar una tolerancia en unidades de $L$ que tienda a cero más despacio que dicha esperanza normalizada.

Ahora se eligen por sitio $k$ colores distintos entre los $r$ disponibles. Para un color fijo hay independencia entre sitios y varianza acotada por la media. El error absoluto esperado sumado en los colores es $O(\sqrt{|R|kL})=o(kL)$. En parejas distintas con vértice común ya son distintos los sitios. Cada aparición simultánea del color $p$ tiene probabilidad $k^2/(r(x)r(y))$. La suma esperada de los conflictos ordenados es a lo sumo $k^2 Ln^{-0.04}=o(L)$, incluso con $k=n^{0.001}$. En una pareja fija, $pql>n$ impide repetir el color. Borrar ambos sitios completos de cada conflicto cuesta $o(kL)$ usos y conserva exactamente $k$ en los demás. Se obtiene (4) para la lista y para $I$. El recuento final de sitios es $(s_Q^2/2+o(1))L$ al sumar (4) y dividir por $k$.

## 5. Dos tramos y fases con signo

Si $p$ no llega en uno de los dos tramos interiores a la mitad de la cuota de (4), su error es al menos $c_n kL/(16p)$. Esos $p$ juntos tienen masa recíproca $o(1)$ incluso tomando la unión de las dos excepciones. En el resto, su única clase y el emparejamiento global del reparto sirven para ambos tramos. En cada uno se gana además el factor positivo $(3/4)^{200}$. El cociente frente a $L/p$ tiende a infinito. Es (13) para cada $C$ fijo. No se pierde el emparejamiento al pasar al máximo del mínimo. Una lista fija finita de parejas de tramos da la misma conclusión simultánea, aun si luego se selecciona una de ellas.

La condición suficiente contraria debe producir una masa recíproca positiva uniforme, con $C$ fijo, para todos los datos admitidos y todos los tamaños grandes. Así se excluiría toda sucesión con $w\to0$ y existiría $\delta>0$ con $w\ge\delta$ eventualmente. La suma parcial de $e$ hasta $1/8!$ excede $1/u$. Al corte $\exp(-1-\delta/2)<1/e<u$ ambas bandas siguen presentes y $W\ge nw$. Quedan al menos $(\delta/2-o(1))n$ huecos. Por monotonía del conjunto de primos se acota el supremo, se alcance o no. En cambio $\sigma_Q+\sigma_R=\log(b/u)<0.001$. Ni toda la capacidad de estas bandas paga $H_{9/25}$.

Para la forma de Fourier, $N_{e,h}$ tiene los restos correctos en $q,l$ y pertenece a $[0,ql)$ en las dos orientaciones, pues $2n^{0.401}<D_0\min(q,l)$ finalmente. Si $y$ resuelve la terna, dos expresiones para $hy$ módulo $pql$ son
$$
 N_{e,h}+ql(hz-N_{e,h})\overline{ql}
 \quad\text{y}\quad
 c_{q,l,h}pl\overline p + h(z-b_l)ql\overline{ql}+h b_l .
$$
Las barras invierten en $p$ salvo la de $p$, que invierte en $q$. Se comprueba cada expresión por reducción en los tres primos. Esto prueba (14)–(15) con el signo indicado y explica la conjugación de los términos opuestos, pues la unicidad de la frecuencia se conserva bajo $h\mapsto-h$. La fase que contiene $z$ varía también con $p$.

Al periodizar en $y/(pql)$, el coeficiente $h$ es $a\widehat\phi_i(ha)$ por cambio de variable, $a=n/(pql)$. El soporte interior permite sumar en toda la recta. Las derivadas hasta la de orden 199 se pegan a cero en los extremos. La derivada siguiente es integrable por tramos. Las 200 integraciones por partes dan convergencia absoluta y la identidad de Fourier, por ejemplo por las medias de Fejér de la función continua. Por arista la cola cuesta $O((aK)^{-199})$. Incluso sobre todas las aristas cuesta $O(n^{-0.095})$ por primo. El modo cero, ahora solo en un emparejamiento, cuesta $O(n^{0.052-0.1038})$ por primo. Para aristas distintas $h m_f-h' m_e\ne0$ por reducción en un primo de $e\setminus f$. Hay $O(1)$ divisores en $R$. Un modo en una fibra repetida se carga a una pareja ordenada de modos distintos. El coste total es $O(n^{0.418-0.1038})=o(L)$ antes de elegir los emparejamientos. En la misma arista basta $2K<p$. Así se prueba (16) incluso con máximos posteriores. El máximo del mínimo cambia a lo sumo en el error uniforme por primo. Donde este supera $L/p$, la masa recíproca es $o(1)$. Fuera de ese conjunto basta comparar el umbral $C$ de una versión con $C+1$ de la otra.

Si todos los $q\in S$ pasan por un centro $x_0\in I$, la clase $z=x_0\bmod p$ solo puede aportar ese sitio para cualquier arista, por $pql>n$. Su mínimo sobre los dos tramos es cero. En los demás sitios hay a lo sumo dos etiquetas de $S$. Esto confirma el alcance de §6.2. No da el control de las demás clases.

## 6. Procedencia y controles

La base de reserva es `9720931722863f842f2735b55e8bad63a8d09907` y la copia es `db9483d73a3ec0f32f0728df88b824bb7db19e1d`, versiones 134/15/276. Clave de ficha y relevo `c0be5fcd84f7ca1757c0277617d141092ebc99fd27bf4048eff0bd3d6df5e00b`. La huella del catálogo de la copia es `9b736ca157b51ff65edbeaac12f1a515ee221c24790a13e69d9a8d19803e3b70`. Cotejé los seis SHA-256 de la ficha y las dos evidencias del relevo. En `main` local `2d22f78b39e7d80f5b2ef4bba582a1bc44e9e593`, versiones 134/15/283, coinciden la ficha, la reserva, el relevo de B-332 y las dos fuentes objeto de revisión. Sin remoto.

Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo y los relevos pertinentes. La consulta del diario, intentos y antecedentes fue parcial salvo el informe de [B-328](../../packets/energia_recortada/informe.md), de huella `d442ec37171b3430645335e6fba8d23b5049ec90d9f9ea7d51986d104a95df59`, del que proceden los filtros y la forma de fases. Contrasté el origen de la idea de conflictos con el texto posterior de B-331 en `main`, `6763a749e92b51647a391f4a3b72f4b857f5088203a3c42f6e1131f0e836286b`. Es distinto del borrador citado por el autor de B-332. Ninguno se usa como premisa ni se dictamina aquí. No se ejecutó Lean.

Huella SHA-256 de [control.py](control.py) `b5a8b1e426ce4386541a2f586a0904e4bb78ce87d69a28d9d798029582b0c5a2`. Usé Python 3.12.14, con límite de 7 segundos y 2 000 000 000 bytes de espacio de direcciones por ejecución. Se repitieron estas cuatro órdenes con `python3 -O`.

~~~sh
python3 research/packets/reciprocidad_cruces/verificar.py
python3 research/packets/reciprocidad_cruces/verificar.py --self-test
python3 research/reviews/lectura_dos_tramos/control.py
python3 research/reviews/lectura_dos_tramos/control.py --self-test
~~~

Cada programa terminó con código 0 en el caso positivo y 10 en el negativo, sin salida de error y sin diferencias con optimización. Se reprodujeron las dos salidas del autor, incluida la detección de sus nueve alteraciones. El control de esta revisión produjo las siguientes salidas.

~~~text
CONTROL_OK (15233433071963, 77559799576) (17700, 61710, 17600, -10405, 10105) (4200, 46, 57600, 18894, 4928) (4, '243409/22118400', '178373649037/3397386240000') (40, 32, 1200) ((1, 1), (0, 1), (0, 1)) (2760, 167) (2, 4, 23)
VIOLATION: integral, ventana, producto exacto, traslado, independencia, filtrado previo, signo, vértice, paso, lista común
~~~

* El primer grupo da partes enteras de extremos inferiores por $10^{14}$. El segundo mide exponentes por $10^5$, incluidos los tres recuentos de A.4.
* Para tres y cuatro módulos comparé la suma sobre diferencias de enteros con la expansión integral de todos los caracteres, evaluados en el cuerpo de 808307501 elementos. Se comprueban la primalidad, el orden exacto 1616615 de la raíz, la biyección y el tope entero del lado directo. Es un contraste de la identidad en ese cuerpo. La mayoración arquimediana se prueba en §3. Quedan 46 modos excepcionales en ternas, 18894 con algún modo fijo nulo en cuaternas y 4928 ejemplos en que confundir la clase de producto con el producto entero sería incorrecto.
* En $n=2050$ se recorren los traslados de $-8$ a 8 y las 128 partes de siete etiquetas, ponderando por sus monedas condicionadas. Se reconstruyen las dos esperanzas de $V_p,V_p^2$, se contrastan las cuotas antes del borrado y se comprueba la eliminación íntegra de los sitios en conflicto al escoger dos colores. Las fracciones son el número medio de conflictos ordenados y la suma de los segundos momentos.
* Se distinguen 40 modos en fibras repetidas de 32 únicos y se contrastan 1200 levantamientos de fase. Para el orden de las elecciones se usan los dos tramos interiores con peso indicador. Las parejas $(19,23),(29,31)$ sirven en la misma clase de 5 en 484 y 1429. En 11 exigen clases diferentes. En 5, las parejas $(19,23),(19,41)$ permiten 484 y 1529 en la misma clase, pero repiten 19. El penúltimo grupo prueba la cuenta condicionada del anexo en 2760 consultas y cuenta 167 clases con algún acierto.
* Para A.4, en $n=500000$ una única asignación de ocho restos produce los sitios 93756 y 345448 en la clase 28 del 101 y los sitios 95778 y 343905 en la clase 91 del 103. Cada uno tiene solo dos etiquetas. Se retienen las cuatro aristas prescritas dentro de un total de 23 con $K=D_0=2$.

También se reprodujeron en los cuatro modos los verificadores de B-328, B-253, B-325 y B-324, con códigos 0 y 10 y salidas idénticas con y sin optimización. Son pruebas finitas de identidades. Los parámetros de los ejemplos no pretenden realizar las bandas asintóticas.

`git diff --check` terminó con código 0. En los archivos nuevos se usó además `git diff --no-index --check /dev/null RUTA` sin diagnóstico, con código 1 por diferencia de contenido. `python3 tools/check_public.py` terminó con código 0 y `Control local OK` para 2949 archivos, 515 módulos, 306 lemas y objetivos, 191 investigaciones y 7 reservas.

---

## Anexo A · Una cota para restos independientes y un obstáculo a fijar el primo

**Aportación adicional del revisor.** Exploro el máximo con los dos tramos y el mismo emparejamiento. Obtengo un criterio que permite borrar vértices después de ver las clases, una estimación con probabilidad de excepción exponencial para restos independientes y una construcción adversaria para cualquier lista de hasta $n^{0.0518}$ primos si los restos pueden depender de la lista. No obtengo la contradicción para los restos correlacionados de B-332.

### A.1. Se pueden borrar vértices y elegir los primos al final

Fijemos una constante $D>1$ tal que $[y/D,y]$ contenga $\gg y/\log y$ primos para $y$ grande. Existe por las dos estimaciones elementales de §1. Tomo $\kappa=\sigma_Q/(1024D)$. Dado $V\subset S$, escribo $M_p(V)$ para el máximo del §6 del autor con las aristas de $\mathcal E$ que no tocan $V$. Se conservan los mismos dos pesos y el máximo de un único $z$ y un único emparejamiento.

En los datos del teorema con $w\to0$, para todo $V$ con $s_V\le\kappa\beta$ y todo $A\subset R$ con $s_A\ge\sigma_R/2$, simultáneamente,
$$
                 \sum_{p\in A}M_p(V)\gg kL .                         \tag{A1}
$$
En efecto, la suma en $A$ de los mínimos de los dos recuentos interiores del reparto es al menos
$c_n kL s_A/8-o(kL)\ge(\sigma_Q^2/32-o(1))kL$ por (4). Las aristas que tocan $V$ aportan en todo $I$ a lo sumo
$n s_Vs_S+|S|^2\le(\kappa \sigma_Q+o(1))L$
incidencias de pareja. Cada una eliminada puede rebajar la suma de los mínimos a lo sumo en $k$. El mínimo de los pesos en sus tramos interiores es $(3/4)^{200}$. Esto demuestra (A1) con las clases y los emparejamientos originales restringidos.

Bastaría demostrar que para cada conjunto de datos existen $A,V$ con esos presupuestos y suma $O(L)$. Se puede exigir además $|S|\le C_0n^{0.052}/\log n$ para una constante suficientemente grande. Por la cota de su esperanza en §4, esta exigencia tiene probabilidad al menos $3/4$ y las demás tienen probabilidad tendente a uno antes del reparto.

### A.2. Contar los posibles restos de un solo extremo

Fijemos $S$ como en (2), con la versión débil de la masa del §6 del autor. Por ahora permitimos **todas** sus aristas. Sea $U$ entero positivo y, para cada $l\in S$, un intervalo circular de $U\le l$ restos módulo $l$. Escribo $f_l$ para su indicadora dividida por $U$. Dada la arista ordenada $(q,l)$ y un resto arbitrario $d\bmod q$, pongo
$$
 B_{p,q,l}(d,z,J)=
 \sum_{\substack{x\in I\cap nJ\\ x\equiv d\bmod q\\ x\equiv z\bmod p}} f_l([x]_l),
 \qquad a_{p,e}=\frac n{pql}.
$$
Aquí $a_{p,e}$ es el parámetro de la periodización. El coeficiente de reparto de §3 del autor se escribe sin coma. Para cualquier intervalo $J$ dentro de $[0,1]$ se tiene
$$
 |B_{p,q,l}(d,z,J)-|J|a_{p,e}|\le 1/l+E_{p,q,l},\qquad
 \sum_{p\in R}E_{p,q,l}\ll (l/U)\log^2 n .                            \tag{A2}
$$
Los errores se pueden elegir independientes de $d,z,J$ y de la posición del intervalo circular.

Para verlo, desarrollemos $f_l(x)=l^{-1}\sum_{h\bmod l}\widehat f_l(h)\mathrm e(hx/l)$. En representantes centrados, para $h\ne0$,
$|\widehat f_l(h)|\le\min(1,l/(2U|h|))$. El modo cero produce el principal con error $\le 1/l$, pues se cuenta una progresión de paso $pq$. Los extremos de $I$ solo afectan al posible cero si $J$ lo incluye, que se trata como extremo abierto. Los otros modos se acotan por
$$
 E_{p,q,l}=\frac1l\sum_{h\ne0}\min(1,l/(2U|h|))\,(2\|hpq/l\|)^{-1}.
$$
Para $h$ fijo, los restos $hpq\bmod l$ al variar $p$ son distintos y no nulos, ya que $p<l$. Por tanto la suma de los últimos factores es $O(l\log l)$ y la de las mayorantes de los coeficientes es $O((l/U)\log l)$. Se obtiene (A2). La inyección aquí se aplica a una suma de módulos, sin fijar una fase dependiente de $p$.

### A.3. Resultado para una ley producto

Supongamos que los $b_q$ se eligen independientemente, cada uno en su intervalo circular, con masa por átomo $\le C_1/U$ para $C_1$ fijo. Supongamos también
$$
                    |S|^2 n^b\log^2 n\ll LU.                         \tag{A3}
$$
Esto incluye los restos uniformes de $1$ a $2B-1$ y la ley triangular de ese soporte. Si se impone el tope reforzado de A.1, basta incluso $U=\lceil n^{0.104}\rceil$. Con
$m=\lfloor\kappa n^{0.05195}/2\rfloor$, salvo probabilidad $\le e^{-m}$ para todo $n$ suficientemente grande, existe $V$ con $s_V\le\kappa\beta$ tal que
$$
                       \sum_{p\in R}M_p(V)\ll L.                     \tag{A4}
$$
El resultado vale simultáneamente para cualquier borrado de aristas posterior. Incluso se puede usar todo $I$ con peso uno en lugar del mínimo. No se requiere (3).

En efecto, llamemos acierto de $e$ en $(p,z)$ a la existencia de un sitio común en $I$. Al fijar $b_q=d$ hay a lo sumo un sitio para cada posible $b_l$ porque $pql>n$. Por (A2), orientando cada arista de una vez,
$$
 \Pr(e\text{ acierta en }(p,z))\le
 \rho_{p,e}=C_1(a_{p,e}+1/l+E_{p,q,l}).
$$
Sea $\nu_p=L/p+\sum_e \rho_{p,e}$. La suma de los principales en $p,e$ es $O(ns_R s_S^2)=O(L)$, la del redondeo $O(|S|^2)$ porque $|R|/l\le1$, y (A2)–(A3) controlan el resto. Así $\sum_p\nu_p=O(L)$. Un emparejamiento de $t$ aristas tiene probabilidad de acierto simultáneo a lo sumo el producto de sus $\rho_{p,e}$. La suma de esos productos es $\le\nu_p^t/t!$.

Tómese $t_p=\lceil e^3\nu_p\rceil$. Una elección consiste en $p,z$ y un emparejamiento de tamaño $t_p$ que acierta. La suma de las cotas de probabilidad de todas las elecciones, multiplicando las de cada $p$ por $e^{t_p}$, está acotada por
$$
 F=\sum_{p\in R}p\, e^{t_p}\nu_p^{t_p}/t_p!\le
       \sum_{p\in R}p\,e^{-t_p}=o(1),
$$
pues $t!\ge(t/e)^t$ y $L/p\ge n^{0.00005}$. En particular, sin borrar vértices ya se tiene (A4) salvo probabilidad $\exp(-\Omega(n^{0.00005}))$.

Para el error más fuerte, vamos tomando elecciones disjuntas **en vértices entre todas ellas**, permitiendo repetir $p,z$. Para cada sucesión fija de $j$ elecciones disjuntas la probabilidad está acotada por el producto de las cotas individuales. Al sumar esos productos ponderados se puede ampliar el sumatorio a todas las sucesiones, dando como máximo $F^j$. Por tanto la probabilidad de que exista una sucesión disjunta de al menos $m$ aristas en total es $\le e^{-m}\sum_{j\ge1}F^j\le e^{-m}$. Si no existe, tómese una sucesión maximal y bórrese el conjunto $V$ de sus vértices. Queda $s_V\le2m n^{-v}\le\kappa\beta$. Ninguna clase admite $t_p$ aristas disjuntas en lo que queda. Se suma $\sum_p t_p=O(L)$ y queda (A4).

### A.4. Los filtros y el máximo para una lista fijada

En esta sección $U=2B-1$ y el intervalo es $[1,U]$. Primero compruebo que los filtros de (3) son compatibles con la ley producto uniforme para **cualquier** $S$ fijado como antes. La probabilidad de repetir algún resto es $O(|S|^2/U)=o(1)$. Fijados $q,l,m,h,h'$ con $q,l,m$ distintos, la igualdad de los dos residuos en $q$ determina $b_l$ módulo $q$ dados los otros dos. El número esperado de colisiones es $O(|S|^3K^2/U)=O(n^{0.070})$.

Para el filtro cerca de cero, excluida la igualdad $b_q=b_l$, escribo $a=h(b_q-b_l)\ne0$. Si falla, $a\equiv jl\bmod q$ para algún $|j|\le D_0$. Cada $j$ da $O(1+KU/q)$ enteros posibles y cada entero da $n^{o(1)}$ pares de factores con signo. Para este último hecho basta $\tau(M)\ll_\epsilon M^\epsilon$ para todo $\epsilon>0$. En la factorización se usa $r+1\le 2^r\le p^{\epsilon r}$ para los primos grandes y se absorbe el supremo finito de $(r+1)/p^{\epsilon r}$ para cada primo restante. La probabilidad de cada diferencia prescrita es $\le1/U$. Así la probabilidad por arista y orientación es
$$
 \Pr(\text{fallo con restos distintos})\ll n^{o(1)}D_0(1+KU/n^v)/U=n^{-0.00295+o(1)}.                    \tag{A5}
$$
En todas las aristas el coste esperado es $O(n^{0.10105+o(1)})$. Markov permite borrar todas las implicadas dentro del tope de (2), con probabilidad tendente a uno. Por ello la estimación de excepción de A.3 para esta ley, condicionada a la existencia de filtros válidos, solo se multiplica por $1+o(1)$.

**Una lista corta de primos se puede satisfacer a la vez.** Existe $S$ que cumple las condiciones de tamaño y masa de (2), incluso con el tope reforzado de A.1, con la propiedad siguiente. Para toda lista $\mathcal P\subset R$ de $r_*$ primos distintos, $1\le r_*\le n^{0.0518}$, existen restos y aristas que sirven simultáneamente para toda la lista. Cumplen (2)–(3) y
$$
 M_p(\varnothing)\gg |S|/r_*\gg n^{0.00020}/\log n
                         \qquad(p\in\mathcal P).                    \tag{A6}
$$
Para todo $V$ con $s_V\le\kappa\beta$, la misma cota para $M_p(V)$ sigue valiendo en al menos nueve décimas de la lista, con excepciones que pueden depender de $V$. El cociente frente a $L/p\le n^{0.00010}$ diverge. Los sitios que se usan tienen exactamente dos etiquetas de $S$. Los restos y las aristas pueden depender de la lista. No se afirma su unicidad.

**Elegir $S$ antes de la lista.** Tomo $y=n^b/\log n$ y el conjunto $\Pi$ de primos de $[y/D,y]$, incluido eventualmente en $Q$, con $|\Pi|\gg n^b/\log^2 n$. Llamo mala a una orientación $(q,l)$ para $p$ si
$$
                  1/l+E_{p,q,l}>a_{p,e}/32 .
$$
Ahora fijo $p\in R$, $l\in\Pi$ y sumo en $q\in\Pi\setminus\{l\}$. Cada resto $hpq\bmod l$ con $h$ fijo no nulo módulo $l$ se repite a lo sumo $1+D$ veces porque $y\le Dl$. Nunca es cero. La demostración de (A2) da
$$
 \sum_{q\in\Pi\setminus\{l\}}(1/l+E_{p,q,l})\ll_D n^{0.072}\log^2 n .
$$
Como $a_{p,e}\ge n^{-0.104}$, para estos $p,l$ hay $O_D(n^{0.176}\log^2 n)$ vecinos malos $q$.

Elijo en orden aleatorio sin reposición $M=\lceil 2\sigma_Q\beta y\rceil$ primos de $\Pi$. Para cada $p,l$, que haya seis o más vecinos malos entre los elegidos tiene probabilidad a lo sumo
$$
 \binom M6\left(\frac{O_D(n^{0.176}\log^2 n)}{|\Pi|-5}\right)^6
 \le n^{6(0.052+0.176-b)+o(1)} .
$$
La unión sobre $p,l$ cuesta $O(n^{-0.10405+o(1)})$ porque $v+b+6(0.052+0.176-b)=-0.10405$. Fijo un orden que evite todos esos fallos y me detengo al acumular masa $\beta s_Q$. Alcanza porque $M/y\ge 2\sigma_Q\beta$ y el último sumando es $O(D/y)=o(\beta)$. El prefijo $S$ cumple
$$
 (\sigma_Q/(2D))\beta y\le |S|\le 2\sigma_Q\beta y .
$$
Para cada $p\in R$ hay a lo sumo $5|S|$ aristas con alguna orientación mala dentro de $S$.

**Prescribir visitas.** Dada $\mathcal P$, pongo $t=\lfloor |S|/(8r_*)\rfloor$. Se tiene $t\ge |S|/(9r_*)\gg n^{0.00020}/\log n$ eventualmente. Asigno a cada primo $p\in\mathcal P$ y a cada uno de los dos tramos $t$ aristas buenas en ambas orientaciones para $p$, sin reutilizar vértices en toda la lista. Se puede hacer arista a arista porque se necesitan a lo sumo $|S|/4$ aristas y entre al menos $|S|/2$ vértices quedan más de $5|S|$ parejas posibles. Cada arista prescrita será un bloque y cada vértice sobrante un bloque unitario.

Para cada $p$ ensayo primero $z_p$ uniforme módulo $p$. Dado $z_p$, en cada arista de $p$ destinada a $J_i$ elijo uniformemente una pareja de restos en $[1,U]^2$ que acierte en $nJ_i$, independientemente entre aristas. Por (A2), para cada valor prescrito de un extremo hay $\asymp U a_{p,e}$ valores admisibles del otro, pues $|J_i|=1/8$, la tolerancia es $a_{p,e}/32$ y el sitio es único. Por ello hay $\asymp U^2a_{p,e}$ parejas posibles, y cada marginal tiene masa por átomo $O(1/U)$ incluso dado $z_p$.

En una arista prescrita, cada valor conjunto de los dos restos tiene probabilidad **sin condicionar en $z_p$** a lo sumo
$$
 O\left(\frac{1+n/(ql)}{p U^2 a_{p,e}}\right)=O(1/U^2),
$$
porque sus sitios permiten a lo sumo $1+n/(ql)$ valores de $z_p$. En las $2t$ aristas de $p$ el número medio de igualdades de los dos restos es entonces $O(t/U)$. Por (A5) el número medio de aristas con restos distintos que fallan la cercanía a cero en alguna orientación es $O(t n^{-0.00295+o(1)})$. Elijo un $z_p$ fijo en que ambas esperanzas condicionadas sean a lo sumo cuatro veces sus respectivas cotas medias, por Markov y unión.

**Conservar las visitas y los filtros.** Con esos $z_p$ ya fijados, sorteo independientemente los bloques según las leyes anteriores, con restos uniformes en los unitarios. En aristas no prescritas los dos extremos son independientes y cada átomo conjunto tiene masa $O(1/U^2)$. Así la probabilidad total de repeticiones es $O(|S|^2/U)=o(1)$, incluyendo las prescritas. El coste esperado de las aristas con restos distintos que fallan por cercanía es $O(n^{0.10105+o(1)})$ en total. Para las prescritas de cada $p$, su número $Z_p$ es suma de indicadores independientes de media total $o(t)$ uniforme. Por tanto
$$
 \Pr(Z_p>t/4)\le 2^{-t/4}\mathbf E 2^{Z_p}
                 \le 2^{-t/4}\exp(\mathbf E Z_p).
$$
Como $t/\log n\to\infty$, con probabilidad tendente a uno se pierden por esta causa a lo sumo $t/4$ prescritas en cada primo simultáneamente.

En una colisión de tres etiquetas, alguna pertenece a un bloque distinto de las otras dos. Dados los otros dos restos, si esa etiqueta es $l$ o $m$ hay a lo sumo un resto posible. Si es $q$, el coeficiente de $b_q$ es $hm-h'l$ módulo $q$. Si se anula, la ecuación exigiría $b_l=b_m$, que ya excluimos al contar colisiones con restos distintos. Así el coste esperado de estas colisiones sigue siendo $O(n^{0.070})$. Nunca se enfrentan dos aristas prescritas en una colisión porque no comparten vértice. Al borrar se da prioridad a conservar la prescrita. En los sitios prescritos la probabilidad de algún tercer acierto es $O(|S|^2/U)=o(1)$ en total, por independencia entre bloques. Se pueden cumplir todas las condiciones a la vez por Markov y unión, con a lo sumo $n^{0.1035}$ aristas borradas.

Quedan en cada tramo al menos $3t/4$ aristas prescritas por primo. Un conjunto $V$ del presupuesto indicado tiene $|V|\le y s_V\le\kappa\beta y\le |S|/512$ y mata a lo sumo ese número de aristas prescritas en toda la lista. A lo sumo $4|V|/t\le 36r_*/512<r_*/10$ primos pierden más de $t/4$ por esta causa. Los demás conservan al menos $t/2$ visitas por tramo con el mismo $z_p$ y el mismo emparejamiento restringido. Multiplicar por $(3/4)^{200}$ prueba (A6) y la afirmación con $V$. No se exige que sobrevivan a borrar arbitrariamente otras $n^{0.1035}$ aristas después de la construcción.

### A.5. Frontera y paso siguiente

La cota (A4) excluye la configuración necesaria (A1) con probabilidad alta bajo la ley indicada. La traslación de B-332 no induce esa ley. Para $S$ fijo y clases iniciales fijas hay a lo sumo $2H-1$ vectores de restos trasladados, aun contando todas las realizaciones de las monedas con ese $S$. Un conjunto excepcional de probabilidad exponencialmente pequeña para la ley producto todavía puede contenerlos todos. Bajo la ley uniforme de A.4, la masa del conjunto de esos vectores es a lo sumo $(2H-1)/U^{|S|}$. (A6) impide invertir los cuantificadores y buscar un primo o una lista corta de primos buenos para todos los vectores. Una lista de ese tamaño tiene masa recíproca $o(1)$ y por sí sola no realiza (13).

El siguiente ensayo es contar conjuntamente las elecciones de A.3 que usan las mismas etiquetas en muchos primos **distintos**, manteniendo para cada $p$ los dos tramos y una sola clase. Además del borrado de vértices, en (A1) se puede borrar cualquier familia de aristas con suma de $1/(ql)$ a lo sumo $\kappa\sigma_Q\beta^2$, por la misma cuenta de sitios que en A.1. En particular una familia de $o(n^{0.10390})$ aristas cuesta $o(\beta^2)$ y no puede explicar el fenómeno. Intentaría primero estimar el número de aristas de un emparejamiento para un segundo primo después de revelar los sitios de otro. Imponer ambos sitios sobre la misma arista exige una diferencia múltiplo de $ql$. Queda pendiente explotar ese requisito simultáneamente en una masa positiva de primos. No hay deducción incondicional nueva sobre $\varepsilon_n$.
