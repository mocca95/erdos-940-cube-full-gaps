# Opposite density behaviour with the same large-multiplicity asymptotics

Tony Montero Canete · Research draft for external review · 23 December 2026

## 1. Statement

Use $A=\mathcal F_3$, $R_D,N_D,M,\Phi,\tau$ as in [profile.md](profile.md) and [obstruction.md](obstruction.md). Assume weak Bombieri–Lang over the rationals throughout. This note gives a second comparison sequence for Erdős 940.

**Theorem.** There is a strictly increasing map $f:A\to\mathbb N$, $f(a)=a+o(a^{2/3})$, $f(a)\ge a$, with $D=f(A)$ satisfying properties 1, 3 and 4 of [obstruction.md](obstruction.md), for which the support of $R_D$ has **positive upper density**. In fact for arbitrarily large $B$ the set of numbers
$$
 G(x)= f(x_1^3)+2f(x_2^3)+4f(x_3^3),\qquad B\le x_i<2B,
$$
has $\gg B^3$ distinct values.

In particular both comparison maps have $o(a^{2/3})$ displacements, eventual agreement with the original sequence modulo each fixed modulus, and commutation with each fixed cube-full multiplier outside a set of relative density zero. They preserve the same asymptotic profile at all power thresholds up to $o_\delta(X^{1/3}/T)$, the normalized maximum, the sharp order of the deletion cost, and the weighted, pointwise and hyperplane upper bounds of property 4. One comparison sequence has density-zero sumset and the other does not. This proves an insufficiency of those data. Neither construction is an example of a different sequence of genuine cube-full summands.

## 2. A counting estimate at the spacing of cubes

Write $F(x)=x_1^3+2x_2^3+4x_3^3$ and $C=F(x)-F(y)$. Two elementary facts will be used with moduli fixed before letting $B$ grow.

**Thin interval.** For any fixed $c>0$, any fixed integer $Q\ge1$ and any one residue vector modulo $Q$, the count in $[B,2B)^6$ with $|C|\le c B^2$ is at most
$$
 C_0 c B^5/Q^6 + o_{Q,c}(B^5) \tag{1}
$$
with an absolute $C_0$.

Fix the last four coordinates other than $x_1,x_2$. With $W=F(y)-4x_3^3$, a solution requires $z=(W-2x_2^3)^{1/3}$ to belong to $[B/2,3B]$ for large $B$, and $|x_1-z|\le4c$. The range of $x_2$ with this restriction on $z$ is an interval. There $z''=-4x_2/z^2-8x_2^4/z^5$, so $|z''|\asymp 1/B$. On the progression $x_2\equiv r_2\bmod Q$, $(z-r_1)/Q$ is equidistributed modulo one with discrepancy $o_Q(B)$ in unnormalized counts, uniformly in $W$. Indeed for each fixed nonzero Fourier index the phase as a function of the progression index has monotone first derivative of bounded size and second derivative comparable in absolute value to $1/B$ with constants depending on the index and $Q$. Remove those intervals where the first derivative is within $B^{-1/3}$ of an integer, costing $O_Q(B^{2/3})$ terms for a fixed index. On each remaining interval the first derivative test bounds the exponential sum by $O(B^{1/3})$. Approximation of interval indicators from above and below by trigonometric polynomials gives the assertion.

Counting integers within $4c/Q$ of $(z-r_1)/Q$ now gives at most $8c B/Q^2+o_{Q,c}(B)$ pairs. The periodic counting function has integral $8c/Q$ and only finitely many discontinuities. The other coordinates give at most $(B/Q+1)^4$ choices. Multiplication gives $8c B^5/Q^6+o_{Q,c}(B^5)$, proving (1).

**Congruences.** Uniformly for every $M_0\ge1$,
$$
 M_0^{-6}\#\{(x,y)\bmod M_0:C\equiv0\bmod M_0\}\ll M_0^{-1}. \tag{2}
$$
By CRT it suffices to bound the local count normalized by $p^{5e}$ by $1+O(p^{-2})$ for $p>3$ and by a constant for $p=2,3$, uniformly in $e\ge1$. At $p>3$ the nonzero frequencies modulo $p$ have each of the six cubic sums bounded by $2\sqrt p$ by the cubic Gauss sum bound (expand the number of cube roots by characters of order three). Orthogonality gives $p^5+O(p^3)$ solutions. All solutions with at least one unit coordinate lift nonsingularly. At $p=2,3$ these primitive solutions are $O(p^{5e})$ by fixing the other five variables and solving for a unit. In each nonzero residue class modulo $p$, $v_p(u^3-v^3)=v_p(u-v)+v_p(3)$ for distinct units in the class, and the coefficient has bounded valuation. The imprimitive part after division of all coordinates by $p$ costs $p^{-3}$ times the normalized count at exponent $e-3$ for $e\ge3$, with exponent zero interpreted as one. For $e=1,2$ it is $p^{6(e-1)-5e}=p^{e-6}$. This proves (2).

## 3. Windows and the order of the map

Let $j$ tend through the positive integers. Use $P$ as in Section 2 of [obstruction.md](obstruction.md), and leave every member of $P$ fixed. Let $v_j(a)$ be the whole part supported on primes at most $j$. Choose increasing $V_j\ge j$ with
$$
 \#\{a\in A(X):v_j(a)>V_j/j\}\le X^{1/3}/j
$$
for every $X$, as in that note. Take successively very large integers $B_j$, writing $B=B_j$, $S=S_j=B_j^3$, $V=V_j$, $M_0=j!$ at a given step. Require $S_j\ge S_{j-1}^{10+j}$, $V_j j!\le S_j^{1/j}$, and disjoint, increasingly separated intervals
$$
 I_j=[S_j/V_j,8V_j S_j].
$$
We will specify further conditions requiring only that $B_j$ be sufficiently large for fixed $j$ and previous choices.

Stage $j$ acts only on
$$
 a=v u,\quad v=v_j(a)\le V,\quad S/V\le u\le8S .
$$
Thus $a\in I_j$. In addition to $P$, leave fixed every $a\in A$ with a distinct neighbour in $A$ within $a^{2/3}/j$ at this stage. All other eligible $a$ are sent to
$$
 f(a)=a+v\,\xi_{c(u)},\qquad
 \xi_i\in M_0\mathbb Z\cap[0,H],\qquad H=B^2/(j V^2), \tag{3}
$$
where $c(u)$ is a colour. Other elements are fixed. Since $vH\le a^{2/3}/j$, the map is strictly increasing with the claimed displacement. Every stage is finite, proving eventual agreement for each fixed modulus.

Here is the sparsity fact about neighbours used below. The number of $a\in A(X)$ with a distinct neighbour at distance $\le\epsilon a^{2/3}$ has upper limit after division by $X^{1/3}$ tending to zero as $\epsilon\downarrow0$. It suffices to count elements with a close **adjacent** neighbour, so a discarded neighbour can affect at most two retained elements. In $a=d x^3$, first restrict both residual coefficients $d,d'$ to a fixed finite set. The cost of the tail up to $2X$ is arbitrarily small on this scale by convergence of $\sum d^{-1/3}$. For equal coefficients successive cubes are separated by a fixed positive multiple of $a^{2/3}$. For distinct coefficients closeness implies that $(d/d')^{1/3} x$ is within $O_{d,d'}(\epsilon)$ of an integer. The coefficient is irrational by uniqueness of the decomposition, so equidistribution of irrational rotations proves the claim. In particular with $\epsilon=1/j$ the normalized counts tend to zero jointly as $X,j\to\infty$, by monotonicity in $\epsilon$.

For fixed $k\in A$, $f(ka)=k f(a)$ except for $o(X^{1/3})$ elements $a\in A(X)$. To see this, take the last interval with lower endpoint $\le kX$. Its index $j$ tends to infinity, and all earlier intervals up to their upper endpoints contribute $o(X^{1/3})$ by the separation. At this last stage discard $a$ with $v_j(a)>V_j/j$ and those with $a$ or $ka$ protected by either test, at cost $o(X^{1/3})$. Once $j\ge k$, $v_j(ka)=k v_j(a)\le V_j$. The two cofactors $u$ agree, making both choices eligible together or neither. This proves property 1.

## 4. Selecting each finite stage

Work on the cube $[B,2B)^3$. Keep primitive triples ($\gcd(x_1,x_2,x_3)=1$) for which the three cubes are eligible and unprotected, with the three cofactors $u$ distinct. This leaves $(1/\zeta(3)+o(1))B^3$ triples as $j$ tends to infinity and $B_j$ is sufficiently large, by Möbius inversion for primitive triples and Section 3, since $x^3\in[S,8S)$ automatically has cofactor in the stated interval if $v\le V$. Equal cofactors for two roots cost $O_V(B^2)$ triples by fixing the first root and the second small part.

Let $E_F(B)$ be the count of ordered pairs in this cube with $C=0$, including the diagonal. By Theorem 10 in [energy.tex](energy.tex), $E_F(B)\ll_\varepsilon B^{3+\varepsilon}$. Choose
$$
 L_j=\left\lceil j!\, V_j^2 + E_F(B)/B^3\right\rceil .
$$
Require $V_j L_j\le S_j^{1/j^2}$ for large $j$, possible by the subpower bound and fixed $j$. Colour every eligible cofactor independently and uniformly with $L_j$ colours. Independently of the colouring, choose the $L_j$ variables $\xi_i$ independently and uniformly from the progression in (3).

We bound the expected number of equal $G$ values on ordered pairs of retained triples by $O(B^3)$, with an absolute constant for all sufficiently large $j$. Write the difference as $C+\sum d_i\xi_i$.

* On the diagonal this is immediate. For any distinct pair the formal linear form before identifying colours, indexed by the cofactors, is nonzero. Indeed each cofactor occurs at most once on each side. Equality of corresponding coefficients would require equality of the weights $1,2,4$ by valuations modulo three at two, since each $v$ here is a cube. It would then require identical roots.
* If two distinct cofactors among the six share a colour, an event of probability $O(1/L_j)$, collapse to the zero form matters only on $C=0$. This costs $O(E_F(B)/L_j)$. For a nonzero form, conditioning on all but one variable gives probability $O(M_0/H)$, and necessarily $|C|\le14 V H$. By (1) with modulus one the total for this case is $O(M_0 V B^3/L_j)+o_j(B^3)$. Here and below $o_j$ means a limit with $j$ fixed and $B\to\infty$.
* Suppose distinct cofactors have distinct colours but a cofactor occurs on both sides. For fixed $j$, the condition $|C|\le14VH$ allows $O_j(B^4)$ such pairs. Fix the two positions sharing the cofactor. Once the first root is known, the other has $O_j(1)$ possibilities. Fix three more roots and use spacing of consecutive cubes to leave $O_j(1)$ choices for the last. The nonzero form costs probability $O(M_0/H)$, giving $o_j(B^3)$.
* The remaining pairs have six distinct cofactors and six distinct colours. Write $D_0=\max_i |d_i|$ and $g=\gcd_i |d_i|$ over the six nonzero coefficients. Then $g\le4$, since on the first side each $v_i$ divides $x_i^3$ and the triple is primitive. Conditioning modulo $D_0$ after dividing the equation by $M_0$ gives probability $O(M_0/(D_0 H))$ for equality. In detail the five variables other than a largest-coefficient variable, divided by $M_0$, are asymptotically uniform modulo $D_0$ for fixed $j$. Their linear combination hits any given residue with probability at most $2g/D_0$ for sufficiently large $B$, by counting the fibres of the group homomorphism. The last variable is then prescribed exactly. We also need $M_0\mid C$ and $|C|\le6D_0H$.

For the last case partition by the six root residues modulo a fixed common multiple $Q$ of $M_0$ and sufficiently high powers of the primes up to $j$. These residues determine $v_i$ whenever $v_i\le V$, and detect larger parts by truncating the valuation at the first exponent already exceeding $V$. Thus on contributing classes $D_0$ is fixed. Apply (1) with $c=6D_0H/B^2$. Multiplication of $O(cB^5/Q^6)$ and its error by the probability bound gives $O(M_0 B^3/Q^6)+o_j(B^3)$ per class. By (2) there are $O(Q^6/M_0)$ contributing classes. This completes the expectation estimate.

**A second requirement on the random choices.** Consider all original levels
$$
 m\le S^{11/10},\qquad M(m)\ge S^{3/20}.
$$
Their number is $O(S^{11/30-3/20})$ by summing $O(S^{11/30}/M^2)$ over half-integers $M$ in the range, using Section 5 of [profile.md](profile.md). Require that two **distinct** such levels cannot coincide after adding to each a sum of at most three shifts $v\xi_i$ of this stage, including the empty sum, with integers $1\le v\le V$. The number of pairs of shift expressions is $S^{o(1)}$ as $j\to\infty$ by the choice of $L_j$. For each pair, coincidence is impossible for identical formal linear parts and otherwise costs $O(M_0/H)=S^{-2/3+o(1)}$. The union bound gives probability $o(1)$ since $2(11/30-3/20)<2/3$.

**Controlling the splitting of one source.** Increase $B_j$ so that $V_j^5\le\log\log(S_j/V_j)$. Require distinct formal sums of at most three shifts $v\xi_i$ of the stage to take distinct values, viewing them as linear forms in the $\xi_i$. This includes the empty sum. The same probability estimate without the factor for pairs of source levels suffices.

For every $m\le S^j$ take the main ordered tuples from Section 1 of [profile.md](profile.md) at $m$. Group by the number $r=1,2,3$ of distinct cofactors of entries satisfying this stage's window conditions and neither protection test. Ignore the group with zero such cofactors. A protected entry never counts toward $r$, even if it shares a cofactor with a moving one. Write $N_r$ for the group size. Membership is settled before colouring. For any prescribed set of at most three colours require that the number of tuples in this group whose $r$ cofactors all have colours in the prescribed set be
$$
 \ll N_r/L_j^r+S^{1/j}. \tag{3a}
$$
This holds simultaneously with probability tending to one. Indeed each given cofactor occurs in $O(V)$ main tuples at the level $m$. There are at most $V$ possible original entries $vu$, and fixing an entry gives only a bounded number of parameters in the three nonconstant polynomials in the displayed family, including permutations. Join two tuples when they share an eligible cofactor. This graph has maximum degree $O(V)$, so greedily partition it into $O(V)$ independent classes. Within each class of size $n_0$ the indicators are independent and have probability at most $(3/L_j)^r$. For their sum $Y$, $\mathbb E\exp(Y)\le\exp((e-1)n_0(3/L_j)^r)$. Thus except with probability at most $\exp(-S^{1/(2j)})$ the sum is at most twice its indicated mean bound $n_0(3/L_j)^r$ plus $S^{1/(2j)}$. The union bound over $O(S^j V(1+L_j)^3)$ choices suffices by taking $S$ sufficiently large. Sum over classes, using $V\le S^{1/j^2}$.

Choose $B_j$ large enough for all the preceding estimates for fixed $j$, with the total of the fixed-$j$ error terms in the expectation at most $B_j^3$. For large $j$, by Markov's inequality we can meet all additional requirements and keep the number of ordered pairs with equal values $O(B_j^3)$ simultaneously. Omit finitely many initial stages. By Cauchy–Schwarz this gives $\gg B_j^3$ distinct values of $G$. By property 1 already proved, for all but $o(B_j^3)$ triples
$$
 8G(x)=f(8x_1^3)+f(16x_2^3)+f(32x_3^3),
$$
since $8,16,32$ are in $A$. The values lie in an interval of length $O(B_j^3)$ starting at zero. This proves positive upper density.

## 5. Transfer of the estimates

Let $\mathcal D(X)=\{f(a)-a:a\in A(X)\}\cup\{0\}$. Then $|\mathcal D(X)|=X^{o(1)}$. Indeed a stage contributes at most $V_j L_j$ new shifts, and only stages with $S_j/V_j\le X$ occur. For any fixed exponent the bound follows by first discarding finitely many stages and then summing over the rapidly separated scales. The same holds for sums of at most three shifts, denoted by $\mathcal D_3(X)$. Thus property 4 follows verbatim by grouping shifts as in Section 5 of [obstruction.md](obstruction.md), using their number in place of their size. Likewise applying $f$ to the retained set of (5) of [profile.md](profile.md) proves the same assertion on $D$.

**Profile.** Write $U=L(X)=\log\log(X+e^e)$. For original levels $m\le X$ with $R_A(m)\ge X^{\delta/2}$ a fixed integer $C_1$ depending on $\delta$ satisfies $C_1m\in A$, by the reduction in Section 2 of [profile.md](profile.md), including the explicit family for which $8m\in A$ whenever $M(m)>0$. Among these levels, the number of pairs of distinct sources whose translates by members of $\mathcal D_3(X)$ meet is $X^{o(1)}$ or less, by Corollary 6 of [energy.tex](energy.tex) at the $X^{o(1)}$ possible nonzero differences multiplied by $C_1$. Thus, except at $O_\varepsilon(X^\varepsilon)$ outputs, at most one such source contributes. Together the smaller sources give $X^{\delta/2+o(1)}$ per output.

For any fixed $\epsilon>0$ the number of outputs up to $X$ receiving $\ge\epsilon T$ moved tuples with $T\ge X^\delta$ is $o_\delta(X^{1/3}/T)$ if $T\ll X^{1/6}$, with the convergence allowed to depend on $\epsilon$. To prove it, the nonmain tuples from a single large source can contribute this much only if $E(m)\gg_\epsilon T$. By (1) of [profile.md](profile.md) even counting all their translates costs $O_{\delta,\epsilon}(X^{1/3+o(1)}/T^2)$. It remains to count moved main tuples from a single source, allowing many different outputs from that source.

For any $1\le W\le m$, the number of main tuples at $m$ with an entry at most $W$ is $O(1+W^{1/6})$. The distinguished first entry is at least the sixth power of the positive parameter index. The plus term is at least $m/2$. For the minus term, $1-z-z^2\gg\tau-z$ on $[0,\tau]$, so the number is $O(1+M(m)(W/m)^{1/3})=O(1+W^{1/6})$. This also gives $O(1+W^{1/6})$ for $W>m$ by the total main count.

Consequently tuples with any entry $\le X^\delta$ are negligible at threshold $\epsilon T$. For the others there is at most one stage capable of moving any entry at all, since at most one $I_j$ meets $[X^\delta,X]$ for sufficiently large $X$ by the growing separation. When it exists $j\to\infty$, $X^{\delta/2}\le S_j\le X^{1+o(1)}$, so $X\le S_j^j$ and $S_j^{1/j}=X^{o(1)}$. If the source has any main tuples with a moving entry at this stage and $M(m)\ge X^{\delta/2}$, Section 2 of [obstruction.md](obstruction.md) gives $N_r\ll_\delta M(m)/U$ for each $r$, since a tuple entirely inside $P$ cannot move. Smaller $M$ give too few tuples.

Fix $r$. Each formal shift has support on at most three colours, with all coefficients positive on its support. By uniqueness of formal shifts and (3a), an output can receive at most
$$
 O_\delta(M(m)/(U L_j^r)+S_j^{1/j})
$$
tuples of this group from a fixed source, when we count just tuples with all entries larger than $X^\delta$. There are $O((V_j L_j)^r)$ possible formal shifts for the group, since each of the $r$ cofactors contributes a coefficient at most $3V_j$. To supply $\gg_\epsilon T$ tuples to any output requires $M(m)\gg_{\epsilon,\delta} T U L_j^r$. By the direct count of $M$ this costs at most
$$
 O_{\epsilon,\delta}\left(\frac{X^{1/3}}{T U L_j^r}(V_j L_j)^r\right)
 =o_{\epsilon,\delta}(X^{1/3}/T)
$$
outputs, since $V_j^5\le U$. This proves the claimed bound on incoming moved tuples. For outgoing tuples the zero-shift argument of [obstruction.md, Section 4](obstruction.md) applies directly to the same $P$. The same threshold comparison there gives property 3 for $N_D$ when $T\ll X^{1/6}$.

**At the maximum scale.** At any output $n$ all nonmain contributions total $O(n^{1/7+o(1)})$ by Theorem 9 and Section 9 of [energy.tex](energy.tex) and the number of shifts. For main contributions let $j$ be the last stage with $S_j/V_j\le n$. If $n>S_j^{11/10}$, any incoming moved tuple has an entry at most $8V_j S_j$, so their number over all sources is at most $n^{5/33+o(1)}$ by the small-entry estimate. Otherwise moved tuples involving an earlier stage contribute at most $n^{o(1)}$ by the same estimate with $8V_{j-1}S_{j-1}$. Among contributions with no earlier shift, those from sources with $M(m)<S_j^{3/20}$ number at most $n^{3/20+o(1)}$ in total. The second requirement of Section 4 permits at most one other source, since $m\le n\le S_j^{11/10}$. In particular, with at most one source excepted, all moved main tuples arriving at $n$ number $O(n^{0.156})$ for large $n$. The one source contributes $o(n^{1/6})$ moved tuples by protection of $P$, using the trivial bound for small $M(m)$ and the claim of Section 2 of [obstruction.md](obstruction.md) otherwise. The same protection bounds the main tuples leaving $n$. This proves the asserted pointwise formula and maximum, and settles the tail for $T$ larger than a sufficiently large constant times $X^{1/6}$.

**Deletion.** The lower bound from [obstruction.md](obstruction.md) uses only protection of $P$ and injectivity. For the upper bound consider only original levels $m\le X$ and remove only images at most $X$. First remove the images of the distinguished entries of all main tuples at sources $M(m)\ge T/24$ and an entry of all nonmain tuples at $E(m)\ge T/4$. The cost $O_\delta(X^{1/3}/T)$ was proved there. Each source now has fewer than $T/4$ main and $T/4$ nonmain tuples.

If $T\ge X^{0.16}$, at each output, aside from unchanged main tuples and at most one source of moved main tuples, all contributions are $O(X^{0.156}+X^{1/7+o(1)})=o(T)$ by the preceding argument. Thus the remaining count is below $T$. For $T<X^{0.16}$ use the coincident translates estimate at the start of this section. The exceptional $O_\varepsilon(X^\varepsilon)$ outputs involve at most $X^{o(1)}$ sources each. Delete one entry from every remaining tuple at those outputs at cost $O_\varepsilon(TX^\varepsilon)$, after adjusting the exponent, which is $O(X^{1/3}/T)$ for small enough $\varepsilon$. Elsewhere at most one source with $R_A(m)\ge X^{\delta/2}$ contributes, and all others together give $o(T)$. This proves the theorem.

The positive conclusion here is about a comparison sequence. It uses independent changes at a large number of arguments. No such freedom has been shown for the actual cubes or cube-full integers. This draft was developed with OpenAI Codex.
