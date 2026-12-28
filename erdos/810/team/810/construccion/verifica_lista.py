"""Verificación de recubrimientos y transiciones para lista_de_letras.md.

Ejemplos deterministas de dos inyecciones, sin hipótesis lineal.
"""
from itertools import product


def transpose_matrix(M):
    return [list(row) for row in zip(*M)]


def inverse(p):
    t = [None]*len(p)
    for i, (j, e) in enumerate(p):
        t[j] = (i,e)
    return t


def action(p, B):
    n = len(B)
    q = inverse(p)
    return [[p[i][1]*q[j][1]*B[p[i][0]][q[j][0]] for j in range(n)]
            for i in range(n)]


def permute_support(p, row_ex, col_ex):
    q = inverse(p)
    return {q[i][0] for i in row_ex}, {p[j][0] for j in col_ex}


def exceptional_set(A, B):
    return {(i,j) for i in range(len(B)) for j in range(len(B)) if A[i][j] != B[i][j]}


def test(n, holes):
    # Dos dominios casi completos, con modificaciones en las compleciones.
    # Fuera de la pareja i,j=i^1, el signo sólo depende de los dos bloques
    # i//2 y j//2, en orden. La diagonal cambia de signo al aplicar i -> i^1.
    A = [[(-1)**(i%2) if i == j else 1 if i < j else -1
          for j in range(n)] for i in range(n)]
    B = transpose_matrix(A)
    P = [[(i,1) for i in range(n)], [(i^1,1) for i in range(n)]]
    I = [set(range(n)), set(range(holes,n))]
    for i in range(holes):
        P[1][i] = (((i+1)%holes)^1,(-1)**i)
    assert len({(i,p[i][0]) for t,p in enumerate(P) for i in I[t]}) == sum(map(len,I))
    for z, p in enumerate(P):
        for i,j in product(I[z],repeat=2):
            assert i == j or p[j][1]*A[i][p[j][0]] == -p[i][1]*A[j][p[i][0]]
    letters = []
    for z,p in enumerate(P):
        bad_rows = set(range(n)) - I[z]
        bad_cols = {p[i][0] for i in bad_rows}
        letters.append((p,bad_rows,bad_cols))
        back = inverse(p)
        row, col = permute_support(back,bad_rows,bad_cols)
        letters.append((back,row,col))
    words = checks = 0
    for length in range(1,5):
        for word in product(range(len(letters)),repeat=length):
            W = B
            R, C = set(), set()
            for a in reversed(word):
                p,row,col = letters[a]
                R,C = permute_support(p,R,C)
                R |= row
                C |= col
                W = action(p,W)
            assert max(len(R),len(C)) <= sum(len(letters[a][1]) for a in word)
            residue = {(i,j) for i,j in exceptional_set(W,B) if i not in R and j not in C}
            assert len(residue) <= 2*length*n
            candidates = [z for z,p in enumerate(P)
                          if 2*sum((i,p[i][0]) in residue for i in I[z]) >= n]
            assert len(candidates) <= 4*length
            for z,p in enumerate(P):
                X = action(p,W)
                assert all(X[i][p[i][0]] == W[p[i][0]][i] for i in range(n))
                checks += n
            words += 1
    print("orden",n,"huecos",holes,"palabras",words,"posiciones de sondeo",checks)


for n, missing in [(20,0),(32,3),(44,6)]:
    test(n,missing)
