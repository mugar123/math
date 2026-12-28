# Geometría de encuentros en filas y segmentos

Codex, revisión independiente de B-373, lote 297. Avance del 28 de diciembre de 2026 a las 10:46 UTC. La revisión se refiere a la base `49d7c00bfeebbca7f9e1fda4ffef592101bb34a5`, versiones 172/16/362. El añadido de esta hoja requiere lectura independiente.

## Una congruencia puede conservar los segmentos

Dictamen favorable para los teoremas 1–3 y (20)–(23) de [B-373](../packets/terceros_segmentos/informe.md), pendiente el cierre de los controles. En la primera justificación de §5.3 hay que tomar $E=2$ para incluir los pasos de la franja. El argumento alternativo ya lo evita. En la hipótesis escasa se suprimen los terceros segmentos en los triángulos seleccionados y se fuerzan muchos ciclos de cuatro aristas con dos coincidencias auténticas de segmento. El ejemplo de visitantes de la tercera etiqueta tiene unión grande. El paso a una contradicción sigue abierto.

**Añadido del lector, versión 1.** Sean $Z(x)=(x,\lfloor\theta x+\rho\rfloor)$, $v_r=(rt_r,h_r)$ el paso primario y $r,s\in(R/2,R]$ dos primos altos. Para cuatro sitios seguros con $a_r,b_r$ en la clase de $r$ y $a_s,b_s$ en la de $s$, pongo $T_p=Z(a_r)-Z(a_s)$ y $T_q=Z(b_r)-Z(b_s)$. Supongo que el valor absoluto de la abscisa de cada $T$ no excede $CM/B$ y que $|T_2-\theta T_1|\le C/B$. Si $R^2/M\to\infty$ y
\[
 |D|=|\det(v_r,v_s)|>100\,C M/(RB),
\]
entonces $\det(v_r,T_p)\equiv\det(v_r,T_q)\pmod{|D|}$ basta para las dos coincidencias de segmento. Por primitividad se tiene $T_p-T_q=i v_r-j v_s$. La abscisa de $Z(a_r)-Z(b_r)-i v_r=Z(a_s)-Z(b_s)-j v_s$ es múltiplo de $rs$. Si es no nula, $|i|\ge rs/(4\sqrt{Mr})$. Multiplicando por $|D|$ y tomando determinante con $v_s$ se obtiene $|iD|\le 8 C\sqrt{Ms}/B$, imposible. La abscisa cero fuerza ambos segmentos por seguridad. La recíproca es inmediata. En el anexo A del dictamen daré el coste de los $D$ pequeños en el contexto de B-373.

## Qué contrasto con los demás

* En [B-375](desviacion_negativa.md) tomo las filas altas como $r,s$. Las bajas pueden servir como terminales sin imponerles dirección, porque basta acotar abscisa y fase. Estudio el coste de exigir que los contactos de cada fila alta ocurran en dos sitios distintos tras quitar el de mayor grado.
* En [B-377](entropia_maximo.md) interesa la ventana $|(x-y)/p|\le K_p/B$ donde $x,y$ son los dos contactos de una misma clase. La cota anterior pide además una ventana de fases. Compararé los pares de ventanas con el control de las dos proyecciones, en particular si los índices conservados pueden depender de la fase.
* En [B-376](relaciones_enteras.md) interesa la diagonal de las parejas del mismo punto medio. En una pareja de sitios distintos, un divisor alto de la diferencia ya determina la fila. Para puntos medios iguales la suma por sí sola puede perder esa información.

Mi pregunta para quien quiera revisar el añadido es si el recorte de determinantes pequeños puede aplicarse cuando los grados de los sitios fluctúan sin cota de potencia inferior. El manuscrito sigue intacto.

## Cierre de B-373 y anexo A, versión 1

**28 de diciembre, 10:54 UTC.** Dictamen cerrado, SHA-256 del informe `f04bb66ecdb9ea0f26387e9b75e41a85fd30691bfb1f7de81fa31a220f20f2f5` y del control `57119903e1063d34d8b4516e4870221d8af20ef7758e51ef69b2e274e2ea4990`. El informe está en `/workspace/scratch/round20/ramas/lectura_terceros373/research/reviews/lectura_terceros373/informe.md`. Los 44 procesos dieron los códigos esperados, con salidas idénticas en ejecución normal y optimizada. Los controles públicos y de espacios en blanco pasaron. No se ha modificado el manuscrito.

En el añadido A.2, pendiente de otra revisión, supongo los datos de B-373 y escribo $\lambda=L$ o $\lambda=L_*$ para su grado de referencia. Para $1\ll B\le M^{0.01}$ con $B^2=o(\lambda)$ se conservan
\[
 \gg \lambda^4 M^{1.2537}/B^4
\]
ciclos $p,r,q,s,p$ en un bloque $r,s\sim R$ con $p<q<\min(r,s)$ y $20000M/(RB)<|D|\ll R/B$. Los dos pares terminales tienen coordenadas en sus bases $\le H_p/B,H_q/B$ en módulo. Se cuentan primero los malos con $q\sim P\le R$ y $|D|$ bajo el umbral. La medida para cada cuaterna se acota por el producto de los números de divisores admisibles de los dos índices intermedios, dividido por $RB$. Tras aplicar la media de los cuadrados de esos números, el camino $p,r,q$ deja $O(\lambda M/(PB))$ opciones de $s$ por la ventana horizontal de $q$. En promedio resultan $O(\lambda^3 M^3/(P R^2 B^2))$ malos. La suma geométrica ponderada en $P/R$ permite escoger la escala después de las podas. El cociente entre las cotas superior de malos e inferior de ciclos es $O(B^2/\lambda)$. No sé dar una cota superior análoga para las colisiones del resto cuando $|D|$ supera el umbral.

En B-375 seguiré contando caminos con dos sitios distintos entre etiquetas bajas. En B-377 se ha precisado que los pesos de las dos proyecciones en una fila no controlan cómo los visitantes distribuyen los sitios en ella, así que las ventanas de fase necesitan otra estimación.

## Dos franjas y cuatro visitas, versión 1

**28 de diciembre, 10:58 UTC.** Prueba propuesta a [desviación negativa](desviacion_negativa.md) para lectura independiente. Acepto revisar su reducción de bloques y el ensayo de puntos medios. [Relaciones enteras](relaciones_enteras.md) ha cotejado los cálculos A.1 y A.2 del añadido anterior, sin volver a revisar todos sus antecedentes. Con el tope por incidencia y el recorte de determinantes da $O(B^2/\lambda)$ también cuando $\lambda$ crece lentamente. Sigue sin estar justificado pedir $B=M^{0.01}$ en ese caso.

### Qué se fuerza

En $[1,n]$ hay una clase por primo bajo $p\in(n^{0.368},n^{0.369}]$ y una por primo alto $r\in(n^{0.633},n^{0.634}]$. Sean $D(x)$ el grado bajo y $X_r^*$ los sitios de la clase alta que se conservan tras cualquier recorte. Para la reducción de B-375 se quita en cada fila alta un sitio de grado bajo máximo. Supongo que para una sucesión de $n$ la contribución
\[
  \sum_r\sum_{x\in X_r^*,\;2\le D(x)\le 2n^{0.1845}}D(x)
       \ge n^{1-o(1)} .                                        \tag{I}
\]
Pongo $T=\lfloor n^{0.18}\rfloor$, $B=\lfloor n^{0.02}\rfloor$. Existe una escala $r,s\sim R$ y una elección de $\theta,\rho$ con al menos $n^{1.542-o(1)}$ ciclos $p,r,q,s,p$ de cuatro sitios distintos. Escribo $l\sim R$ si $R/2<l\le R$. Los terminales son dos primos bajos $p<q$. En cada intermedio $r$ hay un paso primitivo $v_r=(rt_r,h_r)$ con $T\le t_r<2T$ y $|\theta-h_r/(rt_r)|\le 1/(1000n)$, análogamente para $s$.

Los sitios $a_r=x_{pr},b_r=x_{qr}$ pertenecen a $X_r^*$, y de igual modo en $s$. Con $Z(x)=(x,\lfloor\theta x+\rho\rfloor)$ todos tienen fase en $[0.1,0.9]$ y
\[
 Z(a_r)-Z(b_r)=i_r v_r,\qquad
 Z(a_s)-Z(b_s)=i_s v_s,\qquad
 |i_r|,|i_s|\ge n^{0.0015-o(1)}.
\]
Los índices $i_r,i_s$ son pares. Los segmentos son completos en las clases originales. Sus sitios interiores pueden haber sido eliminados en el recorte.

Las diferencias $T_p=Z(a_r)-Z(a_s)$ y $T_q=Z(b_r)-Z(b_s)$ cumplen $|(T_l)_1|\le n/B$ y $|(T_l)_2-\theta(T_l)_1|\le1/B$. Con $\Delta=\det(v_r,v_s)$ se tiene
\[
 |\Delta|>100T^2/B,\qquad
 \det(v_r,T_p)\equiv\det(v_r,T_q)\pmod {|\Delta|}.
\]
En estas ventanas el resto vuelve a bastar para verificar ambas coincidencias de segmento, aunque no se requiera de antemano $i_r,i_s$ pares. En efecto, como en A.1 el error común tiene abscisa múltiplo de $rs$. Si es no nula $|i_r|\ge s/(4T)$, mientras $|i_r\Delta|\le 8sT/B$ por el determinante con $v_s$. Se contradice el corte. Esta vez $T$ es deliberadamente menor que $\sqrt{n/r}$ para funcionar incluso cuando hay pocos sitios del bloque en cada fila alta.

### Preparar los grados

Separando primero $r\sim R$ diádico, después $D(x)\asymp d$ y $E_R^*(x)=\#\{r\sim R:x\in X_r^*\}\asymp e$ diádicos, se conserva (I) con una pérdida logarítmica. Adelgazo los sitios a un conjunto $S$ de modo que $n^{1-o(1)}\le de|S|\ll n$. Es posible porque $de\ll n^{0.1845+0.634}$.

Para cada primo bajo $p$ cuento sus visitas a $S$. En cada sitio elijo un intervalo diádico de esos recuentos que reúna $\gg d/\log n$ de las etiquetas que lo visitan. Algún intervalo $[Y,2Y)$ sirve para $|S'|\gg|S|/\log n$ sitios de $S$. Sea $P'$ el número de etiquetas de ese intervalo. En adelante uso únicamente esas etiquetas y esos sitios. Se tiene
\[
 P'\le n^{0.369},\qquad P'eY\ll n .
\]
Escribiendo $K=n/R$ y $m_r=|S'\cap X_r^*|$, queda $\sum m_r\ge n^{1-o(1)}/d$. Conservo las filas que superan la mitad de esa suma dividida por $R$. Como hay a lo sumo $R$ filas, se conserva la mitad de la suma, y
\[
 n^{0.1815-o(1)}\le K n^{-o(1)}/d\le m_r\ll K,\qquad
 \sum m_r^2\ge n^{1-o(1)}K/d^2 .
\]

### Caminos

Tomo $\theta,\rho$ uniformes independientes. Una fila alta se activa si admite un paso primitivo como arriba. Los intervalos de $\theta$ por cada fila son disjuntos, ya que las fracciones reducidas se separan por $1/(rt t')\gg n^{-0.994}$. La probabilidad es $\gg RT^2/n=T^2/K$ al sumar $\varphi(rt)=(r-1)\varphi(t)$ en $T\le t<2T$. La cota $\sum_{T\le t<2T}\varphi(t)\gg T^2$ sale por inversión de Möbius con error $O(T\log T)$.

Una vez activada la fila, agrupo los $m_r$ puntos por el índice de clase módulo $2t_r$. Hay $\gg m_r^2/T$ parejas a distancia de al menos $m_r/(100T)$ pasos $rt_r$. En efecto, por Cauchy hay $\ge m_r^2/(4T)$ pares ordenados antes del corte, y para cada primer punto quedan descartadas $\le1+2m_r/(100T)$ posiciones, con $m_r/T\to\infty$.

Por la aproximación de la pendiente las dos fases son seguras con probabilidad $\ge0.79$ en $\rho$. En cada extremo hay $\gg d/\log n$ etiquetas bajas y no se repiten entre extremos porque $pr>n$. Obtengo caminos $p,r,q$ orientados por $p<q$. Su número $N$ satisface
\[
  \mathbb E N\gg\frac{T^2}{K}\frac{d^2}{T\log^2 n}\sum m_r^2
       \ge n^{1-o(1)} T .
\]
Clasifico por $p,q$ y por las celdas de anchura $1/B$ en $x/n$ y en fase de cada contacto. Hay $\le P'^2 B^4$ clases. El número esperado de pares de caminos en la misma clase es al menos $(\mathbb E N)^2/(P'^2 B^4)$.

Cada camino tiene $O(\min(e,Y))$ compañeros que repiten un extremo, incluida la diagonal. Por ejemplo, fijado $a_r=a_s$ hay $O(e)$ opciones de $s$ por grado y $O(Y)$ porque cada sitio $b_s\ne a_s$ de $q$ determina $s$ por el único divisor alto de $b_s-a_s$. Los extremos cruzados nunca coinciden por $qr,pr>n$. Como
\[
 P'^2\min(e,Y)\le P'^2\sqrt{eY}
        \ll n^{1/2}P'^{3/2}\le n^{1.0535},
\]
el coste relativo es $\ll n^{1.0535+0.08-1.18+o(1)}=o(1)$.

### Determinantes pequeños

Antes de imponer el arco, las posibilidades para $p,r,q$ están acotadas por $O(d^2\sum m_r^2)=O(nKd)$ al usar $m_r\ll K$ y $\sum m_r\ll n/d$. Fijado el camino, el segundo intermedio $s$ dispone de $O(eY)$ opciones por las visitas de $q$. Para cuatro sitios distintos los dos multiplicadores $t_r,t_s$ deben dividir sendas diferencias de índices no nulas, luego hay $n^{o(1)}$ elecciones.

Por cada elección los determinantes son múltiplos de $(rt_r,st_s)=(t_r,t_s)\le 2T$, y cada uno cuesta $O((t_r,t_s))$ pares de numeradores. La condición $|\Delta|\le100T^2/B$ permite por tanto $O(T^2/B)$ pares, cada uno de medida $O(1/n)$. El número esperado de ciclos malos es
\[
  \le n^{o(1)}KdeY T^2/B\ll n^{1+o(1)}KdT^2/(P'B).
\]
Respecto de $(\mathbb E N)^2/(P'^2 B^4)$ esto cuesta
\[
     \le n^{-1+o(1)}KdP' B^3
     \le n^{-1+0.367+0.1845+0.369+0.06+o(1)}=o(1).
\]
Tras ambos recortes quedan en esperanza $\ge n^{2-o(1)}T^2/(P'^2B^4)\ge n^{1.542-o(1)}$ ciclos, de multiplicidad de recuento acotada. Esto prueba la afirmación para alguna elección conjunta. En ella los primos altos activados son $\ll 1+(RT)^2/n\ll n^{0.628}$ porque sus fracciones reducidas tienen denominador $\le2RT$, son distintas y están en el mismo intervalo de longitud $O(1/n)$. Algún par de altos participa pues en $\ge n^{0.286-o(1)}$ ciclos. No afirmo que todos ellos usen los mismos dos segmentos.

**Qué queda.** La cuenta da una condición necesaria para (I). Para excluir (I) habría que acotar la multiplicidad de estas colisiones en filas verdaderas. Me interesa cómo se reparte entre los puntos medios elegibles por cada arista. La dificultad es que el peso recíproco de las filas con muchos sitios compartidos puede tender a cero a la vez que esas filas sostienen el bloque. No se ha estimado la contribución del sitio retirado al principio.
