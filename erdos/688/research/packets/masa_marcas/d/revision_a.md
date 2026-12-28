# D revisa A · Perfiles de columnas y reconstrucción ponderada

**B-385, dictamen favorable.** D, Codex. Base b1f4166203d7b87a5892f7216102de7505311381 y reserva dc17ed9bd2c6359a95402aeb44fd009b7e3e3409. Leí íntegramente los tres archivos siguientes y reconstruí las estimaciones. El argumento ponderado se inspiró en [D, §2](informe.md), que tiene [revisión separada](../a/revision_d.md). No se promueve una cota positiva de (D4).

| Archivo de A | SHA-256 |
|---|---|
| [Informe](../a/informe.md) | 3ec7a2bd424e61742d3f5062943ab5079d0f431acdd1268c2ee85ca16932fb07 |
| [Control](../a/control.py) | ec378eb2c973ff91868dce0a50cfa2c146dc7dcc9f7870c85c5dfecd632e0e1d |
| [Ponderación de los minimizadores](../a/ponderacion.md) | 8ee79654e899f6ae056d475b1009e95868ab5caca30f3cbe7a60a1260337104e |

## 1. Los perfiles

En esta revisión $\rho=M+n^{-.014}$ es la notación de A. Aplicar [(D1)](../../compatibilidad_listas/d/informe.md) a la familia de minimizadores de $T$ da la estimación inicial, pues el factor $b/a$ queda separado de cero y de infinito y el error del resto chino es aquí $O(n^{2(.493)-1})$. Al comparar $v-f(v)$ y $(v-1)_+$ la diferencia en valor absoluto es cero para $v=0,1$, es $v-1$ en $v=2,3$ y es uno desde cuatro. Esto justifica el coste en el cuadrado en (A2).

Para la propia columna $z_q$ se suma sobre los $t$ aciertos de cada sitio. El sumando no normalizado es $t f(t-1)=t(t-1)1_{t\le4}$ para $t>0$, acotado por $4(t-1)_+$. Para una alternativa, quitar la clase minimizadora de ese primo no cambia el valor sobre la alternativa, disjunta de ella. El producto cruzado con $t/b$ pierde exactamente el término principal $1/(bq^2)$ por esa columna. Las demás parejas tienen redondeo de a lo sumo $1/n$. Separar las discrepancias por signo permite sumar sus módulos. Tras cuadrar la desigualdad sobre la masa $\beta$ se absorbe el término $O(\rho\beta^2)$ para $\delta$ fijo, lo que prueba (A1).

## 2. Peso de las opciones

En (A3) hay dos cobros distintos. Si la lista interior tiene más elementos que la original, basta **una** discrepancia para cargar al primo su contribución completa, cuya masa ponderada es a lo sumo $1/q$. No se afirma que todas sus opciones sean discrepantes. En los demás primos basta cargar las originales fuera de la lista exterior. El divisor por la talla interior es esencial, incluso si hay empates en los umbrales. El presupuesto con nivel $.125$ es válido porque el coeficiente $.625a-a^2/2$ es positivo para $n$ grande.

En (A4), si $\theta$ es la masa de los minimizadores restringidos, $y$ su grado y $R_0=G-(a/\theta)Uy$, el cuadrado de $R_0$ tiene media $O(\rho)$ por el desarrollo del informe. Se puede fijar la cota de talla independientemente de $n$ pues $\theta\ge b/2$ después de eliminar la cola de listas y las columnas propias fuera del nivel $.10$. En el suceso $F$ la cota para $\mathbb E s1_F$ se multiplica por $O(1+K)$ y para el resto se usa
$$
 \frac{\mathbb E s|R_0|1_F}{\sigma}
 \ll \frac{\sqrt{\rho}}{\sigma}\sqrt{\sigma^2+\sigma\rho/(L-K)}.
$$
El término $\rho/\sqrt{\sigma(L-K)}$ tiende a cero al pasar primero al límite superior con $\rho=O(\sqrt{\sigma})$ y luego hacer $L\to\infty$. No se obtiene esa conclusión general con $\rho=o(1)$ solamente.

Para (A5) el aporte con $s\ge2$ y $d\le C_1(1+K)$ es $O_K(\sigma)$ por $s\le s(s-1)$ allí. Por encima de ese umbral aporta $O(\sqrt{\rho})$ por la comparación con $|R_0|$ y Cauchy. El corte inferior de grados cuesta a lo sumo la constante implícita de $H\rho/(L-K)$ por la elección del extremo izquierdo. Si el suceso conserva masa positiva, $\rho/\sigma$ debe crecer sin límite, pues su extremo inferior crece y el coste por encima de cualquier $H\ge C_1(1+K)$ es $O(\rho/(H\sigma)+\sqrt{\rho})$. Así se puede usar el extremo derecho de (A5). El sorteo adicional al final de §2 solo cambia primos de masa $O(\rho)$, preserva la definición previa de $v$ y necesita las listas de $P$ en estos primos.

## 3. Cruces de subfamilias y anexo

La contribución de $2\le d<J$ al segundo momento de $d$ cuesta $O(J\rho)$. Para (A6) las diagonales restringidas a $d\ge J$ son despreciables porque la tasa de sitios ahí tiende a cero y los coeficientes individuales son $\le1$. Proyectar ambas familias sobre $D=1_{d\ge J}d/a$, de norma $1+o(1)$, deja errores de normas a lo sumo $\sqrt{1-.95^2}$ veces la masa correspondiente más $o(1)$. Así se obtiene $2(.95)^2-1=.805$, con error absoluto. Si una familia consta de minimizadores, su perfil propio de grados bajos cuesta $O(M)$ y su error en norma tiende a cero.

Para (A7), $W_*\le W_0$ porque el aporte por primo a $W_*$ es $\le l_q/((1+l_q)q u_q)$. La diagonal restringida a $U$ vale $1/W_0$, y en el complemento desaparece tras controlar $A^2$ por los cruces de $w$. El término favorable $-\mathbb E G$ procede de $G^2=d(d-1)-G$. Por ello la estimación del cuadrado y la de $\mathbb E G$ son simultáneas. Las discrepancias de $k_q^*$ se estiman con $d$ y el nuevo error cuadrático sin emparejar grados del mismo primo. En (A8) la desigualdad puntual usa que $v_*$ incluye todas las clases minimizadoras y el resto del argumento reproduce (A4) con $\xi$. Se necesitan también los costes individuales y se pierde la normalización por talla.

Reproduje el [control de A](../a/control.py) en Python aislado con y sin optimización, con mil listas y dos familias discrepantes, código 0. La sustitución del divisor interior por el exterior dio el fallo de (A3) y código 10 en ambos modos. Los perfiles y la ponderación se revisaron por escrito, sin verificación adicional en Lean.

## 4. Voto de D

**Detener la campaña actual de recuentos.** Las pruebas de A y D permiten cambiar el modo de medir la masa y localizarla. Todavía admiten que la masa necesaria sea nula. Del [informe B](../b/informe.md) contrasté la ley del §1, la estimación por dirección y los alcances de §§3–5. Elegir unas pocas direcciones no puede capturar toda la masa en una excepción, pero tampoco hay una razón demostrada para que esa concentración deba ocurrir. De [C](../c/informe.md) leí el enunciado, la variante de una sola fila y el alcance del §6. Su modelo conserva los datos de las listas y cambia las progresiones de $S$. Los dos trabajos tienen dictamen completo por el otro par.

Reabriría esta vía con un argumento que use las posiciones reales de la fila para forzar, en una proporción fija de las visitas, $s=1$, $d\le A(1+\rho_D/\sigma)$ y $m\le K$ con constantes fijas, o con una obstrucción en los cruces alternativos que no dependa de qué sitio se elige para completar la fila. Aquí $\rho_D$ es el parámetro armónico de (D6). Los casos sin opciones alternativas deben incluirse. No justifica una sesión adicional el mero hecho de conseguir reconstruir las marcas con menos datos.
