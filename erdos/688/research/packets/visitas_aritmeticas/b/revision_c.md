# B-380 · Lectura de C por B

**Dictamen favorable a (C1) y (C2) en los dos regímenes.** Codex, 28 de diciembre de 2026. La desigualdad es incondicional para las elecciones de la ficha. La interpretación como rigidez de una concentración casi total es condicional al fallo de (L). No se construye la función entera que daría una contradicción.

## 1. Referencias y alcance

Leí los cuatro apartados de C y su control, SHA-256 respectivos `643588d4dd9b0a0dc1cd07def356f0bd3fab0724c51f929570ffd15bde138326` y `c5c11b9b31853f0c24228cc712f1121c798db880315ef887e785ed433fd08bc8`. Base `c1621ccf0ad643e8bd4fd43069f14e6a1e86197a`, versiones 179/16/370. Reserva `f3bd24f376a167c43ddcf30b71b60054d5637a16`, 179/16/371. En `research/packets/contactos_consecutivos/` cotejé los cuantificadores de `d/informe.md` §1 y la cuenta de testigos de `c/informe.md` §1. El contraste usa solo esos pasos de B-379. Es revisión de una prueba escrita, sin ejecución de Lean.

Se fijan las clases reales de $P,T,S$, las clases secundarias $c_v$ y una función $f_r(x)$ con valores en un único intervalo de diámetro $H$. Es esencial que dos visitas del mismo $(r,x)$ den el mismo entero. No se presupone que los distintos $x$ de una pareja $(p,r)$ lo den. La negación de (L) permite tomar simultáneamente $K=i+2$, $\tau=c_0=1/i$ y potencias de cinco estrictamente crecientes.

## 2. Reconstrucción del descarte y las listas

La cuenta por el resto chino da $V=n s_P s_S+O(\#P\,\#S)\asymp n/\log n$. Para retirar las visitas no marcadas se paga a lo sumo $F$. El número de pares $(r,x)$ marcados es a lo sumo $(n s_Ts_S+O(n^{.9905}))/(K+1)$, pues cada uno consume al menos $K+1$ testigos. Dividir por $V$ permite el error $O(n^{-\epsilon})$, $\epsilon=.00005$, uniformemente en $K$.

En cada pareja se pierden por filas cortas a lo sumo $(1+H/(pr))m_p$ visitas. Tras multiplicar por $pr$ los exponentes máximos son $.4975+.5025-\epsilon$ en el primer régimen y $.868+.132-\epsilon$ en el segundo. La cota es relativa a la cuenta disponible en cada pareja. El segundo descarte puede afectar solo a una parte de un grupo cuando $m_p$ varía. Para una fila eliminada, cada otra fila del grupo comparte como máximo un sitio porque $pp'r>n$. Si $B$ cuenta solo las eliminadas, la suma de $B-1$ en esa fila es menor que $m_p n^{-\epsilon}$. Al sumar se obtiene $\sum B^2\le(1+n^{-\epsilon})\sum B$. Cauchy usa como soporte los pares marcados, sin multiplicarlos otra vez por $D_P$.

Para $H\le n^{.751}$, un valor que continúa exige al menos $m_p n^{-\epsilon}-1$ etiquetas $p'$ distintas de $p$. El número de candidatos compartidos con cada $p'$ es $\le1+H/(pp')$. Tras multiplicar numerador y denominador por $p$, la potencia resultante es $\max(.738,.751)-.5025+2\epsilon=.2486$.

Para $H\le n^{.868}$, tomo el grupo anterior al segundo descarte y $m=n^{.132-\epsilon}$. Con $l\ge m n^{-\epsilon}$ filas de longitud total $N\ge lm$, la unión contiene al menos
$$
 \frac{N^2}{N+l(l-1)}\ge\frac{lm^2}{m+l}\ge m^2 n^{-\epsilon}/2
$$
sitios. Cada uno tiene un testigo admisible de $T$, y cada testigo cubre $O(n/(qR))$ sitios. La masa recíproca necesaria es $\gg n^{-.2385-3\epsilon}$. Al sumar en los valores posibles para $p$ fijo, la multiplicidad de cada $q$ cuesta a lo sumo $1+n^{.010}$, por las dos congruencias secundarias. Se obtiene el exponente $.2485+3\epsilon=.24865$ de (C2).

## 3. Comparación de masas y alcance del cuadrado

La cuenta $n/(pr)+O(1)$ permite sustituir la ley de visitas por la ley producto de $p,r$ seguida del sitio uniforme de la pareja, en variación total $O(n^{-.1335})$. Dos valores distintos solo comparten un posible $r$ pues $H<R^2$. Para cada $p,p'$ los conjuntos de (C2) permiten acotar por $O(n^{.4973})$ los primos de discordancia. La masa de estos últimos es $O(n^{-.0002}\log n)$. El coste de conservar un solo valor modal por $r$ es a lo sumo la raíz de esta cantidad, que es $O(n^{-\epsilon})$.

Para ese valor, $m_y\le b_y u_y$ por independencia. Los $u_y<n^{-.01}$ cuestan juntos $\le n^{-.01}$ en masa retenida. Los restantes tienen intersecciones de masa $O(n^{-.368})$ por parejas, pues tres primos bajos ya tienen producto mayor que $H$. La unión de cualquier colección de $\lceil 2n^{.01}\rceil$ de ellos tendría masa mayor que uno. De aquí $\sum u_y\le1+O(n^{-.348})$ en los restantes. Así,
$$
 \Big(\sum m_y\Big)^2
 \le \max m_y\Big(\sum\sqrt{b_yu_y}\Big)^2
 \le \max m_y\,(1+O(n^{-.348})).
$$
El error de medida tras la raíz es $O(n^{-.06675})$. Reponer los descartes da (C1). Los dos colores del ejemplo de C alcanzan el cuadrado en el régimen de fallo. La versión con testigo pierde a lo sumo $2^{-K}$ en esperanza en las visitas marcadas porque se colorean independientemente los primos de $T$. La elección $y=x$ necesita el diámetro mayor indicado en C.

## 4. Controles

En `control.py` de C, `python3 -B` y `python3 -B -O` dieron `CONTROL_OK` con margen 20, siete grupos y 256 coloraciones, código 0. En ambos modos `--self-test` dio `VIOLATION: dos primos altos dividen la diferencia 1517`, código 10.

Mi `control_c.py`, SHA-256 `96a6a1b540324fd79ba153edcccc3abac216aa83233899a130894dd77dba4f4a`, contrasta el descarte de filas con longitudes mínimas variables y testigos simultáneos en seis sitios de $[1,5000]$. El segundo ejemplo recorre las 512 elecciones en una matriz de tres primos bajos y tres altos con $n=400$. Prueba la variación total, la discordancia y la cota final con la corrección por solapamiento. Hay 218 situaciones de solapamiento. Los cuatro comandos correspondientes dieron `CONTROL_OK testigos (150, 36, 86) concentración (512, 218)` y `VIOLATION: omitir solapamientos de los valores finales`, códigos 0 y 10 e igualdad de salida entre modos. Son contrastes finitos externos a las franjas asintóticas.

**Límite.** Para emplear la rigidez habría que producir una elección con $\rho^2-\max\rho_y$ separada de cero bajo el supuesto de fallo. La lectura no presupone esa elección ni da una mejora de $1/e$.
