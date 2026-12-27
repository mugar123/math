# Repeated choices at the half-density endpoint

27 December 2026. A restricted case of [the orientation formulation](orientations.md). This is an exploratory argument.

Suppose the common law is uniform on a list of $N$ sets $S_1,\ldots,S_N\subseteq [r]$. Assume $\Pr(j\in U_i)=1/2$ for all $i,j$. If $r\ge 3$ this follows already from $\mathbb E|U_i|=r/2$, because $p_i+p_j\le1$ for each pair and equality must hold in every such inequality. Repetitions in the list are allowed. Take random indices $Y_i\in[N]$ with $U_i=S_{Y_i}$, uniform for each $i$. If necessary split repetitions uniformly. The joint law can be arbitrary.

**Proposition.** We have $r\le 3N/2+2$.

Write $h_j(y)=1_{j\in S_y}$. Since opposite arcs have total probability one, almost surely
$$
             h_j(Y_i)+h_i(Y_j)=1\qquad (i\ne j). \tag{1}
$$
We reason on this event. At most two vertices can choose the same $y$, since any two choosing it must have opposite bits at $y$. For $y\ne z$, let $d(y,z)=|S_y\triangle S_z|$. Among vertices with $Y_i\in\{y,z\}$ and $h_i(y)=h_i(z)$, there can be at most one with common bit zero and at most one with common bit one, again by (1). Taking expectations gives
$$
    \frac{2}{N}\bigl(r-d(y,z)\bigr)\le2,\qquad d(y,z)\ge r-N.
$$

Suppose $r>N$ and $r\ge3$. Take a realisation in which vertices $i,j$ choose the same index $y$. Set $D=\{z:h_i(z)\ne h_j(z)\}$. It contains $y$ and no other chosen index. In fact for $k\notin\{i,j\}$ equation (1) gives $h_i(Y_k)=1-h_k(y)=h_j(Y_k)$. Since at least $\lceil r/2\rceil$ indices were chosen,
$$
                   |D|\le N-\lceil r/2\rceil+1<N.
$$
There is a realisation with $Y_i\notin D$ by uniformity, so in particular $Y_i\ne Y_j$. In that realisation (1) gives, for $k\notin\{i,j\}$,
$$
            h_k(Y_i)\ne h_k(Y_j)\quad\Longleftrightarrow\quad Y_k\in D.
$$
At most two vertices choose any one index. Therefore
$$
 r-N\le d(Y_i,Y_j)\le 2 |D|+2\le 2N-r+4.
$$
This proves the claim. The cases omitted above satisfy it directly.

For arbitrary positive atom weights $\mu(y),\mu(z)$ the same two-column calculation gives $d(y,z)\ge r-2/(\mu(y)+\mu(z))$. The argument for the set $D$ uses the exact complement in (1). When neither arc occurs, equality of $Y_i,Y_j$ does not imply equality of $h_i,h_j$ at the other choices. This leaves the small-density question open.

## A small example

The following four equiprobable rounds use six vertices numbered from zero. The entry in each position is the subset of its out-neighbours, represented by an integer bit mask.

| Round | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 50 | 50 | 7 | 41 | 41 |
| 2 | 41 | 41 | 7 | 28 | 7 | 28 |
| 3 | 50 | 28 | 41 | 41 | 28 | 50 |
| 4 | 28 | 7 | 28 | 50 | 50 | 7 |

Every column uses the list $7,28,41,50$ once. Each bit occurs twice. Each off-diagonal pair of arcs sums to one in each round. Thus $r>N$ is possible at finite sizes. This one example does not give a series of unbounded sizes.

The search used [tournament_sat.py](../experiments/tournament_sat.py) with python-sat 1.9.dev27 (CaDiCaL 1.9.5). To rerun the search, use `python3 -B experiments/tournament_sat.py 6 4`. The [result](../outputs/tournament6.json) is a witness. Only satisfiable instances with a separately verifiable witness are used. The conflict budget can expire and the search can return UNKNOWN. To check the saved example without installing python-sat, run `python3 -B experiments/check_tournament.py`.
