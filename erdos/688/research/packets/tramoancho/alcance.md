# B-111 · Cuantificadores en el tramo móvil

La [revisión independiente](../../reviews/primosextensos/informe.md) del [argumento escrito](informe.md) no encontró objeción de fondo. La duración registrada fue de 317 segundos. Se precisan los siguientes puntos.

* Las conclusiones se leen a lo largo de cada sucesión $(P_n,r_n)$ que satisfaga $n^a\le P_n=o(n/T)$ y $r_n\le K\ell/L$ con $a,K$ fijos positivos. Si $\sigma=o(1/\sqrt\ell)$, para cada $\omega>0$ fijo hay éxito con alta probabilidad por debajo de $e^\sigma(\log T+b_0)-\omega$ en $Lr$, e imposibilidad con alta probabilidad por encima de $e^\sigma(\log T+b_0)+\omega$. Se puede reducir $\omega$ por un factor fijo al aplicar el enunciado de la sección 1. No se da una velocidad para esa convergencia.
* En el §3 la expansión $\log(1-m/q)=-m/q+O(m^2/q^2)$ es uniforme porque $m/q\le R/P\to0$. La unión de cotas en el §2 solo tiene valor asintótico.
* El verificador local comprueba identidades finitas de muestreo. Ni ese cálculo ni las pruebas en Lean de otros módulos verifican los pasos analíticos.
* Para $P=n^a$ con $0<a<1$ fijo se mantienen dos condiciones suficientes diferentes. El umbral para este último régimen sigue abierto.
