# B-106 · Definiciones y alcance del certificado

La [prueba escrita](informe.md) se sometió a [revisión entre familias](../../reviews/perfilnuevo/informe.md), que no encontró objeción al límite superior para el exponente ni a los dos umbrales racionales. La ejecución registrada por Orca duró 284 segundos. El revisor reprodujo el recibo del barrido exacto y lo contrastó mediante una integración independiente aproximada hasta un corte menor. La prueba no afirma optimalidad.

**Supremo fraccionario.** Se conserva la definición de $\varepsilon_n$, sustituyendo el requisito de una clase por primo por la existencia de distribuciones $\mu_p$ sobre las clases con $d_i\ge1$ para cada $i$. Si se añaden primos se conserva ese requisito, de modo que se puede aplicar la misma monotonía que para las clases enteras.

**Constante continua.** La [definición de la ronda 5](../../../concentracion/ronda5/capacidad_geometrica.md) es
$$
 C=\lim_{\delta\downarrow0}\big(B_\delta-\log(1/\delta)\big),
 \qquad B_\delta=\sup_\lambda\{b:D_\lambda\ge b\,dx\}.
$$
Aquí $\lambda$ es una medida sobre progresiones de paso $t\in[\delta,1]$ contenidas en $[0,1]$, con marginal $dt$ en $t$, y $D_\lambda$ integra la suma de las masas unidad sobre los términos de la progresión. La cota de B-106 para el problema discreto no depende de esta definición ni del intercambio de un límite con un ínfimo. Para el corolario $C\le J(w)$, observación que precisaba el revisor, basta integrar $w$ contra el requisito sobre $D_\lambda$ y usar $\int_\delta^1(M_w-1/t)\le J(w)$ porque el exceso es no negativo. El límite existe por la extensión con una fase uniforme en pasos más pequeños.

**Control adversario.** La alteración suprime la actualización del coeficiente de $T$ y conserva el cambio del término independiente. El control contra la suma directa detecta la diferencia. En la integral de la cola se excluyen los recíprocos de enteros al contar por el techo. Los valores en esos puntos aislados no alteran la integral.

**Búsqueda y auditoría.** El [generador](../../../concentracion/ronda15/busqueda/mixta.py) usa `OPENBLAS_NUM_THREADS=1 python3 mixta.py 10 1800 246 23000 2e-8` con la [malla](../../../concentracion/ronda15/busqueda/grid10.json). Es una optimización en coma flotante. La [tabla de la búsqueda](../../../concentracion/ronda15/busqueda/sol10.json) se redondeó a enteros a escala $10^5$ en posición y $10^7$ en peso. Para el verificador basta la biblioteca estándar de Python. El corte $M=1550$ en el barrido es independiente de la discretización usada en la búsqueda. La [deducción en Lean](../../../WeightedLimit.lean) parte de una cota sobre cada clase y una estimación asintótica de la suma de precios. Estas dos hipótesis tienen una prueba escrita para el perfil de B-106.

