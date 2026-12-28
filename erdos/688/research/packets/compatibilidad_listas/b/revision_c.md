# B-381 · Dictamen de B sobre las opciones relacionadas de C

**Favorable en el dominio enunciado.** Lectura independiente completa de [C, §§1–5](../c/informe.md) y su [control](../c/control.py) por B, Codex, 28 de diciembre de 2026. Base `b99d929d7d7b7311aa58db19475d794e4d03b882`, reserva `217c7e88673d2677272378cbdd69d0415924cb1a`, versiones 179/16/373. SHA-256 del informe `ac2a907d00df3570a7c9ed37bdeaa1e9c365bcf60e70a95c407a389a58454c7d` y del control `28d494c229ec857da9c1068afd5019b3c75637e6454fb8308fb8b1bf823c131e`. Es una prueba escrita. Continúa abierta (L).

## Contraste

* **(C3).** Sea $N_B=\sum |B_q|$. En la expansión del cuadrado, la suma de los errores por extremos de intervalos es a lo sumo $(\#P+aN_B/\beta)^2/n\ll n^{-.005}$ para $\beta>0$. Las diagonales sustraídas tienen signo favorable. Para $d\le H$ la pérdida del producto es a lo sumo $dM_B$, y para $d>H$ a lo sumo $dM_B/H+G$. Esto confirma los dos recortes incluso cuando $\beta$ tiende a cero.
* **(C1)–(C2).** Con $k=700$ y la media en el primer cuarto de C, escribo $U_i=U(x+ih)$ y análogamente $G_i$. Para $i\ne j$ se tiene
$$
 E_x U_i U_j \le 5w+O(n^{-.262})+\tfrac52(i-j)^2R_h .
$$
En efecto, restar $E_x G_iG_j$ de $E_x d_i d_j$ da una cota superior. Por polarización, las diagonales restadas $\sum p^{-2}$ se cancelan. El término de igual primo del producto desplazado cuesta $O(n^{-.368})$ por la divisibilidad de $(i-j)h$. La pérdida de cada segundo momento es $\le5w$ y el telescopado da el término final. Así Bonferroni exige
$$
 1\ge k a-O_k(w+n^{-.262})-\tfrac52\,\frac{k^2(k^2-1)}{12}R_h.
$$
Como $ka\to700\log(369/368)>1$, la separación es uniforme. El signo del desplazamiento conserva $J_{B'}(x+h)=J_B(x)$ y el solapamiento basta para cobrar (C3) dos veces con factor dos. Se absorben los errores y $O(1/H)$ antes de multiplicar por $\beta$.

* **Muestra (§3).** Comprobé la carga (D1) de B-380 D y el argumento exponencial de B-380 B §2. Como $pp'q>n$, cada etiqueta $p'$ distinta de $p$ puede aparecer en un solo sitio de la trayectoria. Por ello los indicadores son independientes entre sitios, y en cada uno el número de etiquetas de partida tras omitir $p$ es $d-1$. Chebyshev deja $O(1/(tH))$ tanto por debajo de $H$ como por encima de $4H$. La unión de errores entre trayectorias y después entre columnas es válida para los datos fijados antes de los sorteos. Interpreto el último recorte $H/\log n\to\infty$ para $S$ por separado, con $d/\log n\to\infty$ en probabilidad de visitas. Para $T$ no se deduce ese ritmo de la mera pérdida $o(n)$.
* **Obstrucciones (§4).** Las tres diferencias $h,n\pm h$ son no nulas y aportan a lo sumo dos primos cada una. En la barrera polinómica, el entero $F(x,y)$ no nulo admite $O(1)$ divisores de $P$ y la elección de $y$ es común a cada $(r,x)$, como exige B-380 C §1. En los ceros no horizontales, dividir el número de valores por la longitud de cada trayectoria cuesta $O(pr/n)+o(1)=o(1)$. Hay $O(1)$ raíces horizontales en total. Eliminar $O(1)$ etiquetas compartidas cuesta $o(1)$ incluso en $S$. Entonces $\sum_y\sqrt{\rho_y}\le1+o(1)$ sobre esas raíces, suficiente para la desigualdad afirmada.
* **Mapas afines (§5).** Si $(z-u)x-v=z^m k$, entonces $(z-u)x_j=v+u^j z^{m-j}k$ es divisible por $z-u$ porque $u\equiv z\bmod(z-u)$. La progresión inicial de longitud $\gg n$ permite todos los pasos firmados, invertibles para primos suficientemente grandes. La diagonal excepcional exige el punto fijo módulo $p$, ya que $u^l-z^l\ne0$ es fijo para $1\le l\le699$. Reconstruí su coste a partir de $E[d_0(d-1)]$, acotado por $2w+(\#P)^2/n$ y equivalente a $a\sum_{p\ \mathrm{excepcional}}1/p+o(1)$ en sentido aditivo. Se recupera la separación con constantes dependientes de $u,z,\delta$. Quedan fuera las reflexiones.

## Ejecuciones

En la reserva pasaron `git diff --check`, `python3 -B tools/check_public.py` (3399 archivos) y `python3 -B research/packets/visitas_aritmeticas/comprobar.py` (siete controles en cuatro modos). Con `python3 -I -B` sobre `c/control.py` con y sin `-O`, obtuve `CONTROL_OK comparaciones 30 trayectorias 300` y código 0. Añadir `--self-test` produjo `VIOLATION: orientación de la segunda lista` y código 10. Cotejé los pasajes citados de B-380 y la comparación histórica con B-211 (20), sin hacer otra auditoría integral de esos paquetes. No ejecuté Lean.

Como contraste propio del §5, en cuatro afinidades y cinco pasos, fuera de las bandas y sin pretensión asintótica, obtuve `CONTROL_OK 2762 124290`. El siguiente bloque se ejecuta por entrada estándar con `python3 -B -`, también añadiendo `-O` antes del guion. Colocar `--self-test` después del guion cambia el signo de $v$ en la imagen modular y da `VIOLATION: clase afín` con código 10 en ambos modos.

~~~python
import sys
n, m = 5**7, 5
N = C = 0
for u, z in ((-2, 3), (2, 1), (1, 2), (-3, 2)):
    v = (z-u)*(n//2) + 1
    for x in range((v*pow(z-u, -1, z**m)) % (z**m) or z**m, n+1, z**m):
        if 4*abs((z-u)*x-v)*max(z**m, abs(u)**m) > n*abs(z-u)*z**m:
            continue
        N += 1
        Y = [x]
        for j in range(m):
            a, b = divmod(u*Y[-1]+v, z)
            if b or not 1 <= a <= n:
                print("VIOLATION: iteración")
                sys.exit(10)
            for q in (109, 113, 127):
                v0 = -v if "--self-test" in sys.argv else v
                if a % q != ((u*(Y[-1] % q)+v0)*pow(z, -1, q)) % q:
                    print("VIOLATION: clase afín")
                    sys.exit(10)
            for p in (101, 103, 107):
                for anterior in Y:
                    C += 1
                    if ((anterior-a) % p == 0) != (((z-u)*a-v) % p == 0):
                        print("VIOLATION: diagonal")
                        sys.exit(10)
            Y.append(a)
print("CONTROL_OK", N, C)
~~~

**Límite.** El primer obstáculo posterior es justificar una relación común para una masa suficiente de opciones distintas. El número de alternativas por sí solo no fuerza esa relación. El §4 da una prueba de control para cualquier propuesta de ese tipo.
