# B-376 · Dictamen sobre sumas de ventanas y relaciones enteras

**Dictamen favorable** a los §§1–7 y (1)–(15) del [informe de autor](../../packets/relaciones_enteras/informe.md) y al cálculo del §8 con las precisiones del §5 de esta lectura. Los ensayos del §9 se reproducen. La revisión se refiere a una prueba escrita. En particular, el resultado del §6 recupera una media ponderada. La positividad del mínimo local en el límite inferior y la mejora incondicional en $1/e$ continúan abiertas. El anexo A es una aportación separada del lector.

Codex, revisión independiente `lectura_relaciones376`, lote 301 del 28 de diciembre de 2026 UTC, rama `r20/lectura_relaciones376`. Base `7dd9f454f634d92a0a9a74c0ea823d5971147ecf`, reserva `1c533ae9370e3d3a93803d0abeeac46eebb49076`, versiones 175/16/366. El autor `relaciones_enteras`, lote 294, trabajó en `740358332fa2ace269e9e1e510b9126ea64d8f9a` sobre `4834047a9d6127af106e449a28f04b40070a92d3`, versiones 170/16/361. El autor atribuye el ensayo de Fourier a su discusión con B-377 y los dos órdenes al par de B-373. Rehago los argumentos sobre la entrega de B-376.

## 1. Dónde entra la hipótesis abierta

Para cada entero $M$ grande se consideran **todos** los primos $\mathcal P$ de $(M^a,M^b]$ con $1/2<a<b<1$ fijos. Sea $\lambda=\log(b/a)$. Para una clase por primo, con representante en $[1,p]$ y longitud $L_p$, se tiene
$$
 \sum_p L_p=M\sum_p1/p+O(|\mathcal P|)=(\lambda+o(1))M.
$$
Usé el teorema de los números primos y sumación parcial, válidos con el extremo superior incluido. En particular $|\mathcal P|\sim M^b/(b\log M)$. El error es uniforme en las clases.

El mínimo sobre $U\subseteq[1,M]\cap\mathbb Z$ con todos los $u_p(U)=1$ coincide con el de [B-356, §§1–2](../../packets/umbral_general_lean/informe.md). Para verlo se elige dentro de $U$ una clase completa por primo y se descarta lo que sobra. Recíprocamente, cada unión de este tipo cumple la condición. Concuerda con [las definiciones](../../../RowFractionBands.lean) y [el criterio](../../../RowFractionCut.lean) `below_baseline_of_liminf`. El mínimo se vuelve a tomar en cada longitud antes de tomar el límite inferior.

Reconstruí la implicación condicional. Si $0<\delta\le F_{a,b}$ y $u=1/e<v=a/(1+a)$, para $p\in(n^u,n^v]$ se parametriza su clase mediante $M=\lfloor n/p\rfloor+1$ índices desde 1. Como $p\le M^a$, todos los socios locales son mayores y determinan por inversión de $p$ una clase de índices cada uno. Se pierde a lo sumo el índice final. Para cada $0<d<\delta$ y todo $n$ grande, simultáneamente en esas filas hay al menos $dM-1$ sitios de la fila con un socio mayor. Al sumar, cada sitio se carga a lo sumo por todos sus aciertos menos el mayor. La pérdida total dividida por $n$ es al menos $d\log(v/u)+o(1)$. La capacidad al corte fijo $0<c\le u$, dividida por $n$, está acotada por $-\log c+o(1)$. Se excluye así cada $c>\exp(-1-\delta\log(v/u))$ hasta $u$, tomando $d$ suficientemente próximo a $\delta$. La monotonía de los cortes acota el supremo finito aunque no se alcance. Para $a=0.582$ se tiene $a\sum_{j=1}^9 1/j!>1$, que basta para $v>u$. B-376 cambia la forma de expresar el mínimo en el límite. Falta demostrar $\delta>0$.

En (1) se exige un número fijo de órdenes y de bloques, con todas las variables acortadas según el orden máximo $D$. El soporte de cada columna cabe en la clase correspondiente. En un sitio $x$ el rango de valores del coeficiente en una fila tiene amplitud a lo sumo $2^d$, incluso si faltan vecinos al borde. Por concavidad, con $|U|/M=\rho$, el logaritmo del número de imágenes por bloque es $O_D(M\rho\log(1+O_D(1)/\rho))$. Es $o(M)$ si $\rho\to0$. Se multiplican las cotas, también si las particiones se conocen después de elegir las clases. El número de columnas $N=\sum_p(L_p-D)$ es asintótico a $\lambda M$. La bola binaria de radio $\lfloor N/4\rfloor$ tiene cardinal a lo sumo $[3^{1/4}(4/3)]^N$ con base menor que 2. La mayor fibra contiene dos puntos más separados. Su diferencia conserva todos los bloques. La afirmación no da esa cantidad de relaciones para listas de longitud arbitrariamente creciente.

## 2. Órdenes prefijados y ventanas de longitud exacta

Uso $P=M^b$, $K=M/P$, $\ell=\log M$, $1\le r\le K/\ell^6$ entero, $X_0=K/r$, $s=\lceil28\ell/\log X_0\rceil$ y las longitudes del §2 del autor. Es útil escribir $\alpha=1/\ell$ o, si $X_0\ge M^\varepsilon$, $\alpha=M^{-\varepsilon/16}$. Entonces $M'=M(1-\alpha)$, $R_p=\lfloor M'/p\rfloor$, $N_p=pR_p$ y $T_p=\lfloor\alpha M/(2sp)\rfloor$. En ambas variantes $\alpha K/s\to\infty$ y $R_p+sT_p\le(1-\alpha/2)M/p$. Por tanto la convolución de índices de §2 cabe incluso en la clase más corta. Su transformada tiene módulo $\Phi_p$, lo que prueba la dirección desde las clases completas para cualquier colección de órdenes.

Para la otra dirección mantengo la misma familia de probabilidades en **todos** los controles. Si $z_q=\widehat\mu_q(t)$ y $E$ es el máximo de $\Phi_q(t)$ en un bloque completo, cada suma de $r$ términos consecutivos interiores al bloque tiene módulo $\le rE$. La diferencia de dos ventanas consecutivas realiza $z_u-z_v$ para cualquier par a distancia $r$. El primer orden enlaza cada $a_i$ con $b_{i\bmod r}$. El segundo enlaza $b_i$ con $a_{2i}$ y $a_{2i+1}$. Para ir desde $b_i$ a $b_j$ basta leer los $k=\lceil\log_2 r\rceil$ bits del representante mínimo no negativo de $j-2^k i$ módulo $r$. Cada bit cuesta dos enlaces. Esto incluye $r=1$ con una palabra vacía.

Más directamente, $r z_x$ es la suma de la ventana de los $b_j$ más $\sum_j(z_x-z_{b_j})$. Cada diferencia requiere a lo sumo $2k+1$ enlaces. Sumando los valores absolutos de los coeficientes de las ventanas se obtiene como máximo $1+2r(2k+1)$, suficiente para (5). Las ventanas usadas pueden omitir $x$ y el centro de la frecuencia. El procedimiento requiere (2) también en esas ventanas.

Para cada pareja $(p,h)$ de (3) se tiene $\Phi_p(h/N_p)=0$. Pongo $H=X_0^{49/100}$, $Y=X_0^{12/25}$.

* Si $0<|h|\le H$, entonces $|qh/N_p|\le 2H/K=o(1)$ y $|N_q-N_p|\le P$. El numerador del cociente de senos de (6) es a lo sumo $\pi |h|P/N_p$ y el denominador es al menos $2|h|N_q/N_p$. Sale $O(1/K)$ uniformemente, sin factor $|h|$ residual.
* Para $|h|>H$, todo excepcional produce una fracción reducida $j/q$ en el arco de radio $Y/M$ centrado en $h/N_p$. El numerador es distinto de cero porque $H>Y$, y $|j|<q$ por la elección de representantes en (3). La separación $\ge P^{-2}$ da (7), también para frecuencias negativas. Fuera del arco se tiene $T_q\ge\alpha M/(4sq)$ y el factor corto queda acotado por $2s/(\alpha Y)$. La diferencia $12/25-1/3=11/75$ supera $1/7$. Así se absorbe la constante en (8) aun con $X_0=\ell^6$, pues $\ell^2\le X_0^{1/3}$. Con margen de potencia basta $s=O_\varepsilon(1)$ y $\alpha^{-1}\le X_0^{1/16}$. Al elevar a $s$ la cota es $M^{-4}$.

Si hay $m=|\mathcal P|$ etiquetas, $f$ compañeros prohibidos y $j$ puestos sobrantes, la probabilidad exacta de éxito del bloque aleatorio es
$$
 \left(1-\frac jm\right)
 \frac{\binom{m-1-f}{3r-1}}{\binom{m-1}{3r-1}}.
$$
En particular el fallo está acotado por $3r/m+3rf/(m-1)$. Aquí $m/r\to\infty$. Tomando $f=0$ para las bajas y usando (7) para las altas, se obtiene $O(\ell/X_0+\ell Y/X_0)$. El exponente $1/6+12/25-1$ es menor que $-1/4$. Con $\lceil12\ell/\log X_0\rceil$ particiones independientes, la probabilidad de fracaso para una pareja es a lo sumo $M^{-3}$. Hay menos de $M^2$ parejas. La elección simultánea solo usa los primos, las longitudes y las frecuencias. **Se elige antes de conocer $U$**. Elegir después el bloque acertado para cada pareja conserva el límite de dos órdenes por partición.

## 3. Proyección y suma común

Para cada $p$, la energía en caracteres de índice no divisible por $R_p$ es
$$
 O\big(H(r\ell/K)^2+M(r\ell M^{-4})^2\big)
 =O(\ell^2 X_0^{-3/2}+M^{-4}).
$$
Usé $H\le X_0^{1/2}$ y $r\le K<\sqrt M$. El primer término es $O(\ell^{-7})$. Sobre $\mathbb Z/N_p\mathbb Z$ la media de traslaciones por $p$ conserva exactamente los caracteres de índice múltiplo de $R_p$. Para la masa plegada $\nu_p$, la norma $\ell^1$ de la diferencia con su media $\bar\nu_p$ queda acotada por la raíz de la energía. El factor $\sqrt{N_p}$ de Cauchy se cancela con el de Parseval para esta normalización.

En cada resto de masa $m_c$ la contribución de los sitios ausentes es $m_c(1-n_c/R_p)$. Los $m_c$ son no negativos y suman uno. Algún resto de masa positiva alcanza la proporción requerida. El pliegue preserva el resto módulo $p$ y no aumenta el número de sitios. Por tanto, con $K_p=\lfloor M/p\rfloor$,
$$
 1-u_p(U)\le O(\ell X_0^{-3/4}+M^{-2})+1-\frac{R_p}{K_p+1}
 \ll \ell X_0^{-3/4}+M^{-2}+\alpha+1/K .
$$
Esto prueba (4) y, para $X_0\ge M^\varepsilon$, el error $O_\varepsilon(M^{-\varepsilon/16})$. En ese régimen se usan $O_\varepsilon(1)$ órdenes. Para $b=0.5821$ el ejemplo $r=\lfloor M^{0.417}\rfloor$ permite $\varepsilon=0.0009$.

Para la variante de (12) se conservan las ventanas solo en frecuencias altas. Como $H<R_p$ para todo $p$, en la inversión de $\nu_p-\bar\nu_p$ se incluyen todos los $0<|h|\le H$. El resto tiene norma $\ell^1$ a lo sumo $O(M^{-2})$ por la energía alta. En $[1,M]$ se repite cada residuo a lo sumo dos veces. Para los términos bajos, $|1/N_p-1/M'|\ll 1/(MK)$ y $|x-y|\le M$. Por el teorema del valor medio,
$$
 \left|\frac{e(h(x-y)/N_p)}{N_p}
         -\frac{e(h(x-y)/M')}{M'}\right|
 \ll \frac{1+|h|}{MK}.
$$
Se integra en $x$ con $\mu_p$, se suman los primos con peso $1/p$ y, en la malla común, se usa (12) para el módulo de la suma ponderada. Allí $\Phi_p(h/M')\ll1/K$ por el mismo cociente de senos. Al sumar en $y$ el coste es $O(H^2/K+M^{-2})=O(K^{-1/50})$. El exponente $49/100$ proporciona el margen en (14).

Para $N_*=\min_p N_p$ y $M-N_*<y\le N_*$, ningún $y\pm N_p$ vuelve a $[1,M]$. En los huecos interiores se tiene $\nu_p(y)=0$ para todos los $p$. Por ello el valor absoluto en (14) suma allí las masas de las proyecciones sin cancelaciones. En cualquier clase de $p$ quedan al menos $K_p(1-u_p(U))-2(M-N_*)/p-2$ huecos interiores. Tras multiplicar por $m_c/R_p$ y sumar, el coste del borde es $O(\alpha+1/K)$ por primo antes del peso $1/p$. Se obtiene (13) y su variante de potencia con el término $K^{-1/50}$.

En ambos ensayos completar una clase por primo añade a lo sumo $2M\sum_p(1-u_p(U))/p$ sitios. El mínimo normalizado queda a distancia $o(1)$ de $f(M)$, con el mismo límite inferior. La media del §6 por sí sola puede perder un primo de peso pequeño. Tampoco se pueden separar los módulos en (12) sin una prueba adicional.

## 4. Cubos y extremos de las diferencias

En §7, $\chi$ se conoce antes de elegir las clases y las traslaciones. Se permiten hasta $\ell^C$ colores, con $C$ fijo, y $1\le D\le\tfrac14\log_2\ell$. Fijada una ventana de base $Q$ y un color, sea $m=2D$, $N=4\lceil Q\rceil$ y $\delta$ la densidad del residual en el grupo de orden $N$. El promedio de cubos de dimensión $j+1$ es la media de los cuadrados de la proporción de orígenes válidos a direcciones de dimensión $j$ fijas. El cambio $(x,h)\mapsto(x,x+h)$ es biyectivo. Por inducción y Cauchy se tiene al menos $\delta^{2^m}$. Para una colisión entre dos vértices distintos se despeja una dirección con coeficiente $\pm1$, también para $N$ compuesto.

Mientras queden $Q\ell^{-C-6}$ elementos o más, $\delta^{2^m}\ge\exp(-O_C(\sqrt\ell\log\ell))$ domina a $4^m/N\ll\ell M^{-a}$. Existe un cubo sin colisiones. La ventana tiene longitud menor que $N/2$, así que las aristas paralelas se levantan a incrementos enteros iguales. Tras invertir los signos negativos se tiene $\sum_j h_j\le Q/\ell$. Hay $O(\ell^2)$ ventanas, por lo que la masa recíproca residual es $O(\ell^{-4})$. Este paso funciona con las ventanas recortadas.

Poniendo $\eta=1/\ell$, se cumple $k+D\le (1-7\eta)M/Q$ uniformemente, dado que $(D+1)/(\eta K)\to0$. Así $x_\omega\ge\eta M$ y el último extremo es a lo sumo $[3\eta+(1-7\eta)(1+\eta)]M<M$. La elección $1\le c_p\le p$ asegura $(x_\omega-c_p)/p\ge0$. Hay a lo sumo $8\eta M/p+O(1)$ posiciones nulas por fila usada. Las demás filas aportan $o(M)$ en conjunto.

Para cada $d\in[1,D]$, al multiplicar la suma consecutiva por $1-X^p$ solo quedan los extremos 0 y $k$. El factor restante desplaza ambos a lo sumo $d-1$. Cada desplazamiento está en la lista de marcas $b_j$ y su exponente $x_\omega+b_jp_\omega$ es invariante al cambiar el bit $j$. El coeficiente cambia de signo. Esto prueba (15) por cubo, incluidos los extremos del rango de $d$.

Finalmente, las traslaciones son independientes **entre** cubos. Para un sitio $y$ y las $L\asymp\eta M$ opciones de traslación, cada fila acierta con probabilidad $1/p+O(1/L)$. Dos filas del mismo cubo prescriben una sola opción a lo sumo, pues $pq>M$. La suma de los errores por filas y parejas es $O(2^{2D}|\mathcal P|/L)=o(1)$. Luego la probabilidad de omitir $y$ es a lo sumo $a/b+o(1)$, uniformemente en $y$. Se alcanza el tamaño de unión declarado. La elección aleatoria no afecta a (15). El cuantificador sobre colores es importante, ya que el cubo debe ser monocromático.

## 5. Puntos medios, §8 del autor

Interpreto la progresión elegida como un tramo consecutivo de su clase, de paso $q$ y longitud común par $L$, y los signos como independientes con cada valor equiprobable. Para $p\ne q$, la reducción de los $L<p$ índices de la progresión es inyectiva módulo $p$. La esperanza del producto elimina términos de etiquetas distintas y conserva todos los de una misma etiqueta, incluida la diagonal. Si $y$ es un encuentro, para cada $w\ne y$ de igual paridad de índice el punto $(y+w)/2$ es un término de la progresión. Se obtienen $L/2-1$ contribuciones distintas. La norma cuadrática esperada es $m(m-1)L$, pues se suman $L$ unos por par ordenado. La permutación $c\mapsto2c-c_p$ preserva la norma y Cauchy permite incluso todos los encuentros posibles.

La observación $m/L\to\infty$ se refiere a una **franja diádica completa** contenida en $\mathcal P$. En ese caso $m\asymp Q/\log Q$ y $Q^2/(M\log Q)\to\infty$. Una intersección arbitrariamente corta de una franja diádica con $\mathcal P$ puede tener muy pocos primos. La identidad y el diagnóstico de Cauchy valen también en ese caso, sin usar la observación asintótica. El trabajo externo mencionado por el autor es una motivación. La prueba examinada no necesita un resultado de ese artículo y no he verificado la atribución bibliográfica.

## 6. Identificación y contrastes

Hice la consulta de solapamiento y la reserva en la copia común. Al cotejar la entrega con `main` local `3dba235b538c9d227ca3ca4fbe4ef6c837483b33`, versiones 176/16/367, permanecían idénticos la ficha, el relevo de autor, la reserva, las fuentes y los controles usados. No hay remoto configurado. Leí el protocolo, las hojas del grupo, la ficha, las siete fuentes y las dos evidencias del relevo. Consulté el estado, el diario y la tabla de intentos en las entradas pertinentes. De los antecedentes reconstruí la implicación de B-356 usada en §1, sin revisar de nuevo sus demás resultados ni los de las otras cinco fichas históricas. Las huellas SHA-256 cotejadas son las siguientes.

| Documento | SHA-256 |
|---|---|
| [Obstáculo](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-356](../../packets/umbral_general_lean/alcance.md) | `3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02` |
| [B-357](../../packets/denominadores_intervalos/alcance.md) | `e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d` |
| [B-364](../../packets/menores_centrales/alcance.md) | `7560e0e2af1048da7ee87e0ee050c8a28c463fd9f5851f536ee0b212df429b17` |
| [B-360](../../packets/paridad_simultanea/alcance.md) | `68631e3ab6f5757aefd9a2dc01d3f57e9643560df117b00a976e1005e234544e` |
| [B-362](../../packets/rango_sin_segmentos/alcance.md) | `76a8c49d69912f32fd5ddc974f94a6840ded26e56294f9216cae4aa8c84d9c4f` |
| [B-365](../../packets/segmentos_propios/alcance.md) | `bb9665c5c5a24d4cc8b68da5da4d96a9e9acf47a53a1f8b0f77fe1bd7aeb2ae5` |
| [B-376, informe](../../packets/relaciones_enteras/informe.md) | `d0ffced16b13ddc9125dcd689a366e8ab496f23fb8ce333f9f7dafc6a50acf65` |
| [B-376, verificador](../../packets/relaciones_enteras/verificar.py) | `702b79442f80533c220dc5b0eba5563fc610e00e19e18df26f6fe28de8d9b9fe` |
| [B-376, recibo](../../packets/relaciones_enteras/gate0_receipt.json) | `ec36e8339d411aef6f36dc491a03c9bbad4a9ffef24d21f133831963d80ce583` |
| [Control del lector](control.py) | `e016188649061fcce927a42dac8397e499df20428deff157fcc47a687a0022d5` |

Ejecuté `python3 -B` y `python3 -B -O` para cada una de las seis rutas `existing_checks`, el verificador de autor y `research/reviews/lectura_relaciones376/control.py`, con y sin `--self-test`. Límite por ejecución de diez segundos y 2 000 000 000 bytes de espacio de direcciones. En cada pareja coincidieron los bytes de salida y quedaron vacíos los diagnósticos de error. Códigos 0 para las ejecuciones normales y 10 para las falsaciones. La salida normal de autor tiene SHA-256 `835d67be451ae29fa952799891c264fd79d5376f25949d4576d54b7b12523d83`, como el recibo. La del lector tiene SHA-256 `9607c78154d873b3fd72582b6099196983204462b4ea8248d11cf306bfa47c2b`.

```text
B-376 OK (41, 15) (12635, 7) (Fraction(49, 100), Fraction(12, 25)) (270, ((91, 153), (91, 153), (91, 153))) (16, 3118, 2592, 3118)
CONTROL_OK 1149 1564 (146, 10) [(12, 9, 13824), (9, 8, 528), (6, 6, 64), (9, 9, 512), (6, 6, 64), (6, 6, 64)] (919, 887, 550561682864793600) 4 (4, 13)
VIOLATION: permutación, media, resto, agregado, extremo, peso, signo, momento, paridad, diagonal
```

El control independiente produce certificados lineales de 1 149 coordenadas de las ventanas y coteja 1 564 probabilidades hipergeométricas. En 146 soportes prueba la desigualdad de huecos interiores, diez veces con cota inferior positiva. Admitir el extremo $M-N_*$ en la zona sin pliegue falla para $U=\{101\}$ con $M=101$ y $N_*=85$. El ejemplo de las masas sobre 1 y 16 solo ilustra la cancelación en una frecuencia. En seis sistemas pequeños se comparan número de variables, rango racional y parejas binarias de igual imagen con un cálculo por diferencias ternarias. Un segundo cubo, de origen 100043 e incrementos 440, 630, 726 y 804, verifica las cancelaciones y el primer momento no nulo del anexo A.2 por diferencias sucesivas. En él se prueban identidades finitas, sin presuponer que se hayan alcanzado los umbrales asintóticos. Se cuentan además las orientaciones de dos circuitos y la media exacta de signos del §8.

Pasaron `python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/relaciones_enteras --strict-warnings`, `git diff --check`, la comprobación de espacios en los dos archivos nuevos y `python3 -B tools/check_public.py`. La compuerta del paquete verifica forma y recibo. La reejecución y la reconstrucción matemática son comprobaciones separadas. No se ejecutó Lean ni se modificó el manuscrito.

## Anexo A. Qué distingue el número de relaciones

Argumentos del lector, separados del dictamen sobre el texto de autor. Escribo $S=\bigcup_p I_{p,c_p}$ para la unión real de las clases, $m=|\mathcal P|$ y $N_0=\sum_p L_p$. Son válidos los mismos extremos $1/2<a<b<1$.

### A.1. Rango, fibra y recuento ponderado

Sea $A$ la matriz entera conjunta de (1) para una lista fija no vacía de órdenes con máximo $D$, y una o varias particiones completas en número fijo de bloques. Se usan las mismas $N=N_0-Dm$ variables en cada control. Sea $B$ el número total fijo de salidas polinómicas y $g$ el rango racional. Entonces
$$
 |S|-Dm\le g\le B|S|.
 \tag{R1}
$$
La cota superior cuenta filas. Para la inferior se elige un orden y se suman los bloques de una partición. En cada primo las $L_p-D$ columnas locales son independientes por sus primeros coeficientes no nulos, todos en posiciones diferentes. En el espacio de dimensión $L_p$ de la clase basta añadir $D$ vectores para completarlas. Tras completar todas las clases se generan todos los vectores coordenados de $S$. La matriz inicial tenía rango al menos el de la suma por bloques. La cota inferior también vale para un solo orden creciente $D=o(K)$ y conserva $Dm=o(M)$.

Defino
$$
 W_A=\sum_{v\in\ker A\cap\{-1,0,1\}^N}2^{-|\operatorname{supp}v|}.
$$
Si $b_y$ es el número de entradas binarias de imagen $y$ y $J$ el número de imágenes distintas, entonces
$$
 \frac{2^N}J\le W_A=2^{-N}\sum_y b_y^2
       \le \max_y b_y\le 2^{N-g}.
 \tag{R2}
$$
En efecto, cada diferencia $v$ tiene $2^{N-|\operatorname{supp}v|}$ realizaciones como pareja ordenada de vectores binarios. La primera desigualdad sale de Cauchy. Para la última, los valores en las $N-g$ columnas fuera de una base determinan el resto de las coordenadas de la fibra.

Por (R1), (R2) y el argumento de imágenes del §1, para los órdenes y bloques fijos son equivalentes
$$
 |S|=o(M),\qquad \dim_{\mathbb Q}\ker A=N-o(M),\qquad
 \log_2 W_A=N-o(M),\qquad \log_2\max_y b_y=N-o(M).
 \tag{R3}
$$
La condición sobre la fibra implica la de escasez por el último extremo de (R2). Para la recíproca se tiene $\log_2 J=o(M)$. Un ahorro lineal uniforme en $\log_2 W_A$ daría la positividad buscada. La equivalencia por sí sola no establece el ahorro.

### A.2. El orden cero falla en toda la familia de §7.1

Cada sitio simple, cubierto por una sola clase, obliga a que su posición de entrada sea nula si interviene en (1) para $d=0$. Hay por lo menos $2|S|-N_0$ sitios simples, ya que el resto de la unión aparece al menos dos veces. A lo sumo $Dm$ de ellos quedan fuera al recortar las variables. En §7.1 se obtiene así un mínimo de
$$
 \big[2(1-e^{-\lambda})-\lambda-o(1)\big]M
$$
ceros, con $\lambda=\log(b/a)\in(0,\log 2)$. El coeficiente fijo es positivo porque la función $2(1-e^{-x})-x$ vale cero en el origen y tiene derivada positiva hasta $\log 2$. Esto excluye el orden cero con soporte casi completo, aunque se modifiquen los signos individualmente, e incluso para cualquier unión que satisfaga esa misma cota inferior de tamaño.

Hay además una obstrucción propia de la fórmula de §7.3, sin condición sobre el tamaño de la unión. Con los signos del autor la contribución de un cubo al orden cero es
$$
 \sum_{i=0}^{k-1} X^{t+ip_0}\prod_{j=1}^{2D}(1-X^{(i-b_j)h_j}).
$$
Los términos con $i<D$ se anulan. Para $D\le i<k$ el coeficiente de $(X-1)^{2D}$ es $\prod_j\big((i-b_j)h_j\big)$ y tiene signo $(-1)^D$. Los posibles exponentes negativos de los factores aislados no afectan al desarrollo en $X=1$. Por tanto ningún color con cubos cancela en orden cero, sin importar sus traslaciones. Esta prueba usa la orientación de signos escrita por el autor.

### A.3. Muchas relaciones casi completas con unión grande

Para el orden uno solo y un color se pueden conseguir $\exp(\Omega(M))$ relaciones distintas de altura uno con **el mismo soporte** de $N_0-o(M)$ posiciones y una unión de densidad positiva. Empiezo por elegir las traslaciones del §7 de modo que
$$
 |S|=(1-e^{-\lambda}+o(1))M.
 \tag{R4}
$$
En la prueba de §7.4 la suma de las probabilidades de los cubos es $\lambda+o(1)$ al combinar la estimación de las parejas con la cota de unión. El máximo de estas probabilidades es $O(2^{2D}(M^{-a}+1/L))=o(1)$. Así la suma de sus cuadrados es $o(1)$ y la probabilidad de omitir un sitio con todos los cubos es $e^{-\lambda}+o(1)$, uniformemente en el sitio. Las filas residuales añaden $o(M)$ puntos. La esperanza del cardinal satisface (R4). Al pasar de una elección mínima a una máxima cambiando una traslación por vez, cada cambio afecta a lo sumo $O(2^{2D}(1+M^{1-a}))=o(M)$ sitios. Existe por ello una elección que cumple (R4).

Consideremos las posiciones no nulas de §7.3 como aristas $x\longrightarrow x+p$ de un grafo en $S$. El signo negativo invierte la orientación. Por (15) con $d=1$ existe una orientación con igual grado de entrada y salida en cada vértice. El número de aristas $E$ es $(\lambda+o(1))M$. Todos los grados son pares, digamos $2d_x$. Cada orientación equilibrada da una relación de altura uno con ese mismo soporte.

En cada vértice se pueden emparejar los extremos incidentes de $(2d_x)!/(2^{d_x}d_x!)$ maneras. Cada sistema de emparejamientos se descompone en circuitos que se pueden orientar. Cada orientación equilibrada es compatible con exactamente $\prod_x d_x!$ sistemas, al enlazar cada entrada con una salida. Resultan al menos
$$
 \prod_{x\in S}\frac{\binom{2d_x}{d_x}}{2^{d_x}}
 \ \ge\ (3/2)^{E-|S|}
 \ =\ (3/2)^{(\lambda-1+e^{-\lambda}+o(1))M}
 \tag{R5}
$$
orientaciones. Para la desigualdad, el factor vale uno en $d=0,1$ y al pasar de $d$ a $d+1$ se multiplica por $(2d+1)/(d+1)\ge3/2$ si $d\ge1$. El exponente principal es positivo. Las orientaciones nuevas pueden cambiar de signo dentro de una fila. No se afirma que conserven otras diferencias.

También hay al menos $E-|S|$ relaciones de altura uno linealmente independientes sobre esas aristas, permitiendo soportes menores. Basta tomar un bosque generador y, para cada arista exterior, orientar el ciclo fundamental que forma con el bosque. Cada uno contiene una arista exterior exclusiva. Incluso esta cantidad lineal de relaciones independientes admite una unión grande.

**Siguiente ensayo.** Para los órdenes simultáneos $0,1$, la segunda igualdad se puede sustituir por la de los extremos finales, ya que la diferencia de orden uno resta las salidas de llegada a las de partida. La aplicación conjunta es entonces, tras negar una de las salidas, la incidencia de un grafo bipartito con dos copias de los sitios y aristas $x_{\rm izq}\to(x+p)_{\rm der}$. Conviene buscar una cota uniforme para el recuento ponderado (R2) de sus circulaciones con signos. El ejemplo de (R5) da muchas orientaciones equilibradas en el grafo con las dos copias identificadas. Por A.2, en la versión bipartita de ese mismo ejemplo se perdería una proporción positiva de las aristas. Sigue pendiente demostrar un ahorro uniforme para todas las elecciones de las clases.
