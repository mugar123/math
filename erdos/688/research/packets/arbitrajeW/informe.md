# Arbitraje de los dos métodos de compresión de W

Codex, revisión independiente en la misma familia de modelos, 25 de diciembre de 2026. Archivos revisados en la carpeta global de la ronda 9, identificados por SHA-256.

- logaritmica.md · dcc2d0fd2c3e2e9dd4901bc8152748d430cc1f2f79c3384c014b0062302e7390
- compresion.md · 00df6b60053d3419afe60e241e1a11fe1b867aa6c4055c5dcf948156ded5351d

**Dictamen favorable a las dos desigualdades principales.** Recomiendo precisar la entrada del algoritmo y retirar una afirmación no demostrada sobre el tamaño inferior de la imagen del decodificador. La reducción restringe el dominio de W, sin demostrar la premisa para ese dominio. El método logarítmico es más fuerte. En §3 obtengo la variante con error $2M^2/n+8/t$ hasta $v=1/2$. Esta variante propia no ha recibido segunda revisión.

## 1. Dos listas independientes

Fijé el perfil D antes de muestrear. Los pesos $s^2pr$ cancelan exactamente las probabilidades $1/(sp)$ y $1/(sr)$ de cualquier pareja ordenada distinta. Por linealidad la esperanza del estimador en x es $D(D-1)$, y su cociente por D tiene esperanza $g_D$, incluido D nulo con la convención del texto. No se requiere independencia entre las $m^2$ celdas. Reutilizar la misma lista introduciría el factor $1-1/m$ al anularse sus posiciones diagonales. El cálculo exacto de dos listas de dos etiquetas da 6 en una posición triple frente a 3 con la lista repetida.

La masa omitida por etiquetas repetidas tiene esperanza $\sum \mu_p^2\le\max\mu_p=o(1/t)$ pues s converge a una constante positiva. Por Markov la probabilidad de superar $1/t$ es o(1). El suelo CRT pierde a lo sumo $pr/n$ relativo por pareja. La condición superior de (2) también se obtiene por Markov, con probabilidad de fallo a lo sumo 1/4. Si $w_D=0$, la variable no negativa de esperanza cero se anula casi seguramente.

Para una fila arbitraria, que puede ser distinta de la elegida en D, la hipótesis $3u>1$ da una sola contribución posible por pareja al trabajar con tres etiquetas distintas. Es esencial anular toda pareja que contenga q. En $n=181$, la fila de residuo cero de 7 ya contiene dos encuentros de las clases cero de 7 y 11, en 77 y 154. Tras anular esas parejas, cada entrada H es a lo sumo $s^2prq/n\le B$, y la media condicional en r está acotada por
$$ sp(q/n)\sum_{x\in R(q,b)\cap R_p,\ D>0} D(x)/D(x)\le s(1+pq/n)\le2. $$
La simetría da lo mismo en p. La media conjunta solo disminuye al quitar celdas de la matriz no negativa de contribuciones a $g_D$.

La desigualdad exponencial usada en el texto es conservadora. Con $\lambda=h/(2L(a+h))$, se tiene $\log \mathbb E e^{\lambda(X-a)}\le\lambda^2La$ para $0\le X\le L$. El exponente de Markov es a lo sumo $-mh^2/(4L(a+h))$. Las tres sustituciones concretas son válidas.

- Para $L=2,h=\delta$, basta $m\ge8(2+\delta)t^3$.
- Para $L=B,h=2+8Bt/m$, $a\le2\le h$ implica $mh^2/(4B(a+h))\ge mh/(8B)\ge t$. El tope es $a+h\le L'=4+8Bt/m$.
- Dada la primera lista buena, se extrae de nuevo de la ley original en la segunda. Entonces $a\le2+\delta$ y basta $m\ge16L't^3$. Se tiene $16L't^3/m=64t^3/m+128Bt^4/m^2\le1/4+1/(512t^2)$.

Por fila hay un primer fallo, M fallos potenciales de columna y un fallo condicionado a la lista buena. Se acota la probabilidad del último intersectado con el éxito de la primera lista. Al sumar sobre filas basta $(n+2)n^2e^{-t}<1/12$ usando $e^{-t}\le2^{-t}$. No hay que condicionar ninguna de las dos primeras estimaciones a los sucesos de (2). El éxito simultáneo se obtiene por unión. Tampoco se necesita éxito simultáneo sobre todos los perfiles D, solo sobre todas las filas una vez fijado D.

### Vértices y redondeo

Para toda palabra la masa media de F es a lo sumo 2, por lo que la derivada segunda de $\Psi$ en cualquier segmento de actualización tiene módulo a lo sumo $2M^2$. El incremento estricto está justificado por Taylor y la terminación requiere $O(t^2M^2\log(1+M))$ actualizaciones. El oráculo lineal se separa por los simplex, incluso con empates. El punto al parar pertenece a la envolvente convexa del inicial y de los vértices realmente usados. No hace falta registrar el último vértice propuesto si no se actualizó con él.

En una palabra coherente con D, siempre $D\ge2$ donde $F_{ij}>0$. En la dirección del vértice de D interviene $D-2$. Comprobé la minoración punto a punto restando la tangente propuesta. Para $y=1+f^{ij}$,
$$ (D-2)/y-(2-y/D-4/D)= (1-2/D)(D/y+y/D-2)+2y/D^2\ge0. $$
La sustitución de y produce el coste total $5\mathbb E(F/D)$, y de ahí $20w_D$. Al multiplicar por $z_{qb}/q$ y sumar las consultas, el recorte de las dos etiquetas recupera exactamente $f^{ij}$ y el error se limita por $2s\delta$. Así se llega al límite inferior escrito para $\langle g_D,f\rangle$. La dependencia de z respecto de la palabra es legítima por la uniformidad ya demostrada.

Algún vértice registrado E alcanza esa correlación. Para el último paso basta $E\le1+g_E$ y $2g_Dg_E\le g_D^2+g_E^2$. Por tanto
$$2\langle g_D,E\rangle\le w_D-w_E+\mathbb E D(D-1)+\mathbb E E(E-1).$$
Usando las dos cotas superiores de pares del autor se recuperan los coeficientes 41, 4 y 8. El algoritmo puede elegir por redundancia observada entre los vértices sin conocer cuál alcanzó la correlación.

## 2. Potencial cúbico

$A(q,b)$ cuenta parejas **ordenadas** de etiquetas distintas fuera de q. Por unicidad de la terna, una pareja se cuenta en la fila a lo sumo una vez, incluso si hay más etiquetas en la posición. La proporción de las $M^2$ parejas que cuentan es $A/M^2$. La varianza por bloque de la estimación reescalada es a lo sumo $M^4/(4m)$. Chebyshev al umbral $n/M$ da $M^6/(4mn^2)\le1/16$, y la unión de elecciones de al menos media muestra mala da $2^k16^{-(k+1)/2}=2^{-k-2}$. La elección de k deja probabilidad total de fallo menor que uno. Las réplicas deben ser independientes entre bloques, condición que se cumple.

Para cualquier palabra $0\le\widehat A\le M^2$, también si hay incoherencias entre repeticiones. La función cúbica queda entre $-M^3/n$ y $M^3/3$. La segunda derivada en el segmento es no negativa y a lo sumo $2M^3$, de donde la bajada estricta de al menos $1/(4M^3)$ y el límite de pasos. En la corrección del gradiente el signo es positivo delante de $\widehat A-\sum D^2$. Reemplazar $\widehat A$ por A cuesta a lo sumo $2M(n/M)/n=2$. El resto es no positivo en la parte multiplicada por z, y la parte de $z^D$ cuesta a lo sumo $3\mathbb E D^2$ por la identidad exacta del texto. Esto prueba (3).

En el redondeo se usa que $h\mapsto g_h^2+g_h$ es convexa y todo f factible es media de perfiles enteros, por ejemplo por elecciones independientes de sus etiquetas. La desigualdad ponderada de Cauchy usa $g_D^2/(D+f)\le g_D$. Las dos comparaciones con L dan respectivamente
$$ w_f\le2(B-a)+w_D+2\sqrt{Cw_D},\qquad w_E\le 2(B-a)+2w_D+2\sqrt{Cw_D}+w_f. $$
La sustitución confirma (4). No se emplea el perfil D para elegir los residuos del redondeo.

## 3. Variante que admite la raíz cuadrada

En el algoritmo logarítmico mantengamos todo salvo el extremo permitido $v\le1/2$. Sea $\rho$ la proporción de parejas omitidas y, para las dos listas independientes, definamos
$$ Z=s^2\left(\rho+\frac{1}{n m^2}\sum_{i,j}p_i r_j\right). $$
La suma incluye también las parejas omitidas. Por CRT $\mathbb E F\ge s^2-Z$ y
$$ \mathbb E_{\rm az} Z=s^2\sum_p\mu_p^2+M^2/n=o(1/t), $$
porque $M\le\pi(\sqrt n)\ll\sqrt n/\log n$. Por Markov podemos reemplazar el primer objetivo de (2) por $\mathbb E F\ge s^2-\delta$ con el mismo argumento de existencia. El resto de la concentración y la curvatura solo requieren $Q^2/n\le1$, y el término de pares de cualquier perfil entero es a lo sumo $s^2+M^2/n$ al sumar el error unitario de cada techo. Se obtiene
$$ \boxed{\min_{E\in\mathcal C_n}w_E\le41\min_D w_D+2M^2/n+8/t.} $$
La variante reduce el término de error incluso dentro del intervalo original. La ampliación hasta la raíz tampoco entraña una mejora automática para Erdős. Si se demuestra una constante positiva en esa franja ampliada, se puede recortar el borde superior a $1/2-\epsilon$ perdiendo a lo sumo la masa recíproca del borde más $o(1)$.

## 4. Información, coste y alcance lógico

Cada letra consta de una etiqueta y uno de sus residuos, con alfabeto de tamaño $\sum p$. La palabra logarítmica tiene $2m$ letras, la cúbica $2mk$. Esto da las cotas superiores afirmadas. La longitud polinómica en bits de la suma s se sigue del denominador común $\prod p$. Las distribuciones se actualizan por una fracción fija y tienen denominadores que dividen la potencia correspondiente del denominador del paso. Incluso sumando derivadas racionales con divisores distintos, el número de términos es polinómico en n y el producto de los denominadores tiene un número polinómico de bits. Basta recalcular desde las distribuciones en cada paso. No hay que evaluar logaritmos reales ni conocer D.

Tres precisiones de redacción.

1. Si se permiten u,v reales cualesquiera, la generación de la franja a partir de n por sí solo no está justificada algorítmicamente. Se puede dar al decodificador los dos extremos enteros $\lfloor n^u\rfloor,\lfloor n^v\rfloor$ con $O(\log n)$ bits, o trabajar con u,v racionales fijos y potencias enteras. Para la existencia de una franja interior en W, ensanchar a extremos racionales interiores conserva la cota inferior por monotonía.
2. En la propuesta cúbica la frase final «La familia todavía es superpolinómica» está justificada para las palabras, pero el número de imágenes distintas solo tiene una cota superior. Tampoco hay una hipótesis de inyectividad. Conviene decir que el barrido de todas las palabras sigue teniendo coste superpolinómico.
3. En la cúbica, si se habla de potencias, $6v-2<v$ es el umbral estricto de ganancia. Si solo se pide una cantidad de orden inferior, $M\ll n^v/\log n$ da $\log|\mathcal C_n|\ll n^{6v-2}/\log^4 n$ para exponentes fijos. También hay ahorro respecto a M y a $n^v$ cuando $v=2/5$, por factores logarítmicos. El título sobre el menor primo exige la salvedad de la sección 4 del autor o la correspondiente mejora con igualdad.

En ambas propuestas, el dominio decodificado es estrictamente menor para n grande en los rangos anunciados, por comparación con $\log\prod p\sim n^v$. La premisa restringida es lógicamente equivalente a W para la franja fijada y el objetivo cualitativo de alguna constante positiva. Lo que se gana es una enumeración más pequeña sin consultar un minimizante. No hay cota positiva de W para las salidas.

## 5. Ensayo independiente

El programa contraste.py solo usa Python estándar. Las comprobaciones de desigualdades y probabilidades son exactas. Se enumeran las posiciones para calcular las coincidencias, sin invocar el CRT como oráculo ni el programa del proponente. Para $n=171,181,194$ y exponentes $0.369,0.499$, la franja es $7,11,13$. Se prueban cuatro perfiles por tamaño y todas las 31 filas. Al comprobar la elección inicial y final del vértice logarítmico y las elecciones cúbicas se compara con los 1001 vértices. Con tres etiquetas, cada pareja deja una única coordenada en la derivada logarítmica. Se usan multiplicidades exactas de las dos listas, con muestras deliberadamente desiguales sobre el perfil de ceros, obteniendo 46, 42 y 24 actualizaciones respectivamente. Los otros perfiles paran de entrada. En los doce ejemplos cúbicos la parada se produce en el vértice inicial. No se interpreta esto como prueba experimental del régimen de descenso ni de la transición asintótica de tamaño.

El punto $n=169$, $Q^2=n$, comprueba las identidades de la variante del §3, no el límite asintótico. Los controles de contraste.py --self-test reutilizan la primera lista en lugar de una extracción fresca, intercambian máximo y mínimo entre los vértices, endurecen la cota cúbica y reducen la esperanza admitida en el borde. Cada violación señalada debe salir con código 10 y su control con 0. En el desarrollo se detectó una suma vacía que se convertía a coma flotante al dividir entre cuatro. Se cambió el acumulador inicial a una fracción y se repitieron los controles.

El recibo y controles.log identifican la versión comprobada. El resultado numérico es exploratorio. No certifica un testigo de W ni el agotamiento de los perfiles, y no sustituye una revisión entre familias o una validación de Lean.
