# B-348 · Cuándo bastaría distinguir dos distribuciones en cada fila

Se adoptan los §§1–8 del [informe](informe.md) en la versión 43870f92dac4be510cc8fd36f06625357d7a3e16, con las precisiones del [dictamen independiente de Codex](../../reviews/lectura_variacion348/informe.md). Los programas [de autor](verificar.py) y [de revisión](../../reviews/lectura_variacion348/control.py) se han reproducido en ambos modos con sus controles negativos.

En las franjas explícitas (7e), las masas recíprocas límite cumplen $\pi_0=\alpha+\beta$ y $\alpha=\sqrt2\,\beta$. Sea $\bar\delta$ la fracción media de la fila de $p\in P$ donde llegan los visitantes de $A$ o $B$, y $\bar\Delta$ la media de la distancia de variación total entre sus dos distribuciones normalizadas de visitas. Se pondera por $1/(p s_P)$. Para la pérdida por sitio $w$ en la unión de las tres franjas se obtiene
$$
 \pi_0\bar\delta-o(1)\le w\le 3\pi_0\bar\delta+o(1),\qquad
 \bar\delta\le 2\alpha\sqrt{\bar\Delta}+o(1).
$$
Así basta una cota inferior uniforme positiva para la variación media. El tres ya se conoce por B-210 y B-275. En (7c), con razón de masas $7/10$, se obtiene $289/98$ en vez de tres. El detector de (7h) se calcula solo con las clases de $P$.

La recuperación de §1.3 usa el control de masa de (2), y el signo exacto requiere los dos totales de la fila. El recuento de §6.3 por clases de $P$ usa una regla prefijada para el filtro. La ampliación con filtro variable es un argumento adicional de la revisión. Las clases que ocultan la variación frente a las pruebas limitadas de §4 tienen pérdida positiva. Falta excluir las asignaciones de pérdida decreciente. La cota disponible para (32) supera el umbral que bastaría para esa exclusión.
