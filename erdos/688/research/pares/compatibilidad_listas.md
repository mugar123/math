# B-381 · Tercera sesión sobre la compatibilidad de las listas

**28 de diciembre, 14:25:11 a 14:55:11 UTC.** El usuario ha pedido estudiar la [compatibilidad de las listas](../packets/visitas_aritmeticas/listas.md) para demostrar [(L)](../packets/contactos_consecutivos/d/informe.md). Base b99d929d7d7b7311aa58db19475d794e4d03b882, estado 179, prioridad 16 y catálogo inicial 372. El encargo abre esta pregunta tras la pausa de la segunda sesión. Se conservan las exclusiones de las vías cerradas.

Buscamos excluir una sucesión de longitudes $n=5^j$ en que $W_{P\cup T}/n\to0$ y el número de testigos de $T$ tienda a infinito en probabilidad al elegir una visita de $P,S$. Las listas de la sesión anterior pueden omitir una fracción pequeña de los primos en masa recíproca. Hay que justificar qué ocurre con las visitas testificadas por esos primos.

| Participante | Trabajo simultáneo | Revisión |
|---|---|---|
| A · Lectura de tuplas | Recuperar los testigos omitidos en el caso lento | D revisa A |
| B · Entropía del máximo | Detectar incompatibilidades por las medias de las columnas | C revisa B |
| C · Desviación negativa | Reconocer restricciones a las codificaciones por clases comunes | B revisa C |
| D · Escala y Lean | Analizar la elección simultánea, el coste y la concentración de visitas | A revisa D |

Los cuatro intercambian directamente cálculos y objeciones. Después de la puesta en común revisamos las pruebas por pares, cotejamos las versiones y reproducimos los controles. D integra los resultados. El manuscrito queda reservado para la resolución completa. La sesión termina con un balance y una recomendación.

## Cierre

Los cuatro pares entregaron sus pruebas y las revisaron de forma cruzada. El [balance de B-381](../packets/compatibilidad_listas/informe.md) recoge los dictámenes. A recupera los testigos de las listas originales en ventanas extraídas de una hipotética cobertura crítica. D aplica esa transferencia a (D4). B muestra que sería posible construir clases nuevas desde una muestra de la primera familia. C obtiene una restricción para opciones relacionadas. El [modelo de particiones](../packets/compatibilidad_listas/d/modelo.md) limita los argumentos que solo usan el número de opciones y los cruces. Se cierra la sesión sin mejora de la cota ni apertura de otra sesión.

## Comprobación adicional del cierre · Estimación cuantitativa

**D, argumento contrastado por A en el cierre.** Para la segunda flecha de [(D5)](../packets/compatibilidad_listas/d/informe.md) se puede evitar la malla de intervalos de A. Con $W$ la pérdida global de las bandas ampliadas de [B-379 D](../packets/contactos_consecutivos/d/informe.md) y $\eta=W/N+N^{-.002}$, para $N$ grande y $\eta$ suficientemente pequeño existe una ventana completa de las consideradas allí con
$$
 \mathcal D_n(P)\ll\sqrt{\eta}.
$$
Aquí $P$ lleva las clases trasladadas a la ventana. Es una cota superior bajo pérdida pequeña. La cota inferior uniforme que se necesita continúa abierta.

**Prueba.** Sean $H=\{D_{\mathcal A}\ge2\}$, $P^+$ la banda ampliada de $P$ y $T_*=(N^{.490},N^{.493\beta_-}]$ la banda común contenida en cada $T(n_j)$. Por [(A1)](../packets/compatibilidad_listas/a/informe.md) para esos dos conjuntos, con $c=s_{P^+}/s_{T_*}\asymp1$,
$$
 R=1_H\,|D_{P^+}-cD_{T_*}|,\qquad \sum R^2\ll N\eta .
$$
En cada ventana trasladamos a la vez todas las clases. Si $ds>0$, el sitio global pertenece a $H$ y $d\le ct+R$ por las inclusiones.

Usamos solo ventanas con $W_0/n\le\tau_0$ para $\tau_0>0$ fijo suficientemente pequeño. Sus listas deterministas de (D4) cumplen $\sum|L_q|/q=O(1)$ uniformemente. La covarianza de D conserva una cota inferior de al menos $.5a$ por unidad de masa de lista, pues al centrar se resta como máximo $(1+o(1))\tau_0$ y $a$ tiene límite positivo. Las etiquetas $J$ cuya clase auténtica se omite tienen masa $\ll W_0/n$ por el corte $.05$ y $\sum_{d\le3}dt\le3W_0$. Con $X_q$ el indicador de la clase auténtica y $y=\sum_{q\in T\setminus J}|L_q|X_q$ se tiene
$$
 (t-D_J)^2\le m y,\qquad
 \sum s y\ll n\sigma,\qquad \sum s D_J\ll \sigma W_0.
$$
La primera es Cauchy con los pesos recíprocos de las tallas. Las otras dos usan que todo cruce de $q,r$ cuesta a lo sumo $2n/(qr)$ pues $qr<n$.

Sumando sobre todas las ventanas buenas de todas las longitudes y sus sitios, indicados por $\sum'$, se obtiene
$$
 \sum'\frac{ds}{1+m}\le
 \sum' sR+c\sum' s D_J+
 \frac c2\left(\sum' s1_{d>0}\right)^{1/2}\left(\sum' sy\right)^{1/2}
 \ll N\sqrt{\eta}.
$$
En efecto $\sqrt m/(1+m)\le1/2$. Por disjunción de los bloques de $S$, el primer término está acotado por $\sum D_Q R\ll N\sqrt{\eta}$ y $\sum' s1_{d>0}\le2W$. Para cada tamaño $\sum W_0\le W$. Como hay $O(\log N)$ tamaños y $\sigma\asymp1/\log N$, se tiene $\sum' sD_J\ll W$ y $\sum' sy\ll N$.

Las ventanas buenas conservan peso total $\sum na\sigma\asymp N$ por el recuento de A, pues por tamaño se descarta longitud a lo sumo $N^{\beta_+}+W/\tau_0$ y suponemos $W/N\le\tau_0/2$. En el promedio de (D4) con esos pesos, $M(P)\le W_0/n$ cuesta en total $O(W)$ y probar las clases auténticas de $S$ en los mínimos da la suma anterior. Alguna ventana satisface la cota. Esta prueba escrita cuantifica la implicación, sin proporcionar el valor de la constante ni una nueva cota para Erdős.
