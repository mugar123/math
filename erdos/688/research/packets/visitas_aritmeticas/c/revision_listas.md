# C revisa la síntesis de B y D

**Dictamen favorable a (I)** bajo el supuesto secuencial de fallo de (L), para entradas fijadas antes de muestrear. Es una restricción de lista en masa recíproca. No demuestra el fallo ni la validez de (L).

1. Usamos B §§1–2, SHA-256 `876d5d2cbb2c396fe0711dd8b9dde7759a5d9013f56e509657b167568886e948`, con $K=2$. Para cada trayectoria auténtica de $p$, basta restar del grado de la muestra de $P$ el indicador de que se incluyó $p$. El grado estimado procede de $P\setminus\{p\}$ y el grado completo vale $d-1$ en la trayectoria. Cada $p'\ne p$ toca a lo sumo un sitio porque $pp'r>n$. El tamaño sigue siendo $\gg n^{.1335}$ para $r$ en cualquiera de las dos familias. B (B4) permite la misma muestra para todas las trayectorias por unión de eventos. Las consultas adicionales con pesos $1/(pa_n)$ recuperan el perfil normalizado $h_r(b)$ a error uniforme $\le3/\log n$. Se permiten repeticiones y solapamientos con la muestra.
2. En $T$, $d1_{d\le3}D_T\le3(d+D_T-1)_+$ da un total $o(n)$. En $S$ el coste de los sitios con $D_T$ por debajo del corte del supuesto es $o(n/\log n)$. Por encima del corte $K_n\to\infty$ se pagan a lo sumo $3\sum D_T D_S/(K_n+1)=o(n/\log n)$. Al dividir por $na_n$ y por $s_T$ o $s_S$ respectivamente resulta $o(1)$. Así se excluye una fracción ponderada $o(1)$ de las columnas auténticas.
3. En las columnas admitidas $h_r(b)\le.1$. Los sitios de grado positivo hasta tres cuestan a lo sumo $.1na_n/r$ y los demás a lo sumo un cuarto de todas las incidencias, que suman $(a_n+o(1))n/r$ por el resto chino uniforme. Queda una media de $(d-1)_+$ de al menos $(.65-o(1))a_n$ en cada columna.

4. Escribamos $B=\sum |L_r|/r$ y $M$ para el número de listas satisfechas por el sitio aleatorio uniforme. Hay a lo sumo $2n^{.4975}B$ clases. Así $E M=B+O(n^{-.5025}B)$. Entre dos módulos distintos el error por par de clases es $\le1/n$ y las clases distintas de un mismo módulo no coinciden. Al restar $(E M)^2$ resulta $\mathrm{Var}(M)\le B+O(n^{-.005}B^2)$, pues si $B>0$ entonces $B\ge1/(2n^{.4975})$. Para $G=(d-1)_+$, $EG=o(1)$ y $EG^2\le E[d(d-1)]\le a_n^2+o(1)$. Así
$$
 ((.65-o(1))a_n B)^2\le\mathrm{Cov}(G,M)^2
 \le(a_n^2+o(1))(B+O(n^{-.005}B^2)).
$$
Como $a_n$ tiene límite positivo, el término cuadrático residual se absorbe y queda (I). Dividir por las masas respectivas da los dos tamaños medios anunciados. No hace falta independencia entre los sucesos de admisión de columnas.


**Alcance adicional.** Para cada $\delta>0$ fijado se puede reemplazar la cota de (I) por $1+\delta+o(1)$. Tomar $k\ge3$ fijo grande y $\eta>0$ fija pequeña de modo que $(1-2\eta-1/(k+1))^{-2}<1+\delta$ y el paréntesis sea positivo. En B usar $K=k-1$ y admitir columnas con perfil estimado $\le\eta$. Las excluidas tienen perfil verdadero $>\eta/2$ para $n$ grande, y en el punto 2 basta cambiar tres por $k$ en las cotas y en el indicador. En el punto 3 el perfil admitido vale a lo sumo $2\eta$ y se paga $1/(k+1)$ en los grados altos. El punto 4 concluye con el nuevo factor. El número de consultas conserva el orden para cada $\delta$ fijo. No se afirma uniformidad de sus constantes al reducir $\delta$.

Leí [la síntesis](../listas.md), SHA-256 `2e716c44bf1c83c4341f0a538a12cb2762492b1f6632890ccf00937da328c102`, y (D1) de [D](../d/informe.md), SHA-256 `5396d000161cacdecb478e8b66199fd26e203e88a24b5c488fe12d0de6aeb104`. Revisión escrita, sin comprobación en Lean.
