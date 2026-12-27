# Ronda 25 · Qué tendría que ocurrir para desperdiciar muy poco

**26 de diciembre de 2026. Seguimos en $\limsup\varepsilon_n\le1/e\approx0{,}36787944$.** La mejor clase de cada primo es el obstáculo central en la vía de los cruces. Hemos probado que bastaría una pérdida fija en estas mejores clases para mejorar $1/e$. La dificultad es demostrar que se produce para **toda** elección de las clases anteriores.

## 1. Qué comprueba Lean

Dividamos una banda de primos en dos partes consecutivas $A,T$ con exponentes $0<u<z<v\le1/2$. Es decir, $n^u<p\le n^z$ para $A$ y $n^z<p\le n^v$ para $T$. Elegimos una clase por primo. En cada sitio contamos el número de aciertos de cada familia, $D_A,D_T$. Sobre $[1,n]$ se definen las sumas
$$
 W=\sum(D_A+D_T-1)_+,\qquad
 w_A=\sum(D_A-1)_+,\qquad
 M=\sum 1_{D_A>0} D_T.
$$
Un punto cubierto por cuatro clases cuenta como tres aciertos desperdiciados en $W$. En $M$, si lo tocan dos inferiores y dos superiores, cuenta dos veces. Una vez fijadas las inferiores, cada primo de $T$ minimiza su contribución a $M$ sin tener que consultar las demás clases de $T$.

[FirstSite](FirstSite.lean) y [FirstChoice](FirstChoice.lean) demuestran que $M+w_A\le W$ y que se pueden alcanzar los mínimos a la vez. [FirstRatio](FirstRatio.lean) da una cota en la otra dirección. Sean $s_B=\sum_{p\in B}1/p$, $r\ge0$, $\alpha=\min(1,r^2)$. Para las mismas clases,
$$
 \alpha W\le C(r)M+\frac{n(s_T-rs_A)^2+(\#T+r\#A)^2}{2},\qquad
 C(r)=\begin{cases}
 r^2+r+1 & r\le1,\\
 3 & 1\le r\le2,\\
 r+1 & 2\le r.
 \end{cases}
$$
Con $r=\log(v/z)/\log(z/u)$ el resto es $o(n)$. Para dos masas iguales el coeficiente de $M$ baja de cuatro a tres. Esto mejora la transferencia **desde** una cota inferior de $W$ **hacia** una de $M$. Para mejorar el exponente desde $M$ se usa el sentido directo, $M\le W$.

[FirstLimit](FirstLimit.lean) prueba la equivalencia de márgenes positivos. El margen de $M$ se refiere a las mejores opciones superiores frente a **cualquier** elección inferior, con la normalización por $n$. [FirstTarget](FirstTarget.lean) da estas consecuencias.

| Hipótesis aún abierta | Conclusión formalizada |
|---|---|
| $u\ge1/e$ y un margen uniforme positivo | $\limsup\varepsilon_n<1/e$ |
| $u\ge0{,}36$ y margen $0{,}021651248$ | $\limsup\varepsilon_n<0{,}3599999999$ y más de $4n/10^{10}$ huecos en $0{,}36$ para $n$ grande |

La [revisión de enunciado y argumento](research/statement_checks/lectura25/contraste.md) contiene dos comprobaciones de alcance. Con $n=123$ y las clases inferiores allí indicadas, la mejor elección para $M$ deja como mínimo $W=56$, pero el mínimo de $W$ es $55$. Y usando un solo centro inferior en el corte $0{,}36$, el margen uniforme que se busca tiene techo $0{,}02481245$ en el rango estudiado. Se necesita casi todo ese margen para triunfar con esta vía.

## 2. Tres restricciones cuando la pérdida tiende a cero

Son pruebas escritas con revisión independiente. Las bandas y los intervalos importan.

1. [B-208](research/packets/una_opcion/alcance.md) y [B-214](research/reviews/equilibrio/alcance.md) miran un bloque de $\lfloor\sqrt n\rfloor$ posiciones. En él se necesitan progresiones de paso primo de las bandas de exponentes $(0{,}390,0{,}470]$ y $(0{,}490,0{,}499]$. Si $x,y$ son los grados, $V=x+y$ y $\alpha$ la fracción de la masa recíproca de la primera banda, se requiere una elección con
   $$E\big[1_{V>0}+(x-\alpha V)^2/V\big]=o(1),\qquad 0/0=0.$$
   Ambas familias han de concentrarse en muy pocos sitios y con sus proporciones ajustadas.
2. [B-216](research/reviews/anclaje_bloques/alcance.md) exige además que las mismas clases sirvan en varios bloques de una fila. Pocos residuos pasan la prueba de simultaneidad. Aún podría pasarla uno por primo. Excluir esa posibilidad para suficiente masa bastaría para mejorar $1/e$.
3. [B-211](research/packets/ecos_traslados/alcance.md) controla las correlaciones del exceso $g=(D-1)_+$ tras desplazarlo o permutarlo por mapas afines. Con masa límite $1-\log 2$, pérdida sublineal y orden cíclico del desplazamiento de al menos 3297, el límite superior de $E g(x)g(x+h)/s^2$ queda por debajo de $0{,}75935$. Los criterios de mejora de su §6 aún no están demostrados.

Los ejemplos de [B-207](research/reviews/frontera_entera/alcance.md) muestran que imponer peso cero o $1/n$ a las ternas activas no basta en los modelos abstractos examinados. El paso aritmético de las progresiones sigue siendo esencial.

## 3. Qué cambia si solo se conocen algunas clases

[B-206](research/packets/precision_alta/alcance.md) supera la restricción anterior a las bandas bajas. Para $L_2=\lceil\log_2(n+1)\rceil$ se pueden dejar libres las clases por encima de $n/L_2^2$ y reducir el resto de las elecciones en cualquier corte fijo de potencia positiva, conservando el mínimo de huecos salvo $o(n/\log n)$. Por [RepairLimit](RepairLimit.lean) esa precisión mantiene la pregunta de si $\varepsilon_n$ tiende a cero. La descripción de las clases inferiores puede depender de todas las superiores.

En un experimento distinto, [B-212](research/packets/prueba_extremo/alcance.md) estudia lo que se pierde al conocer una muestra independiente de las clases anteriores, en un modelo aleatorio y con las demás elecciones congeladas. La estimación suma oportunidades individuales que pueden repetir sitios. En cambio, [B-215](research/packets/coste_mensaje/alcance.md) cuenta la unión nueva efectiva.

Para este último resultado, sea $L=\log n$ natural. Se sortean las clases entre $n^u$ y $n/L$, para $0<u<1$ fijo, y se congelan. Antes se permite preparar un libro de $2^b$ maneras de elegir las clases restantes. Después del sorteo se escoge la mejor. Si $b=\lfloor n^{1-a/\log L}\rfloor$ con $a>0$ fijo, se pierden $(a+o(1))n/L$ aciertos en la unión respecto a conocer el prefijo completo con libertad de elegir la continuación. El [dictamen](research/reviews/coste_mensaje/informe.md) refuta el cálculo inicial de los cruces y comprueba la corrección por descarte de filas largas escasas. No se responde aquí a qué ocurre si se elige también el prefijo.

[B-209](research/packets/cola_exacta/alcance.md) aborda directamente la optimización entera. Para decidir si se dejan a lo sumo $O(n/L)$ huecos, incluso cero, basta espacio polinómico y un coste en bits $2^{(n/L)(\log L+O(1))}$. Es una mejora de método a tamaño finito. Los resultados más rápidos o con límites del óptimo requieren hipótesis adicionales sobre los intervalos, la posición del corte o el centro de las clases anteriores.

## 4. El límite de los pesos de posición

[B-213](research/packets/capacidad_fina/alcance.md) permite que cada primo distribuya su unidad entre varias clases. La suma de los pesos recibidos en cada posición debe ser al menos uno. En esta relajación se obtiene como prueba escrita, sin tasa efectiva para el resto,
$$
 \varepsilon_n\le \varepsilon_n^*=
 \frac1e+\frac C{eL}+\frac{K+C^2/2}{eL^2}+o(L^{-2}),\qquad L=\log n.
$$
El nuevo coeficiente de $1/L^2$ está entre $0{,}0352521$ y $0{,}0507171$. Se usaron dos tablas de recorridos con controles racionales, una segunda comprobación con denominadores comunes y una revisión matemática en dos fases. La [respuesta](research/reviews/capacidad_fina/respuesta.md) indica dónde se justifica la cola y por qué el cruce debe quedar a la derecha de 14. La misma prueba da una desigualdad ponderada sobre huecos y repeticiones para **cualquier** elección.

La corrección es positiva. Estos certificados de pesos por sí solos permiten llegar por encima de $1/e$ al repartir las clases. El #688 exige exactamente una clase por primo. La diferencia entre esas dos condiciones sigue sin cuantificarse en la escala principal.

## 5. Qué se comprobó

* [Auditoría desde la fuente](AUDITORIA.md) de 1.970 teoremas públicos en 383 módulos. [Reproducción independiente del núcleo](research/lean/383-serial.log) y segunda comprobación de axiomas en 684 declaraciones, incluidas las 55 nuevas. La adecuación de los enunciados se revisa aparte.
* [Cuaderno](Erdos688.ipynb) con 222 celdas, 110 de código ejecutadas. Las secciones 101–110 reproducen comparaciones locales, el cálculo de las opciones, ejemplos de huecos y las dos correcciones fraccionarias. Son ejemplos finitos.
* [Revisión del proyecto](verificar.sh) y controles con mutaciones. Los registros de la interfaz de Claude indican Opus 5.6 y también 5.5 y 5. Las contribuciones y las lecturas parciales se identifican junto a cada resultado. No hay una atribución exclusiva de toda la prueba a un modelo.

**Siguiente ensayo.** Convertir la condición de equilibrio en una desigualdad con constantes explícitas que cuente a la vez todas las filas de un tercer grupo de primos. El objetivo es que un defecto cuantificable de la mejor puntuación se convierta en pérdida forzosa sobre todas las clases. Ese defecto positivo sigue pendiente.
