# Revisión independiente · B-121 "De una muestra a la cobertura con pérdida de raíz cuadrada"

Revisor: asiento de revisión ciega R121, familia Claude (Opus). Fecha: 2026-12-26.
Tiempo empleado: unos 50 minutos.

## Digest del paquete

- `SHA256SUMS` (fichero de manifiesto):
  `982f77d008922e7d338ca649e9806943628e9a1e47a4f07537fa75a0bb070368` — coincide con el digest indicado en el encargo.
- `sha256sum -c SHA256SUMS`: **OK** en los nueve ficheros listados.
- Ficheros revisados, con su hash del manifiesto:
  - `paquete/informe.md` `0d27f7800dd6f78cf3fcc6dc32ebfb82a06026cf692856d056f6abaa664f2461`
  - `paquete/verificar.py` `69722a5e00e869927c6e00ec16727f1a5f3291af7bbe591847e201b7106b2a45`
  - `paquete/gate0_receipt.json` `d5caed72d5d1f73b819f4d9beafd44697c9b931771f401b2886c4ecc187d12c2`
  - `enunciado.txt` `a01b12e14f5c57271b3a7d8f67d0237aaafde32aab37551e2a5c87cbe1bb0fb3`

Esta revisión cubre **exactamente** ese digest. No se transfiere a ninguna otra redacción.

## Entradas leídas

- `.agents/skills/blind-review/SKILL.md`.
- `.jobs/revision_muestreodenso/enunciado.txt` (enunciado Lean del catálogo, Erdős 688).
- `.jobs/revision_muestreodenso/paquete/informe.md`, `paquete/verificar.py`, `paquete/gate0_receipt.json`.

**Deliberadamente no leídos**, para preservar la independencia: `revision-2350.md` (parece una
revisión ajena o el veredicto del autor), `688_estado.txt`, `688.md`, `688_map.tsv`,
`195-serial.log`. El informe no invoca ningún resultado externo más allá del teorema de los
números primos y el producto de Mertens, de modo que la auditoría de citas externas se agota en
esos dos enunciados estándar, que sí comprobé en su uso concreto.

## Veredicto inicial

Registrado tras leer el enunciado del catálogo y el informe de principio a fin, y **antes** de
ejecutar ninguna comprobación propia o del paquete (2026-12-26, ~07:00 UTC):

> *La arquitectura es coherente y el balance $u=c/\sqrt{\log\log n}$ está bien motivado: el coste de
> información $\asymp CuQ\ell$ y el factor de supervivencia $\asymp u$ de la criba nueva se multiplican
> dando $Cu^2\ell=Cc^2$, constante. Los dos puntos donde esperaba encontrar el fallo son (a) la
> propagación de (3) a lo largo de las rondas, por el riesgo de circularidad entre el borrado auxiliar
> y la ley del estado, y (b) el control de momentos conjuntos del §4, por el tamaño de las sumas sobre
> primos frente a errores "despreciables". Veredicto provisional: probablemente correcto como esquema,
> con sospecha concentrada en (a).*

Tras las comprobaciones, (a) y (b) resultaron estar tratados correctamente; véase abajo.

## Control del paquete (Gate 0, re-ejecutado por el revisor)

Todo ejecutado desde `/tmp/rev121`, fuera del directorio del autor, con `python3 -I`.

| Control | Resultado |
|---|---|
| `verificar.py` (normal) | `CONTROL_OK cribas 15 ramas [...] consultas 2187 discrepancia_maxima 10360/89401` · código 0 |
| `verificar.py --self-test` | `VIOLATION: criba [1, 2] 1/5 64/225` · código 10 (negativo esperado, dispara) |
| `packet_gate.py run --script … --out … --timeout 10 --mem 2G` | `RESULT: PASS (0 error(s), 0 warning(s))` |
| `stdout_sha256` de mi recibo | `bfb672d52a017b030efa5acc9eb8f9013266df1779d5e8592434b9e0e47b7d2a` — **idéntico** al del recibo congelado |
| `script_sha256` de mi recibo | `69722a5e…6b2a45` — **idéntico** al del recibo congelado y al del manifiesto |
| `packet_gate.py check --packet-dir … --strict-warnings` | `RESULT: PASS (0 error(s), 0 warning(s))`; `constants` omitido (no suministrado) |

Mi recibo queda en `research/reviews/muestreodenso/recibo_revisor.json`. No se modificó nada del
paquete recibido.

Higiene del verificador: aritmética exacta con `Fraction`, sin paquetes externos, y las
comprobaciones usan `check()` con `SystemExit(10)` en vez de `assert`, por lo que `python -O` no
las desactiva. Correcto.

## Comprobaciones propias, independientes del verificador del autor

Escribí mi propio script (`/tmp/rev121/mio/chk.py`, no forma parte del paquete) y verifiqué por
enumeración exacta o por muestreo masivo, sin reutilizar código del autor:

1. **Momentos del inclinado.** Para varios $(s,t)$ racionales y varias filas, por enumeración exacta
   sobre $2^8$ estados: $\mathbb E Z_{p,R}=1$; $\mathbb E Z^2=K^{|R|}$ con
   $K=1+t^2s(1-s)/(1+ts)^2$; y $\mathbb E[Z\,\mathbf 1_{x\in U}]=sH$ con $H=(1+t)/(1+ts)$. Las tres
   identidades del §4 son exactas.
2. **Cota del segundo momento.** $t_j^2s_j(1-s_j)/(1+t_js_j)^2\le t_j^2s_j=T^2s\,2^{-j/3}\le 2T^2u$
   para todo $j$, usando $s\le2u$. Correcta y uniforme en la ronda.
3. **Desigualdad (4).** $(g_x-1/2)_+\le(h-D'_x)_+$ con $g_x=\prod(1-v)$ y $\sum v=\min(h,D'_x)$,
   $h=\log 2$: verificada en $2\cdot10^5$ configuraciones aleatorias. La demostración por
   $g_x\le e^{-\min(h,D'_x)}$ y $|{\rm d}e^{-t}/{\rm d}t|\le1$ es correcta.
4. **Supervivencia exactamente $\tfrac12(1+O(\Delta))$.** Con $\sum_p v_{p,x}\le h$ y $v_{p,x}\le\Delta$
   se tiene $g_x\ge \tfrac12(1-O(\Delta))$; comprobado numéricamente para $\Delta\in\{0.5,0.1,10^{-3}\}$.
   Esto es lo que hace que el factor por ronda sea $\min(g_x,1/2)=\tfrac12(1+O(\Delta))$ **uniforme en
   el estado**, que es el punto sobre el que descansa (3).
5. **Inclusión-exclusión por primo (§3).** Verifiqué en $3\cdot10^4$ configuraciones que
   $|\Pr(\text{ningún acierto en }A)-\prod_x(1-v_{p,x})|\le\sum_{\{x,y\}}(\Pr(\text{ambos})+v_{p,x}v_{p,y})$
   con el mecanismo real (una clase por primo más monedas de aceptación independientes).
6. **Descomposición de la pérdida por truncamiento y normalización.** Verifiqué en $2\cdot10^4$ casos
   que $\sum_R(w_RZ_R-P_R)\le\sum_R w_R(Z_R-M_p)_+ + (W_p-1)_+$, que es lo que permite estimar un
   objeto no polinómico con momentos de polinomios de coeficientes no negativos.
7. **Cota de Laplace del §1.** $\mathbb E e^{-|S\cap B|}=(1-\rho(1-e^{-1}))^{|B|}\le e^{-\rho(1-1/e)|B|}$.
   El margen efectivo es $\rho(1-1/e)-r=0.382\rho$ con $r=\rho/4$, de modo que
   $|B|\le(2.62/\rho)(D+\sum_{\rm cortos}k_p)$; la constante $4/\rho$ del informe es conservadora.
8. **Aritmética de constantes.** Para $\rho\in\{0.9,0.5,0.1,0.01\}$: $40Cc^2/\rho=0.0400$ exacto (el
   $0.04$ de (2)), $Tr/16=4$ exacto (la cota $H_j\lambda_jr\ge4$), $C\ge16(256/\rho)^2$, y el término
   extra de la variante 1, $4c/\rho$, está entre $1.2\cdot10^{-5}$ y $1.2\cdot10^{-4}$: el total
   $\approx0.0401$ queda muy por debajo de $1/3$.
9. **$\sum_{j\ge0}\lambda_j=0.6059<1$**, luego las etiquetas son una ley de probabilidad legítima con
   abstención.

## Lectura sección por sección

**§1 (separación de las decisiones adaptativas).** Correcto, y es la parte mejor construida.
Reconstruí los recuentos: $\sum_{z<p\le n}k_p\le 2Q(1+\log(n/z))+2Q$ por suma parcial con
$\pi(z)\le 2z/L$ (válido uniformemente en $n/L\le z\le n$ para $n$ grande, ya que
$\log z\ge L-\ell$ y $L>2\ell$), que da $O(Q\log\ell)$ para los cortos y $\le10Q\ell$ para los
intermedios. El coste del vector común es $\le\theta(n/L)(1+o(1))\sim Q\le 2Q$ por Chebyshev/PNT.
El bucle codicioso fija cada primo a lo sumo una vez, luego su coste total se acota por
$Cu\sum_{\rm interm}k_p$. La cadena Jensen+Laplace está bien orientada: $B$ es determinista una vez
fijado $F$, la cota $\mathbb E(|S\cap B|\mid F)\le r|B|+\sum_{\rm cortos}k_p$ usa sólo cota de la
unión sobre intermedios libres más una cota determinista de capacidad para los cortos, y la
desigualdad sin condicionar se evalúa en la ley original, que es donde la muestra es independiente.
No hay circularidad: en ningún momento se usa independencia de $S$ bajo $F$.

Caso extremo que probé: si el bucle codicioso fija **todos** los intermedios, entonces $V=\emptyset$,
$d_x\equiv0$, $B$ es todo lo no cubierto y el argumento sigue cerrando por (2). La prueba es robusta
en ese extremo.

**§2 (criba nueva, ecuación (3)).** $\Pr(A\subseteq U_0)=\prod_q(1-\nu_q/q)$ es exacto. El cociente
respecto a $s^{|A|}$ tiene logaritmo $\sum_q(m-\nu_q)/q+O(m^2\sum_q q^{-2})$; cada colisión se carga a
un par cuya diferencia no nula $<n$ admite a lo sumo $1/(au)$ primos $>n^{au}$, cada uno con
$1/q<n^{-au}$. Con $m\le 2(L+1)$ el error es $O(L^2\ell^{1/2}e^{-acL/\sqrt\ell})$, muy por debajo de
cualquier $L^{-A}$. La convención "despreciable $=O_A(L^{-A})$ admitiendo factores polinómicos en $L$"
es consistente con todos los usos posteriores, incluido el peor (multiplicar por $nJ(L+1)$, es decir
por $\approx QL^2J$, y pedir $o(Q)$).

**§3 (regla de ronda y conservación de (3)).** Es el punto crítico y está correctamente resuelto.
El cierre del argumento es que la probabilidad de supervivencia conjunta por ronda es
$2^{-|A|}\exp(O((|A|+1)^2\Delta))$ **uniformemente en todo estado $U_j\supseteq A$**; entonces (3)
se propaga por mera factorización, sin necesidad alguna de controlar el coste auxiliar, que se paga
aparte en el §4. El par tope/moneda auxiliar (tope $h=\log2$ por arriba, moneda $1-1/(2g_x)$ por
abajo) es exactamente lo que fuerza supervivencia $\min(g_x,1/2)=\tfrac12(1+O(\Delta))$ sea cual sea
el estado, incluido el estado degenerado $U_j=A$, donde los $Z$ son minúsculos, $D'_x\approx0$ y casi
todo el borrado es auxiliar: (3) sigue valiendo y el coste explota sólo en la contabilidad, no en la
ley. Las monedas auxiliares se cancelan al comparar con $\prod_x\min(g_x,1/2)$, como afirma el texto.
La cota de pares usa que a lo sumo un primo $>n/L$ divide una diferencia no nula $<n$ (porque
$pp'>n^2/L^2>n$), lo cual es correcto y se reutiliza bien en el §4.

**§4 (coste de las correcciones).** El lema de transferencia (esperanzas de polinomios de coeficientes
**no negativos** sobre $\le2(L+1)$ posiciones $\equiv$ modelo independiente, con error relativo
despreciable) es correcto y la hipótesis de no negatividad es necesaria y se respeta: $Z$ y $Z^2$ se
expanden con coeficientes no negativos y los objetos no polinómicos ($\min$, normalización) se
reducen antes a momentos, mediante $(z-M)_+\le z^2/M$ y Cauchy–Schwarz. El límite $2(L+1)$ es
justamente el necesario para productos de dos factores $Z$, y el que dos clases de primos distintos
por $x$ sólo se corten en $x$ es la razón de que los términos cruzados den $H_j^2$.
El emparejamiento diagonal $b_{p,x}^2e^{2T^2uk_p}\le b_{p,x}e^{-(C-2T^2)uk_p}$ es correcto y es el que
impide que $e^{2T^2uk_p}$ con $k_p\sim L$ se descontrole; requiere $C-2T^2=16+14T^2>0$, que se cumple
con $C=16(1+T^2)$. Para el truncamiento se necesita $C/2-2T^2=8+6T^2>0$, también correcto.
El encaje numérico $H_j\lambda_jr\ge Tr/16=4>h=\log2$ es exacto y deja holgura amplia.

**§5 (remate).** La contabilidad de lo pendiente es completa y no omite nada:
supervivientes de $B$ ($\le(0.04+o(1))Q$), $|U_J|=o(Q)$ y borrados auxiliares sin acierto ($o(Q)$).
Las demás posiciones quedan cubiertas por las clases fijadas, por la criba nueva o por un acierto
aceptado (y los aciertos ignorados sólo añaden cobertura gratuita). Con $(1/2+o(1))Q$ primos
$>n/2$ intactos y $<Q/3$ pendientes, la asignación uno a uno cierra. La elección de una realización
concreta es legítima por linealidad de la esperanza del total.

**§6, variante 1 (éxito $\exp(-Q\sqrt\ell)$).** Correcta: sólo cambia $D$, el término extra en (2) es
$4c/\rho$ y lo comprobé numéricamente ($\le1.2\cdot10^{-4}$). Obsérvese que el presupuesto codicioso
también es $\Theta(Q\sqrt\ell)$, de modo que $\exp(-Q\sqrt\ell)$ es el umbral natural de este método,
no una elección arbitraria.

**§6, variante 2 (criterio de exponente fijo).** Reconstruí cada sustitución y cierran:
$Cu_0\le\eta$ convierte la hipótesis de dispersión en (1); el factor extra $e^{-\ell^2}$ sustituye al
$e^{-Cu\ell^3}$ perdido al admitir filas cortas ($k_p\ge2$ cerca de $n/2$), dando
$\Delta=e^{-\ell^2/2}$, diagonales $\le e^{-\ell^2}$ y pérdida por truncamiento $\le e^{-\ell^2/2}$,
todos despreciables frente a $e^{-A\ell}$; $u_0\le1/(4T)$ da $t_js_j\le1/2$ y conserva $H_j\ge t_j/2$;
$u_0\le\rho/(100(K+3))$ deja $4u_0(K+2)/\rho<0.04$. La capacidad omitida de los primos $>n/2$ es
$\approx Q\le2Q$ y $|V|=O_\rho(Q\ell)$ por la misma suma parcial. Aquí desaparece el balance en
$\sqrt\ell$ porque ya no se paga el coste codicioso $CuQ\ell$: ése es, correctamente identificado, el
único obstáculo para el exponente fijo.

## Hallazgos

1. **[alcance]** El resultado es una **transferencia condicional** y puede ser vacío. Si
   $\epsilon_n\ll1/\sqrt{\log\log n}$, la hipótesis falla para todo $a$ fijo y el enunciado no dice
   nada para esos $n$. El informe lo reconoce ("La prueba tampoco da la existencia de las muestras
   admisibles de la hipótesis, ni decide el problema original"), pero conviene que cualquier texto
   derivado repita esa advertencia de forma destacada: nada aquí mejora de hecho la cota conocida
   $\epsilon_n\gg\log\log\log n/\log\log n$. Reparación: ninguna necesaria, sólo disciplina de
   redacción. (comprobado: sí)
2. **[redacción]** En el "Resultado", «admita … una cobertura» debería decir explícitamente
   «una cobertura **de los puntos muestreados**». El §1 lo deja claro, pero el enunciado aislado es
   ambiguo y podría leerse como cobertura de $[1,n]$, que lo haría trivial o falso. Reparación:
   una palabra. (comprobado: sí)
3. **[redacción/alcance]** «Queda abierta la pérdida constante» es correcto, pero merece señalarse
   cuán pequeña es $c$: para $\rho=1/2$, $c\approx1.1\cdot10^{-5}$. El enunciado es puramente
   asintótico y los umbrales de «$n$ suficientemente grande» no son efectivos (hacen falta al menos
   $\ell^3<L$, $t_Js_J=o(1)$ y $\ell$ grande para $H_j\lambda_jr\ge4$). No es un defecto de la prueba,
   sí una limitación del alcance. (comprobado: sí)
4. **[cosmético, evidencia]** El autotest negativo de `verificar.py` planta un único fallo (la
   independencia exacta en `sieve`). Los otros once puntos de `check` —`rama`, `coste`, `carga`, `B`,
   `Laplace`, `media`, `segundo`, `diagonal`, `cruzado`, `interseccion`, `recorte`, `auxiliar`,
   `inclusion`, `pares`— no tienen demostración de que disparen. Verifiqué por mi cuenta, con código
   propio, los correspondientes a momentos, recorte, auxiliar, inclusión-exclusión y Laplace, así que
   el riesgo real es bajo; aun así, un autotest con varios plantados seleccionables sería mejor
   evidencia. (reparación propuesta: `--self-test N`; comprobado: no la implementé, no me corresponde
   modificar el paquete)
5. **[cosmético]** En el régimen finito del control, `discrepancia_maxima` $=10360/89401\approx0.116$
   frente a una cota de pares del orden de $\binom{|A|}{2}\Delta(1+h)$ con $\Delta\approx1/2$: la
   comprobación confirma la **forma** de la desigualdad, no que el error sea pequeño. El informe ya
   dice que los ejemplos no certifican el paso asintótico; lo anoto para que nadie lea ese número
   como una medida de precisión. (comprobado: sí)

No encontré ningún **error**, **hueco** ni **contraejemplo** en la cadena matemática.

## Veredicto final

**Sin objeciones** al enunciado ni a la demostración tal como están escritos en el digest
`0d27f780…f2461` del informe, con las cinco observaciones de arriba, todas de alcance o de redacción.
«Sin objeciones» no es «correcto».

## Lo que no comprobé

- No desarrollé cada afirmación «despreciable» hasta una demostración escrita línea a línea; comprobé
  en cada caso la cota que la sostiene y que el margen frente a $L^{-A}$ es amplísimo
  ($e^{-\Omega(\ell^{5/2})}$ en el resultado principal, $e^{-\Omega(\ell^2)}$ en la variante 2), pero
  el informe es un texto condensado y una redacción completa podría revelar detalles que aquí quedan
  implícitos.
- No verifiqué la existencia de muestras admisibles para ningún $a$ fijo, ni que la hipótesis sea no
  vacía; es la laguna explícita del propio informe.
- No examiné prioridad ni trabajo previo (`688.md`, `688_map.tsv`), ni ninguna revisión ajena
  (`revision-2350.md`), ni el estado del proyecto, por independencia.
- No hay ninguna formalización en Lean asociada a este resultado en el paquete; no ejecuté `lean_gate`
  y nada de lo anterior se apoya en Lean. El `enunciado.txt` es el enunciado Lean del catálogo, con
  `sorry` en las cuatro declaraciones; no aporta ni resta nada a esta revisión.
- No comprobé la reproducibilidad del verificador en otra versión de Python ni fuera de este entorno.
