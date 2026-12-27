# B-238 · Dictamen independiente sobre los cruces a través de la raíz

Codex, `lectura_superior`. 27 de diciembre de 2026. Revisión escrita completa del [informe de Claude Code](../../packets/opus_superior/informe.md), del [contraste del orquestador](../../packets/opus_superior/contraste.md) y de su [programa](../../packets/opus_superior/verificar.py). Las referencias de línea corresponden a los ficheros de la tabla de huellas del §8.

**Dictamen.** El informe original contiene errores. La primera cifra falsa está en la línea 12. El primer fallo que afecta a la cadena del teorema 6 está al final del lema 5, línea 94. El contraste corrige las constantes y salva la conclusión uniforme del lema mediante el número global de posiciones con dos o más aciertos. Son válidos el teorema 6 así reparado y el corolario 7 bajo su hipótesis. Quedan abiertas la pérdida lineal para clases libres, la mejora del límite superior $1/e$ y la exclusión de coberturas en $0{,}36$.

Mi ensayo inicial fue tomar un centro de grado inferior uno y después dos centros con módulos coprimos. El primero pone a prueba el error relativo. El segundo comprueba si se pueden sumar los recuentos locales. La regla de cierre fue reconstruir cada implicación, identificar qué queda en pie ante estas pruebas y cotejar las masas con un cálculo independiente. En el §6 doy además un límite para la propuesta multicentro aun permitiendo repetir primos.

## 1. Marco y cuantificadores

Para $I=\{1,\ldots,n\}$, $\theta=1/e$ salvo indicación expresa, tomamos **una sola clase** $C_p$ de cada primo $n^\theta<p\le n$, con libertad de elección simultánea. Escribo $D$ para el grado total, $W=\sum_I(D-1)_+$, $V=\#\{D=0\}$ y, como el contraste, $h=\#\{D\ge2\}$. En otras notas del proyecto $h$ designa los huecos. Aquí $h\le W$ y
$$
 W-V=\sum_p|C_p|-n=(-\log\theta-1)n+O(n/\log n). \tag{1}
$$
La igualdad usa $\sum D=n-V+W$. La aproximación usa $|C_p|=n/p+O(1)$, $\pi(n)\ll n/\log n$ y Mertens. Para estos dos insumos basta la prueba elemental de [B-196, §1](../../packets/choque_entre_bandas/informe.md). Los errores son uniformes en las clases.

Fijamos $z=1/2-\delta$, $\theta<z\le1/2$. Llamo $A_z$ a los primos de $(n^\theta,n^z]$ y $U$ a los de $(\sqrt n,n]$. El grado en una familia $F$ es $D_F$. En un punto $x$ escribo $\Phi_z(x)=\sum_{p\in A_z,\ x\in C_p}1/p$, el $\Phi_\delta$ del original. El caso $z=1/2$ completa la definición que en la línea 33 se dio solo para $\delta>0$.

Las cotas incondicionales valen para todo $n$ suficientemente grande en función de las bandas y después para toda asignación y todo centro. Se admiten elecciones que dependan de todas las demás. Por (1), si $\theta_n\to1/e$ y $V=o(n)$ se tendría $W=o(n)$. Para aplicar una banda interior fija a estas sucesiones se toma su inicio estrictamente mayor que $1/e$. La familia completa del corte exacto $1/e$ puede faltar en una sucesión que se acerque por arriba.

## 2. Informe original de Claude Code

| Pasaje | Veredicto sobre la versión recibida |
|---|---|
| §§1–2, lema 1 | Correcto. Los grados de familias disjuntas se suman sin duplicar etiquetas. El ejemplo de la línea 51 suma $1\,000\,002$. La frase sobre grado superior «típicamente 1» carece de medida especificada. |
| §3, lema 2 | Correctos la integral, la identidad simbólica y el sentido de la cota. Son erróneos $0{,}0392055$ y $0{,}0392067$. El valor $0{,}017494\ldots$ sí es correcto. La estimación de Simpson citada sin resto no certifica las cifras. |
| §3, proposición 3 | Correctos el producto asintótico y la fórmula variacional. Fallan la cifra del supremo, su ubicación y la pretensión de responder negativamente a la ficha. Evaluar cuatro puntos no localiza el máximo. |
| §4, dos primos inferiores | Correcto el término simbólico. El decimal y la comparación para todo $\delta$ fallan. Mertens con el error declarado da $O(n/\log n)$ al sustituir la masa de la banda por su límite. El error $O(n/\log^2 n)$ del redondeo por parejas se conserva por separado. Para esa precisión total haría falta una entrada más fuerte, por ejemplo el teorema de los números primos con resto clásico. |
| §5, lema 5 | (a), (b) y la cota con diagonal de (c) son correctas. Falta justificar el paso al error relativo. El enunciado global queda probado por la reparación del §4 de este dictamen. |
| §6, teorema 6 | Válido con esa reparación. La referencia a una única línea de base en la línea 112 omite antecedentes más fuertes. La separación entre esta potencia y la linealidad es polinómica. |
| §6, corolario 7 | Válido tal como se formula en la línea 114. La hipótesis de la línea 20 exige algo más fuerte. No se ha establecido la condición que permitiría aplicar la conclusión a todas las coberturas pertinentes. |
| §7(a)–(b) | Incorrectos el decimal del centro total y la partición exacta para longitudes enteras prefijadas en general. |
| §7(c)–(d), §9 | El recuento local sí distingue incidencias de posiciones. Se mantienen los cuantificadores con $\delta$ fijo y los condicionales indicados. En (1) el error está acotado por $O(n/\log n)$. No tiene por qué ser de orden exacto $n/\log n$ para cada asignación. |
| §§8 y 10 | El obstáculo para una sola escala es real. La generalización a todo centro individual y la suma de las cotas bajo coprimalidad son falsas. |

### 2.1. Qué se cuenta

Si $a=D_F(x)$, $b=D_G(x)$ con $F,G$ disjuntas, se tiene
$$
 \mathbf1_{a>0}b\le(D(x)-1)_+,\qquad
 ab\le\min(a,b)(a+b-1)_+\le\min(a,b)(D(x)-1)_+ .
$$
En la segunda desigualdad basta que $a,b$ sean positivos y observar que el mayor es a lo sumo $a+b-1$. Si alguno se anula el producto es cero. En [B-150](../../../RowMass.lean) se usa $ab\le T^2(a+b-1)_+/(4(T-1))$ cuando $T\ge2$ y $a+b\le T$, por $4ab\le(a+b)^2$ y la monotonía de $t^2/(t-1)$ desde dos. El mínimo permite pares de grados muy desiguales. Por ejemplo $(7,1)$ admite mínimo uno y falla el tope uno para el grado inferior en un sitio común.

Para $F=A_z,G=U$ distingo
$$
 J_\theta(z)=\sum_{p\in A_z}\ \sum_{\sqrt n<q\le n/p}|C_p\cap C_q|,
 \qquad T_\delta=\sum_I D_{A_z}D_U,\qquad
 J_\theta(z)\le T_\delta\le\mu W,\quad \mu=\max_I\min(D_{A_z},D_U).
$$
Las sumas en $p,q$ se entienden siempre sobre primos. Para primos distintos con $pq\le n$ hay una clase común módulo $pq$, de tamaño $\lfloor n/(pq)\rfloor$ o $\lceil n/(pq)\rceil$. En la frontera $pq=n$ hay exactamente un punto. Para $pq>n$ puede haber cero o uno. Con todas las clases por un centro ya $T_\delta\ge |A_z||U|$, que para $z>\theta$ fijo crece más rápido que $n$ por el teorema de los números primos. También pueden coincidir allí todas las clases de $U$. No se dispone por este método de un segundo momento $O(n)$ para sus grados.

### 2.2. Dónde se pierde la uniformidad

Sea $P_x=\{p\in A_z:x\in C_p\}$, $\Phi=\Phi_z(x)$ y $B_x=\sum_{p\in P_x}p^{-2}$. Las progresiones comunes de dos parejas distintas de $P_x$ solo comparten $x$. El módulo común contiene al menos tres primos mayores que $n^\theta$, de producto mayor que $n$ porque $3\theta>1$. Esta propiedad vale también para $\theta=9/25$. Al excluir $x$ y redondear se pierden a lo sumo dos términos por pareja. Para $\delta>0$ fijo y $n$ suficientemente grande resulta
$$
 h\ \ge\sum_{\{p,r\}\in\binom{P_x}{2}}(|C_p\cap C_r|-1)
 \ \ge\ (1-2n^{-2\delta})\frac n2(\Phi^2-B_x). \tag{2}
$$
El original observa $B_x=o(1)$ y precisa $o(\Phi^2)$ para eliminarlo de este modo. Con todas las clases por $1$ y $x=1+p$ para un solo primo $p\in A_z$ se tiene $P_x=\{p\}$ y $B_x=\Phi^2>0$. El error relativo local vale uno en una familia infinita de ejemplos. El $h$ global incluye posiciones de otras parejas, y eso permite salvar el enunciado.

## 3. Contraste del orquestador, §1 · Masas y fronteras

**Favorable** para el conteo, la tabla, la corrección del §4 original y la comparación de los rectángulos. La advertencia sobre media unidad se refiere a esos rectángulos. El triángulo entero que empieza en $0{,}36$ merece distinguirse.

### 3.1. Triángulos y rectángulos

La suma de los errores individuales del resto chino en $J_\theta(z)$ está acotada por $\sum_p\pi(n/p)\ll(n/\log n)\sum_{p\in A_z}1/p=O(n/\log n)$, con $p$ restringido a $A_z$. Para $t=\log_n p$ la masa de los $q$ vale $\log(2(1-t))+O(1/\log n)$ uniformemente, incluso si $t=1/2$. La función acumulada de las masas de $p$ hasta $n^t$ es $\log(t/\theta)+O(1/\log n)$ en $[\theta,z]$. Integrar contra $f(t)=\log(2(1-t))$ cuesta un error adicional $O(1/\log n)$ porque $|f(z)|+\int_\theta^z|f'|$ está acotado. En consecuencia
$$
 J_\theta(z)=n S_\theta(z)+O(n/\log n),\qquad
 S_\theta(z)=\int_\theta^z\log(2(1-t))\frac{dt}{t}
 =\log2\log(z/\theta)+\operatorname{Li}_2(\theta)-\operatorname{Li}_2(z). \tag{3}
$$
La última identidad se obtiene integrando la serie de $\log(1-t)$, absolutamente convergente en el intervalo. En particular $S(\delta)=S_{1/e}(1/2-\delta)$. La cola de $\operatorname{Li}_2(1/e)$ tras diez términos es menor que $10^{-6}$ como dice el autor, pero el valor correcto es $0{,}408754287348\ldots$.

Para dos franjas fijas de exponentes $(u,a],(b,c]$, con $\theta\le u<a<1/2\le b<c\le 1-a$, el límite por entero es $\log(a/u)\log(c/b)$ por la misma cuenta. Las igualdades de los extremos siguen permitiendo $pq\le n$. Con las desigualdades estrictas originales se obtiene el mismo supremo por aproximación de extremos fijos. Para $0<\theta<1/2$ el supremo es el máximo de
$$
 f_\theta(a)=\log(a/\theta)\log(2-2a),\qquad
 a(1-a)f'_\theta(a)=(1-a)\log(2-2a)-a\log(a/\theta).
$$
El segundo miembro decrece estrictamente, cambia de signo entre $\theta$ y $1/2$ y tiene un único cero. La concavidad estricta descrita en el contraste también se deduce de la regla del producto. En las tres columnas numéricas de la tabla, el valor está estrictamente entre el decimal escrito y ese decimal más una unidad de su última cifra.

| $\theta$ | $a$ óptimo en el límite | $M(\theta)=\max f_\theta$ | $S_\theta(1/2)$ |
|---|---:|---:|---:|
| $1/e$ | 0,43331873752619 | 0,020495712948 | 0,039207927525 |
| $9/25$ | 0,42925631387468 | 0,023283860770 | 0,044419408702 |

El ensayo de la línea 67 da en realidad $f_{1/e}(0{,}4353)=0{,}020477427927\ldots$. El intervalo propuesto $0{,}020514\pm10^{-5}$ deja fuera el máximo. El rectángulo crítico queda por debajo de $H=-1-\log(9/25)\in(0{,}021651247531,0{,}021651247532)$. Esto restringe una deducción que garantice una unidad de pérdida por cada cruce de **ese** rectángulo. No da cota superior para $W$ ni descarta que exista un margen positivo menor capaz de mejorar $1/e$. Al corte $9/25$ ya sirven para superar $H$ en masa las franjas $(0{,}361,0{,}429]$, $(0{,}501,0{,}570]$. La suma de sus extremos superiores es $0{,}999$ y el producto de masas supera $0{,}02226$.

### 3.2. Comparar masas y comparar el coste deducido

Para $\theta=1/e$, las parejas inferiores distintas no ordenadas satisfacen
$$
 \frac1n\sum_I\binom{D_{A_z}}2=L(z)+o(1),\qquad L(z)=\frac12(1+\log z)^2 .
$$
En efecto, se quita la diagonal $\sum_{p\in A_z}1/p^2=o(1)$ al cuadrado de la masa y el redondeo cuesta $O(\pi(n^z)^2/n)$. Se obtiene $L(1/2)=0{,}047079326399\ldots$. Para $\Delta=\max_I D_{A_z}$, el argumento por parejas inferiores da $\Delta W/n\ge 2L(z)-o(1)$ por $d(d-1)\le\Delta(d-1)_+$, y el mixto da $\Delta W/n\ge S_{1/e}(z)-o(1)$. Hay dos comparaciones.

Para $j=1,2$ sea $F_j=S_{1/e}-jL$. Entonces
$$
 zF'_j(z)=\log(2-2z)-j(1+\log z).
$$
Esta expresión decrece de positiva a negativa. Como $F_j(1/e)=0$, hay un único cero interior al comprobar signos opuestos en $0{,}4$ y $0{,}49$. El cero de $F_1$ está entre $0{,}486085211508$ y $0{,}486085211509$. El de $F_2$, entre $0{,}439321070617$ y $0{,}439321070618$. En ambos casos gana la cantidad mixta por debajo de ese cero. Por tanto $\delta=0{,}1$ favorece el cruce superior y $\delta=0{,}01$ refuta la comparación universal incluso entre masas.

### 3.3. La aplicación a $0{,}36$

El corolario 7, con $\mu\le K$ fijo, da $W\ge J_\theta(1/2)/K$. Para el triángulo crítico basta $K=1$ para superar $Hn$ con margen y $K=2$ ya no basta por esa cuenta. Ninguno de los dos rectángulos de la tabla alcanza $2H$. **Con el triángulo de inicio $9/25$ sí basta $K=2$**, pues
$$
 S_{9/25}(1/2)/2-H\in(0{,}000558456819,0{,}000558456820).
$$
Incluso se puede controlar solo el residual $R=\sum_x (J_x-2(D(x)-1)_+)_+$, donde $J_x$ cuenta en $x$ las parejas de (3) con $z=1/2$ y $\theta=9/25$. Se tiene $J_{9/25}(1/2)\le2W+R$. En una sucesión con $V=o(n)$ sería necesario
$$
 R/n\ge S_{9/25}(1/2)-2H-o(1)>0{,}001116913638
$$
eventualmente. Para esta comparación ya hay un antecedente en [ronda 6, presión doble](../../../concentracion/ronda6/r6_tres_altos.md), con la [integral](../../../concentracion/ronda6/r6_cuadros.md) sobre $0{,}36<t\le0{,}4985$, $0{,}5005<s\le0{,}999-t$. Su margen bruto sobre $2H$ es $0{,}000217207046\ldots$. La [ronda 7](../../../concentracion/ronda7/tresaltos.md) también usa esa presión. Verifiqué la cuenta de masas necesaria aquí sin usar sus estimaciones de proyecciones.

Hay que precisar a qué asignaciones se impondría la condición. La restricción de una cobertura en $9/25$ a los primos del corte crítico conserva la elección de clase y solo baja $W$. Puede dejar muchos huecos. Una hipótesis limitada a **coberturas críticas** no se traslada a esa restricción. Para excluir coberturas en $9/25$ se necesita el margen para cada cobertura hipotética allí, directamente o en su restricción. Para bajar estrictamente de $9/25$ basta obtenerlo para toda sucesión con $V=o(n)$ en ese corte. En efecto una sucesión de coberturas con cortes $\ge9/25-o(1)$ daría tales asignaciones tras añadir clases o quitar a lo sumo $o(n)$ incidencias por (1) y Mertens. Ningún tope fijo para $\mu$ vale para todas las asignaciones sin condición, como muestra el centro común.

## 4. Contraste del orquestador, §2 · Reparación del lema 5

**Favorable** para el $h$ global de la familia completa, $\theta=1/e$ y cada $0<\delta<1/2-\theta$ fijo. Pongo $a_n=1-2n^{-2\delta}>0$ para $n$ grande. De $B_x\le n^{-\theta}\Phi$ y (2) se deduce
$$
 \Phi(\Phi-n^{-\theta})\le\frac{2h}{n a_n},\qquad
 \Phi\le n^{-\theta}+\sqrt{\frac{2h}{n a_n}} . \tag{4}
$$
La segunda desigualdad es inmediata si $\Phi\le n^{-\theta}$. En otro caso el cuadrado de $\Phi-n^{-\theta}$ está acotado por el primer miembro.

Aplico (4) primero con $\delta=1/10$, independientemente de la banda final. Si $h\le\sqrt n$, en todos los puntos $\Phi=O(n^{-1/4})$ y por $p\le n^{2/5}$ se tiene $D_{A_{2/5}}\le n^{2/5}\Phi=O(n^{3/20})$. Solo los $h$ puntos pueden contribuir a las parejas internas, que sumarían $O(hn^{3/10})=O(n^{4/5})$. Esto contradice $L(2/5)>0$ en §3.2. Así $h>\sqrt n$ uniformemente para $n$ grande. La prueba no usa la conclusión relativa para establecer esta desigualdad.

Ahora $n^{-\theta}/\sqrt{h/n}\le n^{1/4-\theta}\to0$ y $a_n\to1$ para la $\delta$ fijada. En (4) queda
$$
 \max_x\Phi_z(x)\le(1+o(1))\sqrt{2h/n},\qquad
 W\ge h\ge (1-o(1))\,n\Phi_z(x)^2/2 \quad(x\in I).
$$
No se ha dividido por $\Phi$ ni se excluyen centros vacíos. Este razonamiento no permite poner directamente $\delta=0$, ni hacer que $\delta$ dependa de $n$ sin volver a estimar $a_n$.

**Comprobación independiente de $h$.** Mertens da una masa recíproca separada de cero en $(n^{1/e},n^{0{,}37}]$, luego hay $\gg n^{1/e}$ primos en ella. Se pueden elegir $m=\lfloor n^{1/4}\rfloor$ parejas disjuntas de etiquetas. Cada progresión común tiene al menos $n^{0{,}26}-1$ elementos y dos progresiones distintas se encuentran a lo sumo en un punto por divisibilidad de las diferencias. La unión de estas progresiones está en $\{D\ge2\}$, así que $h\ge m(n^{0{,}26}-1)-\binom m2>\sqrt n$ eventualmente. Esto da el paso crítico de la reparación sin usar (4) para la franja auxiliar.

**Teorema 6.** Como $\Delta\le n^z\max_x\Phi_z(x)$, obtenemos
$$
 (S_{1/e}(z)-o(1))n\le\Delta W\le(1+o(1))\sqrt2\,n^{-\delta}W^{3/2}.
$$
Se deduce $\liminf_{n\to\infty}\min_{\rm clases}W/n^{(2+2\delta)/3}\ge(S_{1/e}(z)/\sqrt2)^{2/3}$. Para $\delta=1/10$, $S_{1/e}(2/5)=0{,}017494156065\ldots$ y su cuadrado supera $2(0{,}053)^3$. Esto prueba $W\ge0{,}053 n^{11/15}$ eventualmente sin depender del redondeo de la línea 110. Para cada $\varepsilon>0$ se elige primero $\delta$ fijo con $(2+2\delta)/3>1-2/(3e)-\varepsilon$ y luego $n$ grande para absorber el coeficiente positivo. En el extremo $z=1/e$ la integral es cero.

El recuento triangular por sí solo ya da una potencia $1/2$ para $W$ porque $\mu\le W$. Más importante, [B-218, §7, (17)](../../packets/incidencias_altas/informe.md) con $u=1/e$ da para la familia inferior completa una cota de orden $n^{(3-3/e)/2}/\sqrt{\log n}$. Se aplica a las mismas clases por monotonía de $W$ al añadir primos. Su exponente es estrictamente mayor. Revisé el alcance y la deducción de (17) desde (1), (8) y (19) de esa nota, con el [dictamen previo, §7](../lectura_incidencias/informe.md). Ninguna de las dos cotas supera la escala $n/\log n$ de la capacidad adicional posible en (1). No se obtiene así una cota positiva de huecos en el corte crítico con todos los primos.

## 5. Contraste del orquestador, §3 · Centros y modelos

**Centro común, favorable.** Para todas las clases por $x_0$, fuera de ese punto cada acierto corresponde a un divisor primo de $|y-x_0|$ y hay a lo sumo dos. Una pareja distinta con $pq>n$ únicamente tiene el centro. Con $\mathcal P$ la lista completa y $n$ grande, la igualdad exacta es
$$
 W=|\mathcal P|-1+
 \sum_{\substack{p<q,\ p,q\in\mathcal P\\pq\le n}}
 \left(\left\lfloor\frac{x_0-1}{pq}\right\rfloor+
       \left\lfloor\frac{n-x_0}{pq}\right\rfloor\right).
$$
La suma es también $h-1$. Sustituir cada sumando por $n/(pq)$ cuesta $O(n/\log n)$ en total por la misma estimación que en (3). No hay dos primos mayores que la raíz en esa suma. Los pares inferiores aportan $L(1/2)$ en el límite y los cruzados $S_{1/e}(1/2)$. Por tanto $W/n,V/n\to0{,}086287253924\ldots$ uniformemente incluso en los extremos. Se evita el valor erróneo de Dickman de la línea 120.

**Modelo abstracto, favorable con una precisión.** Dadas longitudes enteras $\ell_p=|C_p|$ se pueden repartir intervalos consecutivos sobre un círculo de $n$ puntos. Cada tramo es un conjunto porque $\ell_p\le n$. El resultado tiene $W=(\sum\ell_p-n)_+$ y $V=(n-\sum\ell_p)_+$. Ambos son $o(n)$ en el corte crítico. La partición exacta requiere $\sum\ell_p=n$. Si las longitudes son elegibles entre los dos tamaños permitidos, el presupuesto de [B-220, nota, (1) y (4)](../../packets/todas_bandas/nota.md) permite ajustar esa igualdad para $n$ grande. La suma de los pisos es $n-(1-\gamma+o(1))n/\log n$ con $\gamma$ de Euler, y hay $(1+o(1))n/\log n$ primos con opción larga. Se incrementa en uno la cantidad entera precisa de clases. Esto aclara también por qué el error de (1) puede ser cero. Los conjuntos arbitrarios no satisfacen en general el recuento de clases módulo $pq$.

**Una escala.** Para $p$ entre $P$ y $CP$ con $C>1$ fijo y $P\ge n^\theta$ hay masa $O_C(1/\log n)$ por $\pi(CP)\ll CP/\log P$. Por ello el método que solo suma las parejas de ese centro recupera a lo sumo $O_C(n/\log^2 n)$ incidencias, usando $|C_p\cap C_r|\le 2n/(pr)$ cuando $p,r\le\sqrt n$. La densidad y la anchura de la franja importan. La constante $1/\log P$ no es universal, pues la banda completa tiene masa $\sim\log C/\log P$ por el teorema de los números primos, y una selección muy pequeña puede aportar mucho menos. La afirmación para todo centro individual contradice el caso del centro ancho, que sí puede dar orden lineal.

**Selección coprima, favorable a la objeción.** Si las parejas escogidas en centros distintos usan módulos coprimos, los conjuntos de primos *usados* son disjuntos entre centros. Para sus masas $s_t$ se cumple $\sum_t s_t=O(1)$ y el peso de las parejas escogidas es a lo sumo $\sum_t s_t^2/2\le(\max_t s_t)\sum_t s_t/2$. Es $o(1)$ cuando todos son estrechos. Esto descarta conservar una fracción fija de una masa **separada de cero**. Si la masa inicial también tiende a cero hay que examinar la fracción por separado. Dos productos distintos de primos inferiores, aun compartiendo un primo, ya tienen mínimo común múltiplo mayor que $n$. El salto a coprimalidad ni siquiera mejora ese límite de un punto de intersección.

* Con $n=32768$, $\delta=1/20$ y todas las clases por $1$, los centros $1+47\cdot53$ y $1+59\cdot61$ tienen respectivamente esas dos etiquetas inferiores. Los módulos son coprimos y las progresiones tras quitar sus centros **se cortan en $1$**.
* La selección universal de la línea 154 puede fallar en fracción. Elija dos primos distintos $p,q\in(n^{1/e},n^{0{,}37}]$, todas las clases por $1$ y $k=\lfloor\log^2 n\rfloor$ centros $1+jpq$, $1\le j\le k$. Están en $I$ para $n$ grande y $j<n^{1/e}$. Sus únicas etiquetas son $p,q$ para una banda que los contenga. Solo se puede conservar la pareja en un centro. La fracción del peso de parejas es a lo sumo $1/k$. En el ejemplo finito anterior, $p=47,q=53$, los trece centros con $1\le j\le13$ suman 169 posiciones fuera de sus centros con repeticiones, y su unión tiene 14.

## 6. Aportación separada del revisor · Cuántos centros harían falta

Esta parte requiere revisión propia. Retiro la condición de coprimalidad entre centros y permito elegir el conjunto de primos de cada centro después de ver las clases. El argumento de etiquetas compartidas tiene antecedentes en [B-61, §3](../../packets/colineales/informe.md) para centros racionales y en [B-218, (1)](../../packets/incidencias_altas/informe.md) para recortes de grado. Doy la desigualdad ponderada que uso y su prueba completa.

Sea $1/3<\theta<1/2$ fijo y $A\subseteq(n^\theta,\sqrt n]\cap\mathbb P$. En $k\ge1$ posiciones **distintas** $x_t$ elijamos cualesquiera $P_t\subseteq\{p\in A:x_t\in C_p\}$. Se admiten conjuntos vacíos. Definamos
$$
 s_t=\sum_{p\in P_t}p^{-1},\quad M=\max_t s_t,\quad
 S=\sum_{p\in A}p^{-1},\quad B=\sum_{p\in A}p^{-2}.
$$
Entonces
$$
 \boxed{\quad\sum_{t=1}^k s_t^2\le 2SM+2Bk.\quad} \tag{5}
$$
Para cualquier subfamilia de $j$ centros, sea $r_p$ el número de veces que se usa $p$ en ella. Dos centros comparten a lo sumo dos primos, pues su producto divide la diferencia de las posiciones y tres ya excederían $n$. De aquí
$$
 \sum_p(r_p-1)_+^2\le\sum_p r_p(r_p-1)\le 2j(j-1).
$$
Cobrar el primer uso por separado y aplicar Cauchy a los demás da $\sum_{t\ {\rm en\ la\ subfamilia}}s_t\le S+j\sqrt{2B}$. Sea $b=\sqrt{2B}$. Aplicándolo precisamente a los centros con $s_t>b$ resulta $\sum_t(s_t-b)_+\le S$. La desigualdad puntual $s_t^2\le b^2+2M(s_t-b)_+$ prueba (5).

Se tiene $S=O(1)$ por Mertens y $B\ll_\theta n^{-\theta}/\log n$ sumando $\pi(2P)/P^2$ en las franjas diádicas que empiezan en $n^\theta$. Si $M=o(1)$, una suma de cuadrados separada de cero exige $k\gg n^\theta\log n$. En particular $O(\log^2 n)$ centros estrechos son insuficientes incluso **antes** de exigir coprimalidad. Además $W=o(n)$ implica $M=o(1)$ uniformemente hasta la raíz. En efecto el argumento de (2), reteniendo un error aditivo por pareja, da
$$
 2h/n\ge s_t^2-B-4\binom{|P_t|}2/n,\qquad
 |P_t|\le\pi(\sqrt n)\ll\sqrt n/\log n.
$$
Esta última afirmación en el extremo $\delta=0$ solo asegura un error absoluto.

**Incidencias que realmente se pueden recuperar.** Sea $\mathcal F=\bigcup_t\binom{P_t}2$ sin repetir parejas y $N=\sum_{\{p,r\}\in\mathcal F}|C_p\cap C_r|$. Este número domina la cantidad de posiciones distintas que cualquier suma de las progresiones propuestas puede acreditar. Para $M=o(1)$ y $\theta\le\beta<1/2$ fijo, si $k\le n^{\beta+o(1)}$, se tiene
$$
 \limsup\frac Nn\ \le\
 \frac{\log^2(1/(2\theta))-\log^2(1/(2\beta))}{2}. \tag{6}
$$
En efecto, fijemos $\beta<v<1/2$. Las incidencias de parejas con algún primo $\le n^v$ se acotan por **todas** las parejas inferiores menos las que tienen ambos primos en $(n^v,\sqrt n]$. El resto chino y Mertens dan la derecha de (6) con $v$ en vez de $\beta$, más $o(1)$, tras dividir por $n$. Para las demás parejas apliquemos (5) a $P'_t=P_t\cap(n^v,\sqrt n]$ y a la correspondiente restricción de $A$. Con $s'_t$ sus masas, $\sum_t(s'_t)^2=O(M+kn^{-v}/\log n)=o(1)$. Como $|C_p\cap C_r|\le 2n/(pr)$, esta parte aporta a lo sumo $n\sum_t(s'_t)^2=o(n)$. Ahora hacemos $v\downarrow\beta$.

En particular, recuperar una masa lineal de posiciones por este mecanismo resulta imposible con $k\le n^{\theta+o(1)}$ y $M=o(1)$. La conclusión se refiere solo a las progresiones de parejas elegidas por los centros. No acota $W$ por arriba ni muestra cómo elegir una familia mayor con poca superposición.

## 7. Ensayo siguiente · Repartir los cruces en las filas de parejas

Propongo un objetivo comprobable tras el obstáculo de §6. Fijemos las franjas de exponentes $A=(0{,}368,0{,}4]$, $U'=(0{,}51,0{,}59]$ y escribamos $d=D_A$, $e_x=D_{U'}(x)$. Para cada pareja inferior $p<r$ de $A$ sea
$$
 L_{pr}=|C_p\cap C_r|,\qquad
 Z_{pr}=\sum_{x\in C_p\cap C_r}\frac{2e_x}{d(x)-1},\qquad
 E=\sum_{p<r}(Z_{pr}-3L_{pr})_+ .
$$
En cada sitio con $d\ge2$ el peso se reparte entre $\binom d2$ parejas. Por tanto
$$
 \sum_x d(x)e_x=\sum_{d(x)=1}e_x+\sum_{p<r}Z_{pr}
 \le W+3\sum_{p<r}L_{pr}+E. \tag{7}
$$
Todos los productos cruzados son $\le n^{0{,}99}$. Para $s=\log(25/23)$ y $t=\log(59/51)$, el primer miembro de (7) vale $(st+o(1))n$ y $\sum L_{pr}=(s^2/2+o(1))n$. Se tiene $st-3s^2/2>0$ porque $59^2\,23^3>51^2\,25^3$.

**Pregunta abierta.** ¿Se puede probar $\limsup E/n<st-3s^2/2$ uniformemente en todas las clases de esas franjas? El término positivo se toma **después** de sumar en toda la progresión de paso $pr$. El primer ensayo sería agrupar por los índices de llegada de $q\in U'$ en esas progresiones. Cada $q$ acierta a lo sumo en un término por $prq>n$ y ha de usar el mismo residuo en todas las filas. El tope propuesto daría pérdida lineal en bandas fijas interiores y mejoraría $1/e$ por (1).

El tope individual $Z_{pr}\le3L_{pr}$ es falso incluso para tamaños arbitrariamente grandes. Pónganse las clases de $A$ por $1$ y todas las de $U'$ por $y=1+pr$ para una pareja de $A$. Entonces $d(y)=2$, $Z_{pr}\ge2|U'|$ y $L_{pr}\le n^{0{,}264}+1$, mientras $|U'|\gg n^{0{,}59}/\log n$. Para $n=32768$, $p=47,r=53$, el control obtiene $Z_{pr}\ge86>42=3L_{pr}$. Una sola fila así no refuta el tope agregado. El paso pendiente consiste en controlar cuántas filas pueden cargar estos excesos simultáneamente.

**Ensayo finito del agregado.** Para un perfil inferior fijo y $\mathcal B\subseteq\binom A2$, asigne a $x$ el peso $g_\mathcal B(x)=2\#\{\{p,r\}\in\mathcal B:x\in C_p\cap C_r\}/(d(x)-1)$ si $d(x)\ge2$, y cero en los demás puntos. Entonces
$$
 \max_{\text{clases altas}}E
 =\max_{\mathcal B}\left(
   \sum_{q\in U'}\max_{a\bmod q}
    \sum_{\substack{x\in I\\x\equiv a\bmod q}}g_\mathcal B(x)
   -3\sum_{\{p,r\}\in\mathcal B} L_{pr}\right).
$$
En efecto la suma de partes positivas es el máximo de la suma sobre un subconjunto. Se pueden intercambiar los dos máximos finitos y después elegir las clases altas una por primo, como en el principio de optimización de [B-196](../../packets/choque_entre_bandas/alcance.md).

Para $n=32768$, $A$ tiene cuatro primos y $U'$ tiene 43. El control agota los 64 subconjuntos de parejas, maximiza sobre todas las clases altas y comprueba la asignación testigo. Con las clases inferiores por $1$ el máximo es 56 y con todos los residuos inferiores cero es 59. Se verifica $56<n(st-3s^2/2)<59$. La diferencia de perfiles en el mismo tamaño advierte del redondeo en las filas. El límite superior pedido sigue abierto.

## 8. Fuentes, comprobaciones y límites

**Base.** Reserva de revisión `5cf9e19a4bfcca0db3f532a95992e04090904d82`, copia `2f1f96dc68d119fce72cd499fdafb0eedcffde4e`, versiones **84/13/146**. Al inicio la copia estaba limpia y sin remoto. La diferencia de la reserva a la copia es el registro del encargo. Leí las instrucciones de entrada, [estado](../../../docs/STATE.md), [obstáculo](../../../docs/research/bottleneck-brief.md), ficha, asignaciones y relevos pertinentes del [catálogo](../../../docs/research/priority-state.json), diario e intentos. Al cotejar `main` en `df4a7712b87a645002536b537fe452b146cc3656`, versiones **85/13/150**, seguían idénticos la ficha, la reserva, el relevo de productor y las fuentes matemáticas examinadas para B-238.

El informe original procede del turno de Claude Code que figura en [registro.json](../../packets/opus_superior/registro.json). El registro menciona varias versiones de Opus. La huella de entrada coincide con la de la salida agotada. El contraste y `verificar.py` pertenecen al orquestador. Comprobé los nueve ficheros de [informe.sha256](../../packets/opus_superior/informe.sha256) y las seis evidencias del relevo de productor. Los nueve ficheros del manifiesto se mantienen desde su base `59455226e9e005e89328e47fad294c603346567f`. Las huellas de esta lectura son las siguientes.

| Ruta en `research/packets/opus_superior/` | SHA-256 |
|---|---|
| `informe.md` | `1b83891d94491c5de93fe4aa82190e6958891ce11c3d958b8ffda557d5cbc404` |
| `contraste.md` | `dc856dfa3679a2df301f6d000f9551808da4daabf5db1c405ab02afcce71af07` |
| `verificar.py` | `e2cd4220a1f6cbd0a6bc9deae458d1c506a635e43081e756f6ed643b5ac8301f` |
| `informe.sha256` | `424efa626034b5c8490c050f4ac8a5f09aae5d80075194245107cd6095a94382` |
| `registro.json` | `f7ea449b0bfd659bec27fe5354622ff75cd54a34422a01e70efc4bb36b2f243c` |
| `limite_salida.json` | `9e17edc1760ae31ce31c2367639e72831924bafd817ee64929bab3637ae462e0` |
| `gate0_receipt.json` | `72a17d0b6d009a126b91886f0dd1bef24877644c346b40dba7e3aac9dfbc558f` |

Leí los cinco alcances de la ficha y las pruebas de los pasos utilizados en esta revisión. [B-196](../../packets/choque_entre_bandas/alcance.md) y [B-208](../../packets/una_opcion/alcance.md) trabajan bajo la raíz. [B-220](../../packets/todas_bandas/alcance.md) y [B-222](../../packets/paresfinales/alcance.md) imponen $V=o(n/\log n)$ para sus cuotas. [B-228](../../packets/brecha_entera/alcance.md) separa los exponentes entero y fraccionario en otra escala. Ningún dictamen previo transfiere automáticamente pérdida lineal al problema de esta ficha. La lectura de antecedentes externos al paquete se limitó a su alcance y secciones pertinentes.

Para las fuentes auxiliares, esta orden de Bash desde la raíz da `d892c66bd5a717e79e4a30300662fc3a880c5f42a68b5d946adde9fd9da1c89f`.

```sh
sha256sum RowMass.lean \
  research/packets/choque_entre_bandas/{informe.md,verificar.py} \
  research/packets/todas_bandas/nota.md research/packets/paresfinales/verificar.py \
  research/packets/incidencias_altas/{informe.md,alcance.md} \
  research/reviews/lectura_incidencias/informe.md research/packets/colineales/informe.md \
  concentracion/ronda6/{r6_tres_altos.md,r6_tres_altos.py,r6_cuadros.md} \
  concentracion/ronda7/tresaltos.md | LC_ALL=C sort -k2 | sha256sum
```

### Dos cálculos de intervalos

El programa del orquestador usa extremos alternados para $1/e$, la serie de $\operatorname{atanh}$ y la de $\operatorname{Li}_2$. La cola en valor absoluto de la primera serie de logaritmos está acotada tras $m$ términos por $2|z|^{2m+1}/((2m+1)(1-z^2))$ para $z=(x-1)/(x+1)$. La del dilogaritmo en $0<x\le1/2$ es a lo sumo $x^{m+1}/((m+1)^2(1-x))$. Los signos de las derivadas se certifican con extremos opuestos y la monotonía de los dos factores acota el producto. Las operaciones que reciben estos datos usan racionales. Reproduje la salida de huella `1ed5bd3acabd8fc8cc9e18cb80df64eff7af3f3a25ca96b0d94a004a6e01d198` y el descarte de `0.020513500000`.

Mi [control independiente](control.py), SHA-256 `8b32d69591bb927eb4eb470c1f451d17037d8512dc28fbc5281ec8d70046a8eb`, acota $e$ con su serie positiva y luego invierte. Para los logaritmos usa $-\log(1-t)=\sum_{j\ge1}t^j/j$ con $t=1-\min(x,1/x)$, corrige el signo y acota la cola geométricamente. Localiza los máximos con 55 bisecciones desde $[0{,}4,0{,}46]$.

En (3) hago $y=1-2t$. La primitiva necesaria es $G_1(y)$, donde
$$
 G_r(y)=\int_0^y\frac{\log(1+rv)}{1-v}\,dv
 =\sum_{j\ge1}\left(\sum_{i=1}^j(-1)^{i+1}\frac{r^i}{i}\right)\frac{y^{j+1}}{j+1}.
$$
Para $0<r\le1$ cada paréntesis pertenece a $(0,1]$. Con $0\le y<1$ el resto después de $m$ términos queda entre cero y $y^{m+2}/((m+2)(1-y))$. Uso $m=40$. Para la región de ronda 6 se sustituye $y=1-0{,}36/(z-b)$ y $r=(z-b)/b$ con $b=0{,}5005$, $z=0{,}999$.

### Ejecuciones

Usé Python 3.12.14 en la raíz de la copia. Para cada `PROGRAMA` de la tabla ejecuté `python3 -B PROGRAMA` y `python3 -B PROGRAMA --self-test`. Repetí ambas órdenes con `-B -O`. En las cuatro filas se obtuvo `CONTROL_OK` y código 0 en positivo, `VIOLATION:` y código 10 en el ensayo alterado. Las salidas coincidieron entre los modos normal y optimizado.

| Programa | Comprobación o fallo inducido |
|---|---|
| `research/packets/choque_entre_bandas/verificar.py` | 1156 perfiles. Factores omitidos en el cambio de variable para 7 y 11. |
| `research/packets/paresfinales/verificar.py` | Barridos de 80364 y 32242 intervalos. Falla la suma en fase. |
| `research/packets/opus_superior/verificar.py` | Siete constantes y rechazo del máximo original. |
| `research/reviews/lectura_superior/control.py` | `CONTROL_OK B-238 intervalos, fronteras, 5005 asignaciones, 65535 subfamilias`. El mutante produce `VIOLATION: diagonal local x=48 calculado 1/2209 real 0`. |

La prueba entera incluye $n=49$ con un primo en la raíz, $n=77$ con $7\cdot11=n$ y las 5005 elecciones de $5,7,11,13$ con los demás primos admitidos por $1$. Para $n=32768$ los tamaños de las clases todas cortas y todas largas suman 30055 y 33553. Al centrar en $1$ o $n$ resulta $(h,W,V)=(1958,5454,4669)$ y en $n/2$ resulta $(1133,4629,6213)$. Se prueban las subfamilias no vacías de 16 centros para (5) y el recorte finito de (6). El mutante omite la resta de la diagonal en un centro con una sola etiqueta. También ejecuté `python3 concentracion/ronda6/r6_tres_altos.py` en modo normal. Su cifra `0.0002172070468690613` concuerda con el intervalo racional independiente.

El manifiesto pasó `sha256sum --check research/packets/opus_superior/informe.sha256`. Ejecuté `git diff --check` sin diagnósticos y comprobé por separado los dos ficheros nuevos, aún sin añadir al índice. `python3 tools/check_public.py` informó de 2443 archivos, 482 módulos, 256 lemas y objetivos, 117 investigaciones y 8 reservas con control local correcto.

Los ensayos finitos no demuestran las afirmaciones universales. No ejecuté Lean, ni edité las fuentes revisadas, ni decidí un cambio de estado.
