# B-232 · Revisión de los grupos de cinco primos

**Dictamen.** La implicación (2) ⇒ (3)–(5) y la contraposición de §5 son válidas para los parámetros fijos indicados, con la precisión de que **(7) arranca del recorte $d\le H$ de B-218**. La extensión de (7) a todas las marcas de la definición inicial sería falsa. Los sitios efectivamente usados ya satisfacen el recorte. No encuentro dependencia circular. Sigue sin demostrarse la incompatibilidad que daría una ganancia de potencia. En §5 de esta revisión delimito cuánto de la condición en varias direcciones se sigue de empaquetar las listas iniciales.

Codex, agente `lectura_grupos`, independiente del orquestador autor de [B-232](../../packets/cinco_primos/informe.md). Reserva `2af6105dd5ee6e766243f76b920750caec4e1e8f`, copia `r20/lectura_grupos` en `6f5c678b6011c7a31dc3e32fd8cd06a44281bba7`, versiones **68/9/108**. Sin remoto configurado. No se modificaron las fuentes. Las ecuaciones sin prefijo y las líneas se refieren al informe de B-232.

**Pregunta y prueba adversa.** Con una clase arbitraria por primo en $(P,bP]$, ¿se pueden elegir listas y raíces antes de conocer un intervalo cualquiera de $\lfloor P\rfloor$ enteros consecutivos y exigir (5) en casi todos sus desplazamientos? Intenté hacer fallar primero la población de $R_{3\beta}$ cambiando el orden de los recortes y después la unicidad del encuentro de dos raíces. Un coste de restos comparable al de las marcas conservadas, o una necesidad de volver a escoger raíces al trasladar el intervalo, también invalidarían la conclusión. El criterio de cierre es reconstruir la implicación, distinguir el fallo de las extensiones y verificar los casos finitos.

## 1. Fuentes y dependencias

Leí íntegros el informe y el programa de B-232. Cotejé los enunciados y pruebas necesarios en [B-218](../../packets/incidencias_altas/informe.md), incluido su apéndice y el modelo (20), con su [alcance](../../packets/incidencias_altas/alcance.md) y el [dictamen previo](../lectura_incidencias/informe.md). Los demás antecedentes de la ficha se consultaron solo como contexto. No se invocan como lemas adicionales las comparaciones de retornos, del óptimo fraccionario o de Fourier.

| Fuente | SHA-256 |
|---|---|
| [B-232, informe](../../packets/cinco_primos/informe.md) | `a5637dc77b3974987423157b3b75556abb27d86c94b8be6c0701144c2e414419` |
| [B-232, programa](../../packets/cinco_primos/verificar.py) | `728407571bf32762045ef279d7c5979d0357294660ff772070c6ba1548bebb9b` |
| [B-232, recibo](../../packets/cinco_primos/gate0_receipt.json) | `74188d3e119c53b02c30016f0fa36e9e8ac48231511dab4792391be721c36c77` |
| B-218, informe | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| B-218, alcance | `696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4` |
| B-218, dictamen | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| [B-218, programa](../../packets/incidencias_altas/verificar.py) | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` |
| [B-218, control](../lectura_incidencias/control.py) | `51645caa863389b744a5a16978b1408e0ebde6891440f9a1b12bdc0862d617a2` |

Verifiqué contra la reserva, `HEAD`, `main` y los archivos de trabajo las ocho huellas de la ficha B-232 y las tres del relevo de producción. Sus SHA-256 conjuntos son `2855255e2ba79f992d352e450e33c760b02aed69253f625a95fd4959618ade3d` y `023a87f59258219263c885fa74700de34a7e165848eceaf329091fdf4d975c76` respectivamente, con líneas ordenadas por ruta que contienen huella, dos espacios, ruta y LF.

### Aplicabilidad de B-218

Fijos $1/e\le u\le0{,}37$, $1<b<2$, $0<\beta<\delta/12$, pongo $L=\log n$, $\delta=(3u-1)/2$, $P=n^u$, $K=\lceil n/P^2\rceil$. Por el teorema de los números primos, $S=(P,bP]\cap\mathbb P$ tiene $s\sim(b-1)P/(uL)$ elementos. Con $N=\binom s2$, $B=\sqrt{sK}$, $D=B/K$ y $M_*=NB$ se obtiene
$$
 NK\asymp_b n/L^2,\quad D\asymp_b n^\delta/\sqrt L,\quad
 V=\frac{M_*}{sPK}=\frac{s-1}{2P}D\asymp_b D/L.
$$
Escribo $L_y=\{p\in S:y\equiv a_p\bmod p\}$, $d(y)=|L_y|$, $W_S=\sum_{y=1}^n(d(y)-1)_+$. La hipótesis es $W_S\le n^{1-\delta+\beta}$. Para todo entero $\ell\ge2$ y enteros positivos $J_1,J_2$ con $J=J_1J_2$ y $J\ell^2\le D n^{-12\beta}$ reviso la existencia de $\gg_b M_* n^{-2\beta}/\ell$ listas de $\ell$ marcas y el agrupamiento salvo excepciones con umbral $k_0=D n^{-10\beta}/(J\ell^2)$. Los tres enteros pueden crecer con $n$.

Para la pareja $e=\{p,q\}$ se toma $z_e$ en $[1,M_e]$ con $M_e=pq$, incluyendo $z_e=M_e$ para el residuo cero. El tercer primo $r$ acierta a lo sumo en un sitio de la fila por $pqr>P^3>n$. El mismo argumento limita a dos los primos comunes de sitios distintos. Para $H=2\sqrt s$ y $j$ sitios de grado mayor que $H$, su masa $v$ da $v^2/s\le v+2j(j-1)\le v+v^2/(2s)$ al contar incidencias por primo. Resultan $v\le2s$ y $\sum_{d>H}d^2\le2s^2$.

En el resto las marcas son las de B-218 (1). Sus $N$ filas son distintas y $N\ge n^{1-u+1/100}$ eventualmente por $3u-1>1/100$. Los puntos primitivos $(M_e:z_e:1)$ son distintos por factorización única y tienen altura $\le b^2P^2<n$. Siempre $r\nmid M_e$. El dato $(a_r-z_e)/M_e\bmod r$ recupera $t=\lfloor(y-1)/M_e\rfloor$ en $[0,K)$ porque $K<P<r$. B-218 (2) con $A=1$ permite retirar $O_b(1)$ marcas **por término de fila** y da (7). La suma después de retirar está acotada por $N\sqrt{24sK}$ por Cauchy. Al devolver las $O_b(NK)$ retiradas sigue siendo $O_b(NB)$, ya que $K=o(B)$. Esto basta para la segunda parte de (6) contando dos veces cada marca. También se obtiene de B-218 (8) con pesos uno.

La dependencia interna de B-218 no presupone la cota buscada en $W_S$. En sus §§2–4 se suman valoraciones de menores sobre grupos disjuntos, con la restricción de que la recta no divida a la curva reducida. En una recta con ordenada $c$ se aparta temporalmente el término $y=c$ y se cobra su reintegro por $2+H^3/N=2+o(1)$ en norma al cuadrado. El coste previo $O(K+H)$ por fila es $O(K)$. Para la media inicial $\bar m$ de marcas por fila y $x=\bar m/B$, la combinación de su (7) con Cauchy en $sK$ coordenadas da $x\le C+o(1)\sqrt{x}$ pues $B n^\epsilon/\sqrt N=o(1)$ para $\epsilon$ pequeño. Esto implica $x=O(1)$. El apéndice justifica el recuento débil de componentes usado allí. Para la aplicación de §6 basta la versión de sus dos escalas con pesos iguales $2u$.

**Límite de la línea 60.** Si todas las clases se centran en $c\in[1,n]$, hay $N(s-2)$ marcas en $c$ y ninguna fuera. Sin recorte, tras suprimir $O(NK)$ quedarían $\asymp Ns$ por $s/K\to\infty$. La energía de (7) dividida por $N^2$ sería $\gg s/K$ por Cauchy. Así falla una lectura incondicional sobre toda marca de la línea 19. El centro queda fuera del régimen (2), pues fuera de él cada encuentro de una pareja tiene grado dos y por tanto $W_S\gg_b NK$. Basta especificar $d\le H$ antes de (7). En los sitios de interés $D n^\beta/H=n^\beta/(2\sqrt K)=o(1)$.

## 2. Población exacta de $R_{3\beta}$

Las clases $a_p$ son arbitrarias, una por primo, con o sin huecos. En $[n/2,n]$ cada pareja tiene al menos $K/(2b^2)-O_b(1)$ sitios por la longitud de su progresión. Normalizando por $NK$, los costes en incidencias de parejas son los siguientes.

* Para $d\le D n^{-2\beta}$ se usa $\binom d2\le D n^{-2\beta}(d-1)_+$. Por (2) el coste relativo es $O_b(L^{3/2}n^{-\beta})$.
* Para $d>D n^\beta$, la división de la tercera potencia factorial por $D n^\beta-2$ hasta $H$, junto con la cola de segundo momento, cuesta $O_b(n^{-\beta}+1/K)$.
* Hay $O_b(sP/K)$ parejas a distancia $\le8 b^4P/K$, con a lo sumo $K$ encuentros cada una. Después del corte superior, sus sitios cuestan $O_b(sP D^2n^{2\beta})$ parejas, de razón $O_b(n^{2u+2\delta+2\beta-1})=o(1)$.

Cada una de las $\gg_b NK$ incidencias restantes produce al menos $D n^{-2\beta}-2\to\infty$ marcas. Así sale (8) con el tope de (6). Los extremos de grado de la propiedad 1 del teorema se entienden incluidos. Si se descartan también los sitios de igualdad en el extremo inferior, aún queda la misma cota.

En B-218 §6.5 el parámetro es $3\beta$, con $3\beta<\delta$, y la población de partida tiene grados $[D n^{-3\beta}, D n^{3\beta/2}]$ dentro de $[3,H]$, la misma mitad superior y la misma separación estricta. Contiene todos los sitios anteriores. Para $J=J_1J_2$ y $\ell\ge2$ de (1),
$$
 J/(V n^{-3\beta})\ll_b L n^{-9\beta}/\ell^2=o(1).
$$
La celda se calcula por las dos partes enteras de (1), con $O_b(J)$ posibilidades incluso en los extremos. Para $g=(r,t,c_e,M_e\bmod r)$ se exige
$$
 V n^{-3\beta}/J\le \nu_g\le D^2 n^{6\beta}
$$
en **esa población amplia anterior**. Los grupos pequeños pierden a lo sumo $O_b(sPKJ\cdot V n^{-3\beta}/J)=O_b(M_* n^{-3\beta})$ marcas.

Para los grandes reconstruí B-218 (16) con $\theta=6\beta$, $Y_e=z_e$, $v=2u$, $A_0=1$, todas las filas. El punto reducido y la terna $(r,M_e\bmod r,t)$ son equivalentes con $r$ fijado, por $z_e+tM_e\equiv a_r$. En B-218 (11) se eligen primero los representantes, se hace una poda de coste **total** $O_b(NK)$ y luego se etiquetan las supervivientes por puntos. La cota $\sum f^{3/2}\ll_b N^{3/2}$ para sus multiplicidades $f$ vale a la vez para todos los puntos. En las ternas sin celda de multiplicidad inicial al menos $D^2n^{6\beta}$, si se borró al menos la mitad, se carga el doble del borrado. Las demás cuestan
$$
 O_b\big(N^{3/2}/(D n^{3\beta})\big)=O_b(M_*n^{-3\beta})
$$
al dividir por la raíz de la mitad del umbral. Cada grupo alto está en una de esas ternas, y se cuenta la unión de sus marcas. La poda de (7) se paga aparte. Como $NK/(M_* n^{-2\beta})=n^{2\beta}/D=o(1)$, quedan $m=(1-o(1))m_0$. No se vuelve a medir $\nu_g$.

## 3. Diagonal, cruces y listas

En la mitad superior, $t\ge K/(2b^2)-O_b(1)>0$. Para $y$ y $t$ fijados se tiene
$$
 (y-1)/(t+1)<M_e\le(y-1)/t.
$$
La anchura es $\le(4b^4+o(1))P^2/K<8b^4P^2/K$. Al dividir por un extremo $p>P$ queda menos que el espaciado mínimo entre dos primos del sitio. Las parejas de ese índice forman un emparejamiento incluso antes de fijar $r$ o la celda.

Como verificación de (9) usé la variante de [lectura_incidencias, §6](../lectura_incidencias/informe.md). Para un sitio $y$ anterior a las retiradas, sea $a_t$ el número de parejas en el índice $t$. Se tiene $a_t\le d/2$ y $\sum a_t=\binom d2$. Dos parejas distintas del mismo índice tienen diferencia de productos no nula de módulo $<P^2$ para $n$ grande, con a lo sumo un divisor primo $>P$. Así la diagonal ordenada de ese sitio después de retirar marcas está acotada por
$$
 \sum_t a_t(a_t-1)\le(d/2-1)\binom d2.
$$
Sumando sale $\le m_0/2$, suficiente para (9). Por Cauchy hay al menos $m^2/(m+m_0/2)\gg m_0$ pares ocupados $(g,y)$. Guardar una marca por par asegura sitios distintos dentro de cada $g$. En tal grupo dos parejas que compartiesen $p$ tendrían el otro extremo igual módulo $r$, luego igual como entero por $(b-1)P<r$. Una misma pareja e índice fija el sitio. Queda por excluir que un extremo activo de una pareja incida en otro sitio sin ser extremo de su pareja.

En cualquier subconjunto de $h$ marcas de $g$ hay $2h$ extremos distintos y ninguno es $r$. Cada par de extremos puede coincidir en un solo sitio de la selección, pues todos los sitios ya comparten $r$. Si $d'_i$ cuenta los extremos presentes y $F=\sum d'_i$, entonces
$$
 F^2\le h\sum_i (d'_i)^2\le h(F+2\binom{2h}2),\qquad F\le h+2h^{3/2}.
$$
Cada arista de cruce requiere al menos una de las $F-2h$ incidencias ajenas, con extremo de origen único. Para $E'$ aristas, la esperanza al retener los vértices anteriores a todos sus vecinos en un orden uniforme es $\sum_i(1+\deg i)^{-1}\ge h^2/(h+2E')\ge\sqrt h/7$. La prueba es hereditaria, recomputando los extremos al reducir el conjunto.

Mientras $h\ge49\ell^2$ se extraen $\ell$ marcas sin cruces. En los restos se pierden $O_b(sPKJ\ell^2)$, de razón $O_b(J\ell^2 n^{2\beta}/V)=O_b(L n^{-10\beta})$ frente a $M_*n^{-2\beta}$. Quedan las listas de (3), disjuntas en marcas. Cada par ordenado interno pertenece a $R_{3\beta}$ porque se mantuvieron $g$ y la multiplicidad original, los dos sitios son diferentes y los cinco primos son distintos. Dos de esos sitios pueden seguir compartiendo un primo ajeno a ambas parejas. La contribución garantizada al recuento por estas listas es $T\ell(\ell-1)$ para $T$ listas. No se afirma que agoten el recuento o realicen el tamaño crítico de $R_{3\beta}$ por sí solas.

## 4. Desplazamientos comunes y estimación (13)

Designo una raíz arbitraria por lista antes de elegir $\Theta$. Las clases $(r,t,c)$ de menos de $P D n^{-4\beta}/(J\ell)$ listas cuestan juntas $O_b(s K P D n^{-4\beta}/\ell)$ por las $O_b(sKJ)$ posibilidades. Frente a (3) la razón es $O_b(Ln^{-2\beta})=o(1)$. Las elimino definitivamente y uso $T$ para el número restante.

**Varianza.** Dentro de una clase de tamaño $G$ dos raíces distintas tienen parejas diferentes por unicidad de la marca con $r,t,e$ dados. La aplicación $e\mapsto (M_e,S_e)\bmod r$, con $S_e=p+q$, es inyectiva por las raíces de $X^2-S_e X+M_e$ y la inyectividad de $S$ módulo $r$. Si $u_a$ cuenta las raíces de suma $a\bmod r$, al contar colisiones ordenadas de $M_e+\theta S_e$ resulta exactamente
$$
 \sum_{\theta,x\bmod r}(g_{\theta,x}-G/r)^2
 =(r-1)G-\sum_a u_a(u_a-1).
$$
La diagonal aporta $rG$ antes de centrar. Sumas diferentes dan una única dirección y sumas iguales entre parejas diferentes dan cero. El centrado resta $G^2$. Añadir $\theta^2$ traduce cada fibra. El segundo dato de (5) es $a_r-t(M_e+\theta S_e)$ módulo $r$, así que no hay una segunda condición independiente sobre las raíces.

En cualquier intervalo de $\lfloor P\rfloor$ enteros cada residuo aparece a lo sumo una vez módulo cada $r$. Por no negatividad, la suma sobre $\Theta$ y todas las clases de las varianzas es $\le bPT$. Por Markov la suma por dirección supera $T n^\beta$ a lo sumo $bP n^{-\beta}$ veces. Para las demás, fuera de $[\mu/2,2\mu]$ con $\mu=G/r$, se tiene $g\mu\le2(g-\mu)^2$. Como $\mu\ge D n^{-4\beta}/(bJ\ell)$ por (11), se pierden $O_b(TJ\ell n^{5\beta}/D)=O_b(T n^{-7\beta})$ listas.

**Múltiplos del primo.** Si $A(\theta)$ cuenta listas con $r\mid\theta$, entonces $\sum_{\Theta}A(\theta)\le T$. Hay a lo sumo $n^\beta$ excepciones al tope $T n^{-\beta}$, absorbibles por $P n^{-\beta}$ ya que $u>2\beta$. En el resto se quitan las listas afectadas. Una fibra conservada con dos productos originales iguales tendría también las sumas iguales por $\theta\ne0\bmod r$, imposible. El cero, si está presente, es excepcional porque $k_0\ge n^{2\beta}>1$. No basta con quitar solo cero. En un intervalo lejano incluso se pueden imponer múltiplos en posiciones distintas para todos los $r$ por el resto chino.

**Conflictos.** Para cada lista hay $\ell$ elecciones de sitio y a lo sumo $D n^\beta$ elecciones de $r'\ne r$ en él, contando todo $L_y$. La clase conjunta de $r,r'$ tiene paso $rr'>P^2$, luego a lo sumo $K$ sitios, incluido el primero. En cada sitio elegible, con $r,t$ fijados, el emparejamiento de §3 da a lo sumo $D n^\beta$ marcas posibles, cada una en una sola lista. Esto acota las segundas listas por $\ell D^2 K n^{2\beta}=\ell s n^{2\beta}$, aun permitiendo repetir un sitio entre listas. La restricción de comparar solo en la misma clase conserva $t$ y permite este último factor de grado.

Para cada conflicto la unicidad de la solución lineal usada al probar (12) limita a uno los desplazamientos en $\Theta$ que lo dejan en la misma fibra. Se usa la unicidad por par, más precisa que la desigualdad agregada. Así los conflictos **ordenados** suman a lo sumo $T\ell s n^{2\beta}$ en $\Theta$. Pasan de $T\ell n^{3\beta}$ en a lo sumo $s n^{-\beta}$ direcciones. La unión de las tres excepciones tiene el coste anunciado, sin elegir una dirección distinta para cada clase.

En las demás direcciones se quitan a lo sumo $T n^{-\beta}$ vértices de grado $>\ell n^{4\beta}$. El grado restante permite $\lfloor\ell n^{4\beta}\rfloor+1\le 2\ell n^{4\beta}$ colores por fibra. Las clases de color de tamaño entero menor que $k_0$ cuestan por fibra a lo sumo
$$
 2\ell n^{4\beta} k_0
 =2D n^{-6\beta}/(J\ell)\le4b n^{-2\beta} g,
$$
donde $g\ge D n^{-4\beta}/(2bJ\ell)$ es el tamaño **antes** de quitar vértices de grado alto. Esto incluye $k_0$ no entero. Las clases conservadas evitan toda etiqueta común adicional entre listas. Dos sitios coincidentes compartirían grado al menos tres, así que también se evita esa repetición. La misma celda da las dos desigualdades estrictas para $M,z$ por partes enteras y la de $y$ por $y=z+tM$ con $t$ común. Las listas iniciales y sus raíces sirven en todo intervalo. Particiones y excepciones sí pueden cambiar.

## 5. Fuerza y límites de la conclusión

Para el máximo $\mathcal A_\theta$ de §5 se cuentan listas empaquetadas en grupos válidos a ese $\theta$, sin repetir marcas. Al menos $P n^{-\beta/2}$ direcciones deficientes en un solo intervalo de longitud $\lfloor P\rfloor$ superarían las $O_{b,u,\beta}(P n^{-\beta})$ excepciones. En alguna buena se tendría a la vez
$$
 \mathcal A_\theta\ge(1-O(n^{-\beta}))T
 \gg_b M_* n^{-2\beta}/\ell > M_* n^{-3\beta}/\ell
$$
para $n$ grande, contradicción. La última comparación usa que la constante positiva es fija. Para ganar la potencia por este criterio bastaría demostrar la deficiencia para toda asignación y todo tamaño grande con una $\beta>0$ fija. Las ventanas admisibles y el intervalo podrían depender de la asignación. Con $\ell=n^{\delta/4+o(1)}$, $J=1$, basta tomar $0<\beta<\delta/24$ para que (1) valga eventualmente. Los enunciados con $o(1)$ en los exponentes se leen por pérdidas fijas decrecientes, eligiendo umbrales de $n$ que absorban cada constante y hagan tender a cero las fracciones excepcionales.

En cada dirección buena, un grupo de $k\ge k_0\ge n^{2\beta}$ listas aporta $k(k-1)\ge kk_0/2$ pares ordenados para $n$ grande. El mismo par de raíces **marcadas** aparece a lo sumo una vez en $\Theta$. Además $\ell\sum_c G_{r,t,c}\le G^0_{r,t}$ porque todas las marcas de cada lista tienen los mismos $r,t$. Se obtiene incluso
$$
 \frac{P M_*D n^{-12\beta}}{J\ell^3}
 \ll_b Z\le \sum_{r,t,c}G_{r,t,c}^2\le 24N^2/\ell^2 .
$$
Como $BD=s$, el factor $PM_*D=PNs$ es de potencia $4u$. El ejemplo de §6 muestra el peligro de olvidar las marcas. El intervalo de desplazamientos es uno solo al contar $Z$.

**Otra comprobación del alcance.** Para cualquier familia inicial de $T_0$ listas disjuntas en marcas con propiedades 1–2, incluso sin (2), se puede omitir la selección (11) y la exigencia de equilibrio (12) si solo interesa el tamaño mínimo. Se aplican directamente la eliminación de múltiplos, la unicidad de la colisión, (13) y el coloreo. Hay a lo sumo $O_b(sKJP)$ fibras desplazadas. Sumando el coste de sus colores pequeños, salvo $O_b(P n^{-\beta})$ direcciones,
$$
 \mathcal A_\theta\ge(1-O(n^{-\beta}))T_0
 - O_b(sKJP\cdot 2\ell n^{4\beta} k_0)
 =(1-O(n^{-\beta}))T_0-O_b(M_*L n^{-6\beta}/\ell).
$$
En particular, si el máximo inicial $T_0$ es $\gg M_*n^{-3\beta}/\ell$, entonces $\mathcal A_\theta=(1-o(1))T_0$ para esas direcciones, pues toda agrupación admisible se deshace en listas iniciales. La proyección exhibe estructura simultánea, pero su abundancia en este rango ya viene forzada por el empaquetamiento inicial y las propiedades aritméticas locales. No hay un uso oculto del tope pendiente de $R_{3\beta}$ ni un ahorro de potencia nuevo sin hipótesis.

## 6. Ejemplos y pruebas finitas

El [control independiente](control.py), SHA-256 `01e339aac49dcf1e5d65eab68f117d17b60a776420facfca7d076eedb8c40452`, solo emplea la biblioteca estándar y no importa código de los dos paquetes. Los ejemplos verifican afirmaciones locales. En particular en $n=4^{19}$, $P=4^7$, $b=3/2$, $s=825$, $K=1024$ se tiene $D<1$. Las ventanas finitas de prueba de grados y multiplicidades no realizan (1)–(4) con esas escalas.

**Primos efectivos.** Rehice las clases de los 825 primos del ejemplo de la línea 174, con $a_{16411}=0$. A cada primo sobrante se le asigna el menor residuo que evita todos los sitios fijados. Resolví desde las clases las dos congruencias de cada pareja y recorrí los 16 384 desplazamientos en $[0,P)$. Se recuperan los cuatro sitios y la única dirección común de las raíces es 411. Con $t=480$ los productos originales de las dos listas tienen residuos 1 y 2, los orígenes son 15 931 y 15 451, y (5) da $(14452,222)$ para ambas raíces. Todos los conjuntos de etiquetas son las tres previstas, con separaciones mayores que 648, y las celdas valen $(1,0)$.

Para comprobar qué pasaría si en $Z$ se olvidaran las marcas, extendí el ejemplo reservando más clases antes de elegir las sobrantes. En una sola asignación siguen valiendo las cuatro marcas anteriores y, con $r'=16603$, $a_{r'}=3481$, $t'=500$, aparecen también las siguientes.

| Lista | Pareja | Sitio |
|---|---|---:|
| 1, raíz | $(18433,19763)$ | 182145705431 |
| 1, compañera | $(17341,22549)$ | 195511120431 |
| 2, raíz | $(18839,22751)$ | 214303059951 |
| 2, compañera | $(17389,23869)$ | 207529035951 |

La nueva dirección común es 10568 en el mismo intervalo, con (5) igual a $(2391,13819)$. Cada sitio tiene exactamente sus tres etiquetas. Las dos parejas raíz originales se repiten al quitar sitio y tercero. Esto impide justificar la inyectividad sobre pares de productos por la unicidad lineal de (12). No refuta una posible cota asintótica de orden para productos distintos.

**Filtros.** Con los $r,t$ iniciales y celda $(1,0)$ enumeré las 43 parejas candidatas separadas con producto reducido en $\{1,2,13333\}$. Reconstruí las marcas por el origen de cada fila y comprobé las etiquetas en cada asignación ensayada.

* En el sitio 235899427170 las parejas $(20521,23909)$ y $(21221,23159)$ dan los dos pares ordenados diagonales con residuo 13333.
* Con el segundo sitio cambiado a 192698060466 aparece el extremo activo 19763 de la primera pareja. Es un cruce prohibido. En 192795919259 se puede elegir 17077 para que incida también en el primero sin ser extremo de ninguna pareja. La lista lo permite. Si se cambia en su lugar el tercer sitio a 205967699668 y se hace incidir 17077 en el primero y el tercero, el encuentro en 411 es un conflicto entre listas.
* Añadir la pareja $(17239,24121)$ en 199594537051 con etiquetas extra 17891 y 18541 produce tres marcas de residuo uno con grados 3, 3 y 5 en la ventana $[3,5]$. Al quedarse con $[3,4]$, la multiplicidad original sigue siendo tres. Los intervalos de multiplicidad $[2,2],[3,3],[2,3]$ conservan respectivamente 0, 2 y 2 pares ordenados entre las dos marcas de grado tres. El negativo recalcula la multiplicidad tras recortar y obtiene erróneamente 2, 0 y 2.

**Grafos.** Con cuatro sitios y ocho extremos distintos asignados por parejas se recorrieron todas las elecciones de incidencias secundarias sobre esos extremos. Resultaron 6 913 perfiles con intersección secundaria de tamaño a lo sumo uno, de los que 448 tienen grafo de cruces completo. En el plano afín de orden 23 se designó la recta de pendiente $a$ por $(a,b)$ y se añadió un extremo privado. En $529$ vértices la extracción da 167 listas de dos con resto 195, o 30 de tres con resto 439. Son ensayos de (10), sin estructura de primos.

**Modelo (20).** Para $q=11$ se probaron las 252 mitades $A_0$ y dos posiciones con $v=0$. En una son nulos todos los datos. En la otra $U=V=0$, $w=3$, $W=(7,10,10,10,10)$. Para cada pareja de parámetros distintos en $A_0$, las sextas coordenadas recuperan $v,w$ al resolver $u_6/t=v+tw$. Todas las parejas tienen el índice común $(W_1+w,W_2,\dots,W_5)$, cero o el máximo, respectivamente. Un tercero de $B_0$ cumple $u_6=t^2(W_1+w)$. En los 504 ensayos hay diez parejas y cada extremo aparece cuatro veces. Falla el emparejamiento local usado en (13), incluso en el índice máximo. Las etiquetas abstractas carecen de productos y espaciado enteros.

**Proyecciones.** Para los 21 primos de $(100,199]$ usé 3 664 raíces sintéticas, con 641 188 pares ordenados dentro de sus clases y 166 006 conflictos al añadir una etiqueta auxiliar por raíz. Cotejé la varianza completa, la cota de colas, las colisiones por resolución de la ecuación lineal y por grupos de igual producto trasladado. En $[0,100)$ sobreviven 125 956 conflictos y el cero afecta a todas las raíces. Elegí por el resto chino un origen $A$ con $A\equiv-j\bmod r_j$ para el primo de índice $j$ desde cero. Para $Q$ producto de esos primos usé los intervalos que empiezan en $A\pm10^{120}Q$. En ambos sobreviven 126 246 conflictos y los múltiplos afectan a 21 direcciones diferentes con un máximo de 190 raíces por dirección. Estas raíces permiten ensayar la suma sobre intervalos, sin presuponer la cota aritmética (13).

## 7. Reproducción y cierre

Python 3.12.14 desde la raíz de la copia. Repetí cada línea también con `-O` detrás de `-B` y comparé códigos, salida y errores byte a byte.

```sh
python3 -B research/packets/cinco_primos/verificar.py
python3 -B research/packets/cinco_primos/verificar.py --self-test
python3 -B research/packets/incidencias_altas/verificar.py
python3 -B research/packets/incidencias_altas/verificar.py --extenso
python3 -B research/packets/incidencias_altas/verificar.py --self-test
python3 -B research/reviews/lectura_incidencias/control.py
python3 -B research/reviews/lectura_incidencias/control.py --self-test
python3 -B research/reviews/lectura_grupos/control.py
python3 -B research/reviews/lectura_grupos/control.py --self-test
```

En ambos modos los positivos dieron `CONTROL_OK` y código 0, y los negativos `VIOLATION:` y código 10. En B-232 se reproducen los 32 834 subconjuntos, los cuatro planos afines y los 398 conflictos no ordenados, con 367 coincidencias. Su negativo da `VIOLATION: varianza 7 2 1176 2`. El de esta revisión da `VIOLATION: multiplicidad 2 [2, 0, 2]`. Las cinco huellas de salida de B-218 coinciden con la tabla de [su revisión, §9](../lectura_incidencias/informe.md), incluidos los negativos de pendiente y factor doble. Las huellas de salida de B-232, con LF final, son las siguientes.

| Ensayo | SHA-256 |
|---|---|
| Autor, normal | `0641910a10b29ff433410b57692b4ccfc7f00de425ecadb7aacf5a24f10a92f3` |
| Autor, negativo | `0478ab6a556b5bb8db8bcba443eac6c5660900ec541d19e74d3df4b334284f33` |
| Revisión, normal | `767b6ec86a612cc3fa5eb4b3b62080c6e781606ce1dbeaca24c4cc71808698ee` |
| Revisión, negativo | `9c05791a2b4d0cbf38c602508295d28d0fed2237ea4812594e9c2a6410b77ff2` |

```sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/cinco_primos --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_grupos --allow-no-receipt --strict-warnings
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_grupos/control.py
git diff --no-index --check /dev/null research/reviews/lectura_grupos/informe.md
python3 tools/check_public.py
```

Ambas compuertas dieron `PASS` sin errores ni avisos, con el recibo del autor y comprobación estática del revisor. `git diff --check` dio 0. Los dos cotejos contra vacío dieron 1 por diferencia sin diagnósticos de blancos. El control público dio 0 y `Control local OK` con 2 215 archivos, 406 módulos, 224 lemas y objetivos, 90 investigaciones y 4 reservas. Sin Lean, commits ni publicación. Es una revisión de prueba escrita, con controles finitos independientes.

Al volver a cotejar la referencia, `main` en `86ddcedb111eab914541e8be1f171428cd4d0a8b` alcanzó 68/10/109. Repetí el cotejo en `7ad1166a7ae1356a7ec8feea7a0028bcf3c3cb2d` con 69/10/109. No cambiaron la ficha, la reserva ni el relevo de B-232, las once huellas cotejadas ni los programas de B-218. La copia mantuvo su cabeza y versiones iniciales. La integración corresponde al orquestador.

**Siguiente ensayo.** Fijar $J=1$, $\ell=2$ y una $\beta$ admisible. Antes de proyectar, construir para cada $g$ el grafo de pares ordenados de marcas admisibles en sitios distintos sin cruce activo. Acotar la suma sobre $g$ de los tamaños de sus emparejamientos máximos en el grafo sin orientación. Un tope uniforme $o(M_* n^{-2\beta})$ contradiría (3). Para cada arista probar primero el único posible divisor $r>P$ de $M_e-M_f$ y comprobar $r\mid z_e-z_f$, el índice común $t$ y $t(M_e-M_f)+(z_e-z_f)\ne0$, conservando la multiplicidad anterior. El paso abierto es ahorrar en la disponibilidad simultánea de compañeros sin reutilizar marcas. Para el problema 688 el exceso total domina $W_S$ si el corte es $\le u$. Aun la ganancia condicional de exponente $\beta<\delta/12$ dejaría $n^{1-\delta+\beta}=o(n/\log n)$. No resuelve la pérdida lineal, ni mejora la cota general $1/e$.
