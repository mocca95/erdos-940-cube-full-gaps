# How little a cubic sumset can change before density information is lost

Tony Montero Canete · Research draft for external review · 23 December 2026

## 1. Scope

Write $A=\mathcal F_3$ for the cube-full positive integers, including 1. Put $A(X)=A\cap[1,X]$. For any set $D$ of positive integers, let $R_D(n)$ count ordered representations of $n$ by **one, two or three** elements of $D$, allowing repetitions. Write $N_D(X,T)=\#\{1\le n\le X:R_D(n)\ge T\}$. Denote by $M(n)$ the explicit function from [Section 7 of the multiplicity manuscript](energy.tex), and put $\tau=(\sqrt5-1)/2$.

Assume weak Bombieri–Lang over the rationals throughout. We use the results in [energy.tex](energy.tex), [profile.md](profile.md) and [slices.md](slices.md) as lemmas. The starting idea of compressing sums by a small, congruence-preserving perturbation is due to the [metric coefficients note of Plasma AI](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_940/metric_coefficients.md). Here the domain is the whole cube-full sequence. The new issue is to retain the arithmetic statistics of its high multiplicities, even the leading term at the maximum scale.

**Proposition.** Given any nondecreasing function $\omega(t)\ge1$ tending to infinity, there is a strictly increasing integer map $f:A\to\mathbb N$, with $a\le f(a)\le a+\omega(a)$, having all the following properties. Put $D=f(A)$.

1. For each fixed modulus $m$, $f(a)\equiv a\bmod m$ for all sufficiently large $a\in A$. For each fixed $k\in A$,
$$
 \#\{a\in A(X): f(ka)\ne k f(a)\}=o(X^{1/3}).
$$
2. The support of $R_D$ has natural density zero. In fact for **every** fixed triple of positive rational coefficients, the set of values of the corresponding linear form on $D^3$ up to $X$ has size $o(X)$.
3. With the same explicit function $\Phi$ as in [the distribution theorem](profile.md), for each $0<\delta<1/6$ and uniformly for $T\ge X^\delta$,
$$
 N_D(X,T)=X^{1/6}\Phi\left(\frac{T}{6\tau X^{1/6}}\right)+o_\delta(X^{1/3}/T).
$$
Moreover $R_D(n)=6\lfloor\tau M(n)\rfloor+o(n^{1/6})$ and $\limsup R_D(n)n^{-1/6}=6\tau/16^{1/6}$. The sharp order of the deletion cost (4) and the existence of a single subset in (5) of that note both hold with $D$ in place of $A$.
4. The weighted critical estimate of [Theorem 2](energy.tex) holds on $D(X)$ for $r=3$ with the same exponents. For $G(x)=f(x_1^3)+2f(x_2^3)+4f(x_3^3)$ on $[1,B]^3\cap\mathbb Z^3$, every fibre has size $O_\varepsilon(B^\varepsilon)$, and for every rational affine hyperplane $H\subset\mathbb A^6$ and integer $m$,
$$
 \#\{(x,y)\in H:x\ne y,\ G(x)-G(y)=m\}\ll_\varepsilon B^{2+\varepsilon}.
$$

This proposition is a limitation on a collection of estimates. It is not a counterexample to Erdős 940. The map can move a cube-full integer to an integer that is not cube-full. Nor do we claim that the sharper remainder $O(n^{1/7})$ in the original maximum formula is preserved.

## 2. A sparse set of summands carrying the extreme values

Use $L(t)=\log\log(t+e^e)$ and let $\nu(b)$ count the distinct prime divisors $p>5$ of $b$ with $(5/p)=1$. Protect a set $P$ of elements $b\in A$ consisting of those satisfying at least one of
$$
 \nu(b)\ge \tfrac34 L(b),\qquad
  j^4\mid b\text{ for some integer }j\ge \log(2b).
$$
We will keep these summands unchanged.

First $|P\cap[1,X]|=o(X^{1/3})$. To see this, write $b=d x^3$ in the canonical decomposition with each positive prime exponent of $d$ equal to 4 or 5. The sum of $d^{-1/3}$ over the permitted $d$ converges, so one may fix $d$ and then remove the tail. For fixed $d$, the normal order of $\nu(x)$ is $\tfrac12\log\log x$. Indeed on $x\le U$ the contribution of primes up to $U^{1/4}$ has mean $\tfrac12\log\log U+O(1)$ and variance $O(\log\log U)$ by counting divisibilities and using Mertens' theorem in the classes $1,4\bmod 5$. Larger primes contribute at most four. The $O_d(1)$ extra primes and the change from $x$ to $d x^3$ do not affect the conclusion. For the last condition put $w=\prod_{p\mid dx}p^{\lfloor v_p(dx)/2\rfloor}$. If $j^4\mid d x^3$, then for each $p\mid j$ we have $h=v_p(dx)\ge 4v_p(j)/3$, hence $h\ge2$ and $\lfloor h/2\rfloor\ge h/3$. Thus $w\ge j^{4/9}$ and $w^2\mid dx$. The fraction of $x\le U$ for which some such $j\ge J$ exists is at most $d\sum_{w\ge J^{4/9}} w^{-2}$. Let $J$ tend to infinity.

**Claim.** For each fixed $\eta>0$, whenever $M=M(n)\ge n^\eta$, all but $O_\eta(M/L(n))$ of the $6\lfloor\tau M\rfloor$ ordered triples from the degree-six curve in [Theorem 9](energy.tex) have all three entries in $P$.

Take the positive parameters $z=j/M$ with $1\le j<\tau M$ and all permutations. The first entry $n j^6/M^6$ is divisible by $j^6$ since $n/M^6$ is an integer, also when $M$ is half-integral. Exclude at most $O(\log(2n))$ small $j$. For the other two put $D_0=2M\in\mathbb N$. Their expressions are
$$
 \frac{n}{2D_0^6}(D_0^2\pm2D_0 j-4j^2)^3 .
$$
The coefficient is integral away from 2. For each sign count the divisibilities of the parenthesis by split primes
$$
 (\log n)^2<p\le n^{\eta/4},\qquad p\nmid 10D_0 .
$$
For each of these primes there are exactly two distinct roots modulo $p$ because the discriminant is $20D_0^2$. Over the indicated interval of $j$, the mean of this count is
$$
 2\sum_p 1/p + O(n^{\eta/4}/M)
 = L(n)+O_\eta(1+\log\log\log n)
$$
for large $n$. Primes dividing $D_0$ in this range cost $O(1)$ since $D_0\ll n^{1/6}$. The variance is $O_\eta(L(n))$ by CRT for distinct primes, since the total counting error for pairs in the normalized second moment is $O(n^{\eta/2}/M)$, and the error in squaring the mean is negligible. By Chebyshev and a union bound, except for $O_\eta(M/L(n))$ choices both counts are at least $\tfrac34 L(n)$. This suffices since the entries are at most $n$. The claim follows. In particular any map fixing $P$ retains this many of the original explicit representations.

## 3. Construction

Put $H(t)=\min(\omega(t),L(t)^{1/4})$. In addition to $P$, protect every $a\in A$ with a distinct $a'\in A$ satisfying $|a'-a|\le H(a)$. These extra points up to $X$ number $O_\varepsilon(X^\varepsilon)$ for every $\varepsilon>0$, by [Corollary 6](energy.tex) for nonzero differences of square-full numbers, applied at height $2X$ and summed over $O(H(X))$ differences. Denote the union of the protected sets by $P^*$.

Choose increasing primes $p_j>j+1$ for $j\ge1$. For $a\in A$ denote by $v_j(a)$ its entire part supported on primes at most $j$. Choose fixed bounds $V_j$ so large that uniformly in $X\ge1$,
$$
 \#\{a\in A(X):v_j(a)>V_j/j\}\le X^{1/3}/j .
$$
Indeed, the bound $|A(Y)|\ll Y^{1/3}$ and the convergent sum of $v^{-1/3}$ over integers supported on these finitely many primes give this by separating $a=v u$. Both factors are cube-full. Choose increasing integers $U_j>j$ tending to infinity so fast that
$$
 H(U_j)\ge V_j j!\,p_j p_{j+1}.
$$
Require also that for all $X\ge U_j$, the count of integers up to $X$ with all prime factors below $U_{j-1}$ is at most $X^{1/3}/j$, for $j\ge2$. This is possible since the prime set is fixed at that step and the count is polylogarithmic in $X$.

Set $f(a)=a$ if $a\in P^*$ or its largest prime factor is below $U_1$, using 1 for the largest factor of 1. Otherwise let $j$ be the index with largest prime factor in $[U_j,U_{j+1})$, and write $a=v u$ with $v=v_j(a)$. If $v>V_j$ again leave $a$ unchanged. In all other cases put
$$
 f(a)=v\,g_j(u),\qquad
 g_j(u)=\min\{w\ge u:w\equiv u\bmod j!,\ p_jp_{j+1}\mid w\}.
$$
The Chinese remainder theorem bounds the change by $H(a)$ and gives agreement modulo every fixed $m$ at stages $j\ge m$. The inputs in a fixed earlier stage can be unbounded. To guarantee eventual agreement on **all** inputs, impose the additional rule that $f(a)=a$ if $a$ is above a cutoff $Z_j$ in its stage. Take $Z_j\ge U_{j+1}$ such that for every $X>Z_j$ the number of integers up to $X$ supported below $U_{j+1}$ is at most $2^{-j}X^{1/3}$. Such cutoffs exist by the same polylogarithmic bound. These additional exceptions have density zero relative to $A$ by summing the geometric tail and treating each fixed stage as a fixed finite set of primes. The function is strictly increasing by the protection of near pairs.

For $U_i\le X<U_{i+1}$, all but $o(X^{1/3})$ elements of $A(X)$ belong to stages $i-1,i$. The smooth-part exceptions have size $o(X^{1/3})$ by the choice of $V_j$. The same is true with the stricter conditions $v_j(a)>V_j/j$. Outside these exceptions and $P^*$ and the cutoff exceptions, $p_i$ divides every $f(a)$. Given fixed $k\in A$, discard also $a$ for which $ka$ is protected or a cutoff exception, costing $o(X^{1/3})$ by injectivity at scale $kX$. For $j=i-1,i$ sufficiently large, $j\ge k$, so $ka$ lies in the same stage, its small-prime part is $kv\le V_j$, and its cofactor is still $u$. This proves property 1.

For any fixed triple of positive rational coefficients clear their denominators. When the weighted sum is at most $X$, all original inputs are at most a fixed multiple of $X$. Choose the common prime at this larger scale. The exceptional inputs account for $o(X)$ triples. All other sums, after clearing denominators, are multiples of a common prime tending to infinity in an interval of length $O(X)$. This gives $o(X)$ values. Sums of fewer terms contribute $O(X^{2/3})$ values, proving property 2.

## 4. Multiplicities

Each representation contributing to $R_D(n)$ comes from a unique tuple counted in some $R_A(m)$ with $n-3H(n)\le m\le n$. For each such $m$ all but
$$
 O\big(n^{1/6}/L(n)+n^{1/7}\big)
$$
representations are fixed term by term. Indeed [Theorem 9 and Section 9](energy.tex) bound the contribution outside the explicit curve by $O(m^{1/7})$. Use the claim of Section 2 for $M(m)\ge m^{1/7}$, and the trivial bound for the curve otherwise. A fixed tuple contributes only at $m=n$. Hence $|R_D(n)-R_A(n)|=O(n^{1/6}/\sqrt{L(n)})$ for large $n$, giving the asserted leading term.

Use the notation $R_*,E$ for the explicit family and all other tuples at an original level $m$ as in [profile.md](profile.md). Write $U=L(X)$, $h=U^{1/4}$. For a fixed $\delta$ and $T\ge X^\delta$, consider the number of outputs up to $X$ that receive at least $T$ moved tuples. We also count all original tuples with at least one entry outside $P$ at their original level, by the same argument with displacement zero.

The contribution from tuples counted by $E$ can be large only if some source has $E(m)\gg T/h$. By (1) of the distribution theorem with exponent $\delta/2$, there are $O_\delta(X^{1/3}h^2/T^2)$ such sources, each with $O(h)$ possible outputs. For the explicit family the number of unprotected tuples per source is
$$
 O_\delta(X^{\delta/2}+M(m)/U).
$$
Indeed, for $M(m)\ge X^{\delta/2}$ use $m\ge 16 M(m)^6$ and the claim of Section 2 with $\eta=\delta/2$. Consequently a large contribution requires $M(m)\gg_\delta TU/h$ for at least one source. The direct count in Section 5 of [profile.md](profile.md) gives $\#\{m\le X:M(m)\ge Y\}\ll X^{1/3}/Y$ for $Y\ge1$, also by summing $O(X^{1/3}/M^2)$ over the possible half-integers $M$. The total number of outputs under consideration is therefore
$$
 \ll_\delta \frac{X^{1/3}}{T}\left(\frac{h^3}{T}+\frac{h^2}{U}\right)
 =o_\delta(X^{1/3}/T). \tag{1}
$$
This holds also with $T$ replaced by any fixed positive multiple, taking a smaller exponent. For fixed $0<\epsilon<1/2$, away from that many exceptions, $R_D(n)$ and $R_A(n)$ differ by at most $\epsilon T$ by counting moved tuples entering and leaving. Apply (2) of the distribution theorem at $(1\pm\epsilon)T$. The interval count in its Section 5 bounds the change in the main term by $O((\epsilon+1/T)X^{1/3}/T)$. Let $\epsilon$ tend to zero to obtain property 3 for $N_D$.

### Deletion cost

In the lower-bound construction of Section 6 of [profile.md](profile.md), $M(16q^6 v^3)=q$ for squarefree $v$. Only $O_\delta(q/L(X))$ tuples per target in the displayed construction there fail to be protected, by Section 2. Thus $\gg X^{1/3}$ indexed tuples still need to be hit, and each summand hits only $O_\delta(T)$ of them by the same incidence argument. This proves the lower bound.

For the upper bound first delete from $D(X)$ the images of every distinguished first entry from any explicit family at $m\le X$ with $M(m)\ge T/24$. Its entries have the form $j^6 a$ with $a=m/M(m)^6\in A$. For $j\ge T/24$ the cost is $O(X^{1/3}/T)$ by summing $j^{-2}$. For smaller $j$ the additional restriction $a\le X(24/T)^6$ gives the same cost by counting $a$ and $j$ separately. Among the remaining main tuples fewer than $T/4$ per output are unchanged. Moved ones contribute $O_\delta(h(X^{\delta/2}+T/U))=o_\delta(T)$ per output as above.

For the other tuples, remove an entry of every tuple counted by $E(m)$ when $E(m)\ge T/4$. This costs $O_\delta(X^{1/3}/T)$ by (1) of the distribution theorem. To control several smaller sources reaching the same level, use the fact that whenever $E(m)\ge X^{\delta/2}$ there is a fixed positive integer $C$ depending only on $\delta$ such that $Cm\in A$. Indeed the reduction in Section 2 of [profile.md](profile.md) has smaller pointwise error with exponent $\delta/4$. Each remaining curve has $C_i m=q^D L\in A$, so the fourth power of the product of the $C_i$ works simultaneously. The number of these sources within distance $3h$ of another distinct such source is $O_{\delta,\varepsilon}(X^\varepsilon)$ by Corollary 6 of [energy.tex](energy.tex) at the $O(h)$ nonzero differences after multiplying by $C$. Remove the image $f(b)$ of one original entry $b$ in each of their nonmain tuples, whenever that image is at most $X$. By Theorem 9 and Section 9 there are $O(X^{1/7})$ such tuples per source. Choose $\varepsilon<1/42$, so the cost is $O_\delta(X^{1/3}/T)$ on the range of (4). A remaining output gets fewer than $T/4$ such tuples from at most one large source and $O(hX^{\delta/2})$ from the others. This proves the upper bound. An original entry with image exceeding $X$ never needs to be removed.

Finally apply $f$ to the subset of (5) in the distribution theorem. Grouping by the $O(h)$ possible source levels preserves the subpower bound and $f(a)\ge a$ preserves the bound on deletions. This finishes property 3.

## 5. Weights and sections

Group the summands in $D(X)$ by the integer displacement from their original element, at most $1+H(X)$ classes. The exponential sum in each class is the corresponding weighted sum on $A(X)$ times a unit modulus exponential. Apply Theorem 2 of the earlier manuscript with a smaller exponent, followed by the triangle inequality and Cauchy–Schwarz. The subpower factor is absorbed. The same displacement bound gives $O(1+H(B^3))$ possible original levels per fibre of $G$. Apply the anisotropic case of Theorem 10 in the earlier manuscript, using a smaller exponent. Finally, on each affine hyperplane, the difference equation of property 4 gives $O(1+H(B^3))$ possible shifted equations for $F$. Apply the theorem of [slices.md](slices.md) uniformly in the level, again with a smaller exponent. This proves the proposition.

## 6. The unperturbed sequence

The zero-displacement case of (1) proves that, for the explicit sparse set $P$ of Section 2, the number of levels $n\le X$ with at least $T$ genuine representations involving **even one** entry outside $P$ is $o_\delta(X^{1/3}/T)$ uniformly for $T\ge X^\delta$. Thus almost all large multiplicities on the scale of the main term in (3) of [profile.md](profile.md) come from tuples entirely inside $P$. Restricting all summands to $A\setminus P$ loses at most $O(|P\cap[1,X]|\,|A(X)|^2)=o(X)$ distinct sums. This explicit choice of $P$ has a different purpose from the deletion in (5) there, which gives a pointwise guarantee.

This draft was developed with OpenAI Codex. The results are conditional on BL. The finite computations are separate from the proof.
