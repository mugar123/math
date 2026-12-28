# C revisa B · Muestreo e inversión con signos

**Dictamen favorable a (B1)–(B5), varios cortes y el adversario local.** Revisión íntegra de la prueba escrita de B-380 B, del 28 de diciembre de 2026. La estimación uniforme permite tomar el mínimo después de la muestra para cada entrada fijada. No da el signo de ese mínimo a la escala de (L). No ejecuté Lean.

| Fuente | SHA-256 |
| --- | --- |
| [Informe B](../b/informe.md) | `876d5d2cbb2c396fe0711dd8b9dde7759a5d9013f56e509657b167568886e948` |
| [Control B](../b/control.py) | `337764c5ffe6d4f9f262f054ee41e38fa0edb1a2049b7700cef9fc54debd10e4` |
| [B-379](../../contactos_consecutivos/informe.md) | `74a4c70d6a7d0cf1e69367fb26d2c8c555b2d0d84157030ee8823504b3629455` |

## Reconstrucción

Fijar $j\le d$ y condicionar el corte de Poisson a $L=l$ deja como factor, aparte de $\binom dj(1-t)^{d-j}$, la suma de coeficientes hasta $l$ de $(1-z)^{d-j}$. Para $d>j$ es $[z^l] (1-z)^{d-j-1}$. Para $d=j$ vale uno. Promediar da (B3), incluido el índice $d-j-1$. El coeficiente de $z^a$ de $(z-c)^ae^{cz}$ es $L_a(c^2)$. Con el peso gaussiano complejo, la norma al cuadrado de este producto es $e^{c^2}a!$ por traslación. Cauchy da el límite $e^{u/2}$ requerido. Las referencias históricas sobre suavizado son motivación. La prueba no depende de un teorema externo sobre especies.

La desigualdad $t^{-1}\le\log n$ y $2u/t=(\log n)/100$ controlan a la vez el sesgo y la amplitud. Para $K_*=o(\log n/\log\log n)$, $t\to0$ y el factor previo al exponencial vale $n^{o(1)}$. Cada primo de $T$ interviene en a lo sumo un sitio de una trayectoria fija porque $pqr>n$. Así hay independencia dentro de ella. El exponente de concentración conserva $.1335-2(.02)=.0935$ y admite la unión sobre todos los residuos, parejas y cortes. El muestreo de $P$ se aplica a los indicadores verdaderos normalizados, de media $rF_r(b)/(n s_P)$. Las $64\log^3 n$ extracciones dan probabilidad de error $\le 2n^{-8}$ por columna y corte. Al usar (B4) después se recupera $3/\log n$ en (B2). Sumar las desviaciones máximas cuesta $O(ns_Ps_S/\log n)$ por las estimaciones de B-379.


En (B5), al invertir en $l=K+1$ los errores se amplifican como máximo por $(2-t)^l$, admisible porque aquí $K$ queda fijo. Sustituir las medias ideales aporta $t^l-1$. El ejemplo de §3 respeta una clase por primo. Elegir $b_r$ por promedio limita tanto las incidencias iniciales como el número de primos inicialmente afectados a $O(n^{.4845})$ en total. Las exclusiones y asignaciones consumen $O(d\,n^{.4845})=o(\#T)$ primos. Reubicar los restantes afectados cuesta en conjunto con esas asignaciones $O(d\,n^{.9945})=o(n)$ incidencias. Se preserva una pérdida $o(n)$ si la había. En cada trayectoria la fracción de $X=K+1$ tiene orden $t^{(K+1)/2}$ y la concentración para indicadores sigue dominando cualquier potencia de $\log n$. Multiplicar por (B5) justifica la divergencia de la parte negativa en las trayectorias elegidas. La fracción de visitas controlada así puede tender a cero.

## Contrastes independientes

Reproduje `control.py` y `--self-test`, en ambos casos con `python3 -I -B` y añadiendo también `-O`. Hubo códigos 0 y 10, salidas idénticas entre modos y sin errores, con límites de siete segundos y 2 GiB. Las huellas de salida comienzan por `58516c8c14187d44` y `52d9609287bfcb68`.

Realicé otros dos controles finitos, fuera de las bandas asintóticas. Dejo los datos para reproducirlos.

1. En $n=1300$, $P=\{5,7\}$, $T=\{11,13,17,19,23\}$ y $S=\{29,31\}$, todas las clases de $P,T$ pasan por 137. Tomé $K=2,t=2/7,u=3/2$. En cada una de las 60 columnas sumé (B1) sobre las 32 subfamilias de $T$ con sus probabilidades exactas y sobre una extracción de $P$ con pesos $7/12,5/12$. La esperanza de $Z_r(b)$ como par de coeficientes de $1,e^{-u}$ coincidió siempre con $F_r(b)$ más los términos de (B3). En las columnas de 137, los pares fueron $(13,-8900625/1075648)$ y $(12,-8900625/1075648)$ respectivamente.
2. En $n=500000$, $P'=\{101,103\}$ con clases 1, $S'=\{1009,1013\}$ y $T$ los 122 primos entre 211 y 1008, tomé clases iniciales $\lfloor1000003/q\rfloor$ módulo $q$. Elegí el menor $b_r\ge0$ con suma inicial positiva y no superior a la media, respectivamente 2 y 0. Hubo 20 sitios y cuatro primos inicialmente incidentes. En orden creciente asigné a cada sitio los cuatro menores primos permitidos todavía libres. Un primo afectado sobrante pasó al menor resto que evita los 20 sitios. Recontar las clases dio grado cuatro en todos ellos.

Queda pendiente acotar la suma firmada sobre una fracción fija del peso de $S$. La prueba local impide sustituir automáticamente esa cuenta por cotas constantes de ambas partes en cada trayectoria.
