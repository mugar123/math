# B-213 · Revisión independiente, segunda fase

**Encargo.** Revisor independiente, copia `07b4d69…`, versiones 50/7/87. Leídas íntegras por su SHA‑256: guía, autoresearch, procedimiento, informe y verificador de B‑213, informe y verificador de B‑106, informe y verificador de B‑107, el dictamen de la primera fase, la respuesta del orquestador y `contraste.py`. No he ejecutado nada, no he abierto `aumento.json.xz`, `descenso.json.xz` ni `certificado.json.xz`, y no he visto la ronda 5. Las cifras de ejecución (eventos, cola, márgenes, coincidencia byte a byte de las búsquedas) son comprobaciones del orquestador que acepto como tales y no reproduzco; lo que sigue es juicio matemático sobre los argumentos y sobre el código como texto.

## H1 — Cerrado

La reparación del orquestador es correcta y es la buena. Para $y$ fijo, $f_y(x)=r^{-1}w((x-y)/r)$ tiene soporte de longitud $r$ y norma $\le B/r$; con paso $u>r$, a lo sumo un sumando de $\sum_j f_y(x+ju)$ es no nulo, luego la cota $B/r$ vale **antes** de promediar en $y$. Como $M_{w_h}(u)=\operatorname{ess\,sup}_x\frac1h\int_0^h\sum_j f_y(x+ju)\,dy$ (Tonelli, integrando no negativo), la cota se conserva. El contraejemplo del primer dictamen refuta sólo la frase del informe («solo entra un término» aplicado a $w_h$), no la desigualdad; y la vía alternativa por longitudes efectivas ($\le x$ y $\le h-x$) da lo mismo. Queda una tarea editorial: sustituir el párrafo. Requiere además fijar un representante acotado en todo punto, como señala la respuesta.

## H2 — Cerrado; la cola **no** sigue pendiente, y la normalización tampoco

Con el informe completo de B‑106 el reparo desaparece, y por un motivo más fuerte que el alegado: no hace falta ningún control genérico de cola, porque B‑106 §4 acota la suya explícitamente para su perfil. He rehecho ese §4 y lo doy por correcto:

- Separar $f(0)$ constante en $[0,1]$ y $F=f-f(0)$ extendida por cero. $F$ es continua ($F(0)=F(1)=0$) y $F\ge0$ porque $f(0)$ es el mínimo del perfil.
- Término constante: una progresión de paso $t$ contenida en $[0,1]$ tiene a lo sumo $\lceil 1/t\rceil$ puntos salvo en recíprocos; el exceso $f(0)(\lceil1/t\rceil-1/t)$ integrado en $(0,1/M)$ con $s=1/t$ da $\le f(0)\sum_{j\ge M}1/(2j^2)\le f(0)/(2(M-1))$. Correcto.
- Parte $F$: la suma de trapecios de la red completa es exactamente $t\sum_j F(x+jt)$; el defecto trapecio menos integral de una rampa unitaria a distancia $s$ es $s(t-s)/2\le t^2/8$; la suma de saltos positivos de pendiente es la mitad de la variación total porque las pendientes extremas son nulas. Resulta exceso $\le tR\sum|c_j|/16$ para toda fase, e integrado $R\sum|c_j|/(32M^2)$.
- La suma de ambas cotas es la fórmula del informe, y el verificador la añade al coste (no la omite).

Sobre la **normalización**, que era la otra mitad de la duda: he comprobado la consistencia de escalas en el barrido. Con $A=a_2/(2R)$, $T=Rt$ y la recta evaluada como $m/b$, la integral de un tramo es $\frac{2}{a_2}\cdot\frac{(md+n'b)(ad-bc)}{2(bd)^2}$, exactamente la expresión usada; la cola se multiplica por $1/A=2R/a_2$ en las mismas unidades $yy$; se resta una **cota inferior** de $\log M$ y se redondea cada fracción hacia arriba. Todas las direcciones son conservadoras.

Falta el eslabón conceptual, y también es correcto: el funcional de B‑106 domina al de B‑213. $M_f(t)$ es un supremo sobre fases de la suma de $f\ge0$ extendida por cero, que mayora el supremo esencial $M_w(t)$ de (2) de B‑213; por tanto $J(w)\ge J_0(w)$ y $C=\min J_0\le J_0(w)\le J(w)<C_+$. Basta un perfil, como dice la respuesta, y no se necesita ninguna identidad con la ronda 5.

El extremo inferior también queda en pie: la dualidad de B‑107 ($\int_{\delta_0}^1 M_w\ge B$ para todo $w\ge0$ de masa uno, por Fubini contra la medida de depósitos) más $D_w\ge0$ en $(0,\delta_0)$ dan $C\ge C_-$; y el paso de valores puntuales a supremo esencial por puntos de Lebesgue (§7.2 de B‑213) es válido porque las velocidades contabilizadas son no nulas, de modo que la preimagen en $t$ de un conjunto nulo es nula.

**Residuo menor, no bloqueante:** el argumento de cola usa $F\ge0$, es decir $f(0)=\min f$. En `DATA` se cumple (el valor en $0$, 715343, es el menor de la lista), pero el programa sólo comprueba no negatividad; conviene un control explícito de que el mínimo se alcanza en el extremo.

## H3 — Reparo válido, no subsanado; es límite de alcance, no error

Coincido con el orquestador: el $o(L^{-2})$ de (1)–(2) procede de (7), que es compacidad sin módulo, y no hay tasa. Añado una precisión que el primer dictamen no hizo y que acota el daño: la no efectividad afecta **sólo** a (1) y (2). La desigualdad (12) usa la mayoración de §5.2 contra un $w$ **fijo** y $J^\circ_{a_{1/L}}(w)\le C+K/L+2J_2(w)/L^2$, de modo que su estructura es efectiva salvo constantes del TNP; y (16) acota una constante variacional, ajena a cualquier tasa. La restricción que corresponde es textual: enunciar (1)–(2) como asintóticas sin $n_0$ asociado.

## H4 — Cerrado

La justificación añadida es correcta y es exactamente la que faltaba. Con $g=4{,}0870629\cdot10^{-4}$, de $8/(3g)>3^7>e^7$ se sigue $z^*=2\log((8/3)/g)>14$, y de $1920<2^{14}$ se sigue $\log(1/\delta_0)<14$, que es lo que legitima usar la cota constante $g$ en todo $[14,\infty)$. Con $z^*>14$ probado, la identidad $\int_{14}^\infty\min(g,(8/3)e^{-z/2})\,dz=g(z^*-12)$ es exacta y emplear una **cota superior** de $z^*$ es conservador. Verifiqué además el paso de (15) que el primer dictamen no desglosó: en $\int_0^{e^{-14}}(1-\ell/14)D_w$ el término $F(e^{-14})$ se cancela exactamente contra la integración por partes, y la parte negativa vale $-\frac1{14}\int_{14}^\infty F(e^{-z})dz$; de ahí $K\le14(C_+-m_-)+\text{cola}$. La dirección de las dos cotas (restar $C_+$ abajo, sumarlo arriba) es la correcta. Queda la recomendación de corregir `logs(...)[1]`→`[0]` en el verificador del autor, o declarar esa comprobación cubierta por `contraste.py`.

## H5 — No era defecto; sigue siendo etiquetado necesario

Se mantiene íntegro como descripción de alcance: ni `verificar.py` ni `contraste.py` demuestran §§2–6, el paso al límite ni $C_\pm$, que entran como literales. Lo que cambia es que ahora esos literales tienen respaldo documentado (B‑106 con su cola, B‑107 con su dualidad). La cadena es completa pero repartida entre tres certificados de cálculo y la prueba escrita, y conviene registrarlo así, no como un único `CONTROL_OK`.

## H6 — No es defecto; mejora abierta

La holgura del par 11/14 persiste. La sugerencia de certificar $m(\alpha)$ para varios $\alpha$ e intersecar semiplanos en $(J_0,J_1)$ con $C\in(C_-,C_+)$ sigue siendo la mejora barata; el estrechamiento de $C$ la condiciona.

## Afirmaciones pendientes de restringir e incorporación de (1), (2), (12) y (16)

Es correcto incorporarlas como prueba escrita, con tres etiquetas obligatorias: (1)–(2) son sobre la **relajación** $\varepsilon_n^*$, sin tasa, y su única transferencia al #688 es $\varepsilon_n\le\varepsilon_n^*$; (12) es una desigualdad **ponderada** válida para toda asignación fraccionaria, de la que se deduce el total bruto de huecos y nada por primo ni por posición; (16) es cota de $K$ sostenida por cálculo exacto comprobado por el orquestador, no formalizada.

Pendiente de restringir encuentro sólo una afirmación: «para $a=1$ recuperamos exactamente $C$ de la ronda 5» (§3), junto con la frase simétrica de B‑106 §2. Esa identidad no es verificable con las fuentes dadas y, según la propia respuesta, no se necesita; debe marcarse como observación o reformularse como coincidencia con el ínfimo truncado continuo. Secundariamente, el corolario de huecos de §6 sólo es utilizable instanciando $K<0{,}1267283$.

**Veredicto global.** H1, H2 y H4 cerrados; H3 vigente como limitación declarada; H5 y H6 como etiqueta y línea de mejora. No queda obstáculo para registrar §§1–6 y (16) como contribución verificada, con el alcance anterior.
