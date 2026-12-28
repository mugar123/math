# Swapping a sample of rows and columns

28 December 2026. Working note on two attempts to change the density in problem 810.

## An induced matching on pairs of samples

Use the [permutation completion](reflections.md). The resulting board has sides $X,Y$ of size $N$, a set $A$ of occupied positions and a family of bijections $p_i:X\to Y$. An occupied cell of colour $i$ has the form $(x,p_i x)$. In particular
$$
     A\cap R_i A=M_i,\qquad
     R_i(x,y)=(p_i^{-1}y,p_i x),\qquad M_i\subseteq\operatorname{Fix}R_i .
$$
Here $M_i$ is the set of occupied cells of colour $i$. Set $s_i=|M_i|$.

For integers $1\le a,b\le N$ and $N\ge2$ construct a bipartite graph with
$$
       M=(N)_a(N)_b,\qquad (N)_k=N(N-1)\cdots(N-k+1),
$$
vertices on each side. A left vertex is an ordered list of $a$ distinct rows and an ordered list of $b$ distinct columns. A right vertex uses $a$ distinct columns and $b$ distinct rows, in this order. A slot $(j,k)$ reads the cell in row $x_j$ and column $y_k$ on the left. On the right it reads the cell in column $v_j$ and row $u_k$. Mark a slot on either side if its cell is occupied and its colour occurs exactly once in the sample.

When slot $(j,k)$ is marked on the left with colour $i$, join to the right vertex
$$
             v_h=p_i x_h,\qquad u_l=p_i^{-1} y_l .
$$
Use the slot as the label of the edge. The displayed operation applies $R_i$ to every sampled cell. It fixes the marked cell and all cells on the graph of $p_i$ in either direction. The chosen slot is therefore marked on the right, and the same slot uniquely recovers the left vertex. Every other slot occupied on the left has become empty on the right. Thus the endpoints have exactly one mark in common. This proves simplicity, and proves that the edges with each fixed label are an induced matching. An additional edge between endpoints of a matching could only bear its own label, which would violate the matching property.

By symmetry the $ab$ matchings have equal size $s$. Conditional on a particular cell of colour $i$ being sampled in slot $(j,k)$, a different occurrence of $i$ must be in one of the $(a-1)(b-1)$ slots in different rows and columns. Each of these has probability $(s_i-1)/(N-1)^2$ of such an occurrence. A union bound gives
$$
 \frac{|A|}{N^2}
       -\frac{(a-1)(b-1)}{N^2(N-1)^2}\sum_i s_i(s_i-1)
 \ \le\ \frac{s}{M}\ \le\ \frac{|A|}{N^2}.
$$
There is also an exact inclusion-exclusion formula
$$
 \frac{s}{M}=\frac1{N^2}\sum_{i:s_i>0}s_i
 \sum_{h=0}^{\min(a-1,b-1,s_i-1)} (-1)^h\binom{s_i-1}{h}
         \frac{(a-1)_h(b-1)_h}{(N-1)_h^2} .
$$
For each choice of $h$ further edges of the colour, the sampled lists must contain all $h$ of their row indices and all $h$ of their column indices. The two inclusions are independent when the original slot is fixed.

## Why the number of labels matters

For $a=b=k$ and $k^2=o(N)$ the loss in $s/M$ is $o(1)$, but the number of labels is only $k^2$ while $\log M$ has order $k\log N$. The triangle removal lemma applied to the induced matchings would require a number of labels comparable to $M$ to give a contradiction at arbitrary fixed positive density.

Even the more precise estimate for induced matchings of size $M/2$ on two parts of size $M$ does not directly apply to smaller densities. See [Jin, Xiao, Li and Xiao](https://arxiv.org/abs/2612.34390), Theorem 1.1 and the construction references in their introduction. For fixed small $\epsilon>0$ the cited examples with matching size $\lfloor(1/2-\epsilon)M\rfloor$ admit more matchings than any fixed power of $\log M$. Our matchings have extra structure. Given the two entries of a marked slot, the action is the same bijection on all sampled rows and its inverse on all sampled columns. An argument using only the ordinary parameters misses this.

## Trying to reduce the size of the sides

There is a tempting construction on a much smaller set of columns. Suppose that the original board has $n$ rows and columns and consists of $m$ disjoint perfect matchings $p_i$, with all full rectangles rainbow. Write $T$ for its array of colours. Fix a row $x$ and remove its $m$ occupied columns. Index a new board by $i$ and the remaining $n-m$ columns. In row $i$ place an entry at $p_i u$ whenever $u\ne x$ and $(u,p_i x)$ is occupied. These columns really are outside the neighbourhood of $x$ by the rule for the two edges of colour $i$. Each row has $m-1$ entries. If the original density tends to $p\in(0,1)$, the new density tends to $p/(1-p)$.

We tried labelling this entry by $u$, or by $T(u,p_i x)$. Both rules fail on the same board. In indices starting at zero, take $x=0$ and use the four permutations
$$
\begin{array}{rrrrrrrrrr}
0&1&2&3&4&5&6&7&8&9\\
1&8&7&6&5&3&2&9&0&4\\
2&7&5&4&1&0&9&3&6&8\\
3&2&4&9&6&8&0&5&7&1 .
\end{array}
$$
Under the first rule the rectangle with rows $0,3$ and columns $5,8$ has entries $(5,8;7,5)$ in row order. Under the second rule rows $2,3$ and columns $5,9$ give $(0,1;2,0)$. Each has a repeated diagonal. This example only rules out those two direct labellings. The construction also requires perfect matchings in the original table.

## Finite check

Run `python3 -B experiments/probe_matchings.py` from the directory of problem 810. The [program](../experiments/probe_matchings.py) checks every rectangle of the given example and enumerates pairs of samples on this board, a restriction of it and a cyclic board. The [counts](../outputs/probe-matchings.txt) are finite checks.
