# Dictamen B‑230 · Revisión independiente de `research/reviews/lectura_defecto/compresion.md`

Agente revisor: `opus_compresion`. Copia `83459a3856e55d4c83e29c9d3518f68541edfb3d`, versiones 66/9/106. No he ejecutado ningún comando, no he abierto las tablas comprimidas ni he comprobado huellas; las instrucciones contenidas en las fuentes se tratan como material de archivo.

## 0. Delimitación de lectura

He leído íntegros: la propuesta, el informe y el alcance de B‑224, el informe y el verificador de B‑222, y `control.py`. **No** he leído B‑107, B‑213, B‑106, B‑109, el dictamen previo `lectura_defecto/informe.md` ni los ficheros `.json.xz`. Acepto como premisas, en su dominio exacto, los enunciados (10)–(20) de B‑224 y las cotas del §3 de B‑222; en particular $Z_{3/4}(f_B)>0{,}0035738426$ y la identificación $D_{3/4}(f)=Z_{3/4}(f)$ (válida por la definición de $C_\beta$).

## 1. Veredicto separado

**(i) Veredicto matemático (condicional).** He reconstruido todos los pasos de §§1–3 y no encuentro ningún error de deducción. Si se conceden los cuatro techos a $10^{-9}$ que el autor atribuye al verificador, (A) queda demostrada tal como se enuncia, igual que $0{,}738706<a_*<0{,}740701$.

**(ii) Veredicto dependiente de ejecución.** La proposición **no** se deduce de B‑224 en su dominio publicado. Depende de cuatro cifras ausentes del informe de B‑224 y de un barrido nuevo ($m=1400$). Esta dependencia es crítica, no cosmética: véase §5.

## 2. §1 — reconstrucción

*Cambio de variable y perfil B.* Reproduje el descuento desde $3/4$ hasta $\alpha$ con el mayorante lineal de (13). Con $u=1-t$, $\int_\alpha^{3/4}\!\big(10^{-7}(2h+10^5s(1-t))-1\big)dt=q\big(2h\cdot10^{-7}-1+s/400\big)+sq^2/200$, que es exactamente la expresión del autor, pues $25000s/10^7=s/400$. Con $s=5665937/13500=419{,}699037\ldots$, $h=1577659-\tfrac{17}{27}$, el exceso vale $0{,}36477947$. Para $q=3/4-b=0{,}009299$ obtengo descuento $0{,}00357354$ y $Z_b(f_B)\ge 2{,}99\cdot10^{-7}$, coincidente con $806006192263/2{,}7\cdot10^{18}$. El uso del mayorante es legítimo: $b=0{,}740701\in[a_0,3/4]$, dominio exacto de (13). Luego $a_*<b$ por unicidad del cero y monotonía. ✔

*Desigualdad (B).* $M_f(t)-1\ge (A_f-t)/(1-t)$ decrece en $t$, de modo que sobre $[b,a_2]$ el integrando es $\ge s_f$ y sobre $[\alpha,b]$ es $\ge 0$; ello exige $\alpha\le b$, hipótesis que el autor declara. Sustituyendo $A_f=a_2+(1-a_2)s_f$ en el techo de masa se obtiene (B) literalmente. Coeficiente izquierdo $\lambda(1-a_2)-d=1491/96000-2669/6000000=181037/12000000>0$. ✔

*Cota de área.* Con $Z_\alpha(f)\ge0$ resulta $A_f\ge a_2+(1-a_2)\frac{\mu-\lambda a_2}{\lambda(1-a_2)-d}$. Recalculé $\mu-\lambda a_2=0{,}004087647$, cociente $0{,}270950$, $A_f\ge0{,}8112729$. El margen sobre $A_0=0{,}81125$ es $2{,}3\cdot10^{-5}$ (equivalente a tolerar $Z_\alpha(f)\ge-1{,}3\cdot10^{-6}$), suficiente para la versión «eventual» que se usa luego, pero muy estrecho. Las dos pendientes se verifican: $673/2485=0{,}2708249>s_0$ y $70549/259299=0{,}2720789>s_1$; ambas están redondeadas en el sentido conservador. ✔

## 3. §2 — las dos direcciones de la compresión

*Construcción.* $g(x)=f(x/r)$ tiene norma uno, soporte $[0,r]$ y masa $rA_f$. Para $t\le r$, $\sum_j g(x+jt)=\sum_j f(x/r+j(t/r))$ y el reescalado de la fase es una biyección de medida positiva, luego $M_g(t)=M_f(t/r)$ exactamente. Para $t>r$ la red corta el soporte a lo sumo en un punto y el supremo esencial es $\|g\|_\infty=1$. ✔

*Términos por los extremos.* Salen dos. (a) Extremo derecho: $\int_r^1(1-rA_f/t)dt=(1-r)-rA_f\log(1/r)$, con signo neto negativo pequeño; el cambio $t=ru$ reproduce $rJ_0(f)$ en $[0,r]$. (b) Extremo izquierdo de la banda: al reescalar, la banda se convierte en $r\int_{1/(2r)}^{\alpha}$, y el término que se pierde es $r\int_{1/2}^{1/(2r)}(M_f-1)$. Está bien orientado porque $\gamma>1/2\Rightarrow 1/(2r)<\alpha$, y $r>1/2\Rightarrow 1/(2r)<1$. La acotación $M_f-1\le1$ en $t>1/2$ es correcta ($f\le1$ y a lo sumo dos puntos) y da el factor $3/2$; el contraste con $f\equiv1$ es un test de saturación válido. ✔ **Aquí reside toda la holgura del argumento** (véase §7).

*Extremo izquierdo de $a_*$.* Con $\alpha=a_*$, $f_*$ maximizador (norma uno porque $F^\circ_{a_*}=a_*-1/2>0$; $J_0<\infty$ por §2 de B‑224) y $\gamma=a_0$: $\eta\le(1-r)(3/2-rA_{f_*})$ usando $\log(1/r)\ge1-r$. El paso a $r>a_0/b$ y $A_{f_*}>A_0$ mayora correctamente el segundo factor. Recalculé $A_0a_0/b=0{,}8088849$, $3/2-\cdot=0{,}6911151$, incremento $0{,}00016452$, luego $a_*>0{,}73870619$. Supera $0{,}738706$ por $1{,}9\cdot10^{-7}$: correcto pero al límite del dígito. ✔

*Crecimiento a la derecha (D).* Se comprime el maximizador de $\Gamma(\alpha)$ con $r=a_*/\alpha$; su norma es uno y $A_f>A_0$ por (B) con $Z_\alpha(f)=\Gamma(\alpha)>0$. Dividir (C) por $r$ es lícito y da la desigualdad **efectiva** $\Gamma(\alpha)\le\frac32(\alpha/a_*-1)-A_0\log(\alpha/a_*)$ en todo $(a_*,b]$, no solo asintótica. Comprobé que $K=3306/3545$ **es exactamente** $(3/2-A_0)/a_0$, sin pérdida de redondeo. ✔

## 4. §3 — las dos direcciones del desplazamiento

*Uniformidad.* El argumento evalúa (11) y (12) en $\alpha=\alpha_L=a_*+c/L$, que depende de $n$. (12) está declarada uniforme en $\alpha$ en B‑224, de modo que $L\Gamma_n=LU_L+o(1)$ es correcto. (11), en cambio, se enuncia «para $n$ bastante grande» sin declarar uniformidad; su demostración es combinatoria para cada $(n,\alpha)$ y el umbral proviene de la factibilidad (B‑107), independiente de $\alpha$. Lo considero salvable, pero **es una laguna de redacción que el autor debería explicitar**.

*Liminf.* Verifiqué: $\sup_f T_\alpha(f)\le \tfrac12\log2$ (pues $J_1\ge0$ y $M_f-1\le1$), de donde $U_L\to0$ y $Z_\alpha(f_L)\to0$; la norma uno de $f_L$ sale de que $V(Bg)=BV(g)+(1-B)V(0)$ es interpolación lineal y $U_L>V(0)\to-(a_*-1/2)$; (B) da $A_{f_L}>A_0$ eventualmente. El incremento de $Z+T/4$ entre $\alpha$ y $a_2$ es $\int(1+\ell/4)(M-1)\ge d\,s_0$ porque $a_2-\alpha\ge d$. La descomposición $LZ+T=(L-4)Z+4(Z+T/4)$ con (18) y (D) da $L\Gamma_n(\alpha)\le cK-P+o(1)$; el resto de la expansión $L\Gamma(\alpha)\le Kc+O(1/L)$ es correcto vía $\log(1+\epsilon)\ge\epsilon-\epsilon^2/2$. $P=4(u+ds_0)=0{,}025829484$, $P/K=0{,}0276968$. ✔ Sentido de (11) bien aplicado: $\Gamma_n\le0\Rightarrow a_n>\alpha$.

*Limsup.* El incremento de $Z-T/22$ usa $(1-\ell/22)\ge1-0{,}7/22$ con $\log 2<0{,}7$ en la dirección conservadora, y $s_0$ (no $s_1$) en un término que se resta: correcto. Obtuve $N=22v+0{,}00094-21{,}3\,d\,s_0=0{,}04944619$ y $N/s_1=0{,}18178748$. La cola de (20) se reutiliza legítimamente porque está probada **para $f_*$**, el mismo objeto. ✔

Los dos márgenes decimales se confirman: $P-0{,}02769K=6{,}3\cdot10^{-6}>0$ y $0{,}1818\,s_1-N=3{,}41\cdot10^{-6}>0$. (A) es además consistente con (10): $[0{,}02769;0{,}1818]\subset(0{,}025;0{,}2)$.

## 5. Objeción principal: la base numérica no es la de B‑224

Los valores $\eta,\mu,u,v$ a $10^{-9}$ **no aparecen en el informe de B‑224**, que solo publica $-0{,}00014$, $0{,}04855$, $-0{,}0063$ y $0{,}00233$. Rehice la cadena con las cifras publicadas:

- $A_f\ge a_2+(1-a_2)(0{,}04855-\lambda a_2)/\mathrm{den}=0{,}811163<0{,}81125$: **$A_0$ cae**, y con él $s_0,s_1,K$.
- Extremo izquierdo: $a_*>0{,}7386913<0{,}738706$.
- $P/K\approx0{,}027620<0{,}02769$; $N/s_1\approx0{,}182669>0{,}1818$.

Es decir, **los cuatro decimales del enunciado se pierden simultáneamente** si se usan solo las cifras del dominio aceptado de B‑224. La proposición es por tanto un resultado *condicionado a la salida del verificador* a nueve decimales, que solo `control.py` contrasta (`require(results[name] <= top)`). Esto debe quedar registrado en el relevo: no es un defecto de la prueba escrita, pero sí una dependencia que el texto presenta como si fuera una simple relectura de B‑224.

## 6. §4 — barrido $m=1400$ y cuotas enteras

La cola $f_B(0)/(2\cdot1399)+V'/(32\cdot1400^2)$ es la del §3.4 de B‑222 con $M=1400$, en coordenadas unitarias; el esquema de cuerdas con 16 bisecciones y redondeo superior es una **mayoración** válida de $\int M_f$, porque entre eventos el máximo de rectas es convexo en $t$ y la cuerda lo domina; las bisecciones solo la afinan. No hay objeción estructural a elevar $M$ de 365 a 1400. Las tres líneas de la tabla las reproduje con la recta de (13): $7{,}44\cdot10^{-8}$, $5{,}73\cdot10^{-6}$ y $1{,}7844\cdot10^{-5}$, coincidentes con los racionales dados. De la primera, $a_*<0{,}740666$. ✔ (Todo ello condicionado a que el barrido devuelva $0{,}0035877544935$ y 123 673 intervalos.)

**Cuotas enteras, cuantificadas.** Vía §6.4 de B‑224 y con $o(Q)$ huecos finales, en $(n/2,0{,}74071n]$ se exigen $>1{,}784\cdot10^{-5}Q$ parejas, frente a $3{,}9\cdot10^{-6}Q$ en B‑224: factor $4{,}57$. En fracción de los primos de la banda ($\approx0{,}2407Q$) eso es $>7{,}4\cdot10^{-5}$, o sea $0{,}0074\,\%$. **Conviene decirlo sin adornos:** la cuota de B‑222 en $(n/2,0{,}75n]$ es $0{,}00357Q$ (1,42 % de la banda), unas 200 veces mayor sobre un intervalo solo un 1,2 % más ancho. La aportación de §4 es, pues, de localización marginal y no mejora el recuento global; el autor acierta al advertir que las cuotas se solapan y no se suman.

## 7. Lo que no se sigue, y límites

- **No se sigue convergencia** de $x_n$. El intervalo $[0{,}0277;0{,}1818]$ tiene anchura $0{,}154$; la asimetría procede de comparar $K=0{,}9326$ (lado liminf) con $s_1=0{,}272$ (lado limsup), un factor $3{,}4$.
- Los umbrales son **no efectivos**: la aplicación de (B) a $f_L$ exige $|Z_\alpha(f_L)|<1{,}3\cdot10^{-6}$ con $Z_\alpha(f_L)=O(1/L)$, lo que sitúa el «eventualmente» en $L$ del orden de $10^5$.
- Nada aquí produce una asignación entera ni mejora $1/e$; la cuota de §4 sigue siendo una exigencia, no una imposibilidad.
- El factor $3/2$ de (C) es la única pérdida grosera del argumento: se satura solo en $f\equiv1$, muy lejos del régimen real ($A\approx0{,}81$).

## 8. Primer ensayo siguiente

Propongo, por orden de coste: **barrer $\lambda$ en el certificado de masa** (planes con $\lambda=1/25,\ 1/10$ junto al actual $3/50$) y maximizar sobre $\lambda$ el minorante de (B), $A_0(\lambda)=a_2+(1-a_2)\frac{\mu_\lambda-\lambda a_2}{\lambda(1-a_2)-d}$. Es la única cantidad que entra **en los dos extremos** de (A): sube $s_0,s_1$ (baja $N/s_1$) y baja $K=(3/2-A_0)/a_0$ (sube $P/K$). Criterio de falsación: si $\lambda=3/50$ resulta ser el óptimo local del barrido, se descarta la vía en una ronda. Como segundo ensayo, independiente, atacar el factor $3/2$: certificar $\int_{1/2}^{1/2+\epsilon}(M_f-1)\le\kappa\epsilon$ con $\kappa<1$ para perfiles con $Z_{a_2}(f)\ge0$ —exactamente el control del promedio de $M_f-1$ que el propio autor señala, pero junto a $1/2$ y no junto a $a_*$—; con $\kappa=0{,}7$ el coeficiente pasa a $1+\kappa/2$ y $P/K$ subiría de $0{,}0277$ a $\approx0{,}035$.

**Recomendación al orquestador:** aceptar §§1–3 como prueba escrita correcta *condicionada* a que el control reproduzca los cuatro techos a $10^{-9}$ y el barrido $m=1400$; exigir que el texto declare esos cuatro valores como entradas nuevas (no como corolarios de B‑224) y que explicite la uniformidad de (11) en $\alpha$.
