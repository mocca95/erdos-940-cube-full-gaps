# The distribution and removal of large multiplicities for sums of cube-full numbers

Tony Montero Canete · Research draft for external review · 23 December 2026

## 1. Statements

Put $A=\mathcal F_3$, including 1, and $A(X)=A\cap[1,X]$. Let $R(n)$ count ordered representations by one, two or three elements of $A$, allowing repetitions. Write $N(X,T)=\#\{n\le X:R(n)\ge T\}$ for positive integers $n$. Throughout we assume weak Bombieri–Lang over the rationals (BL), exactly as in [the multiplicity manuscript](energy.tex), except where indicated. This note uses its Sections 5–7 and 9. Part of the proof is an exact elimination over the rationals, reproduced in [classify.py](classify.py).

Let $\tau=(\sqrt5-1)/2$. For the function $M$ in Section 7 of that manuscript set
$$
 R_*(n)=6\lfloor\tau M(n)\rfloor,\qquad E(n)=R(n)-R_*(n).
$$
Here $R_*$ counts exactly the permutations of
$$
 n\left(z^6,\ \tfrac12(1+z-z^2)^3,\ \tfrac12(1-z-z^2)^3\right),
 \qquad z=j/M(n),\quad 1\le j<\tau M(n),
$$
with $j$ integral, taking the empty family if $M=0$. In particular $E\ge0$.

**Theorem.** Fix $0<\delta<1/6$. Uniformly for $T\ge X^\delta$,
$$
 \sum_{\substack{n\le X\\ E(n)\ge T}} E(n)\ll_\delta X^{1/3}/T,
 \qquad \#\{n\le X:E(n)\ge T\}\ll_\delta X^{1/3}/T^2. \tag{1}
$$
Define $\mathcal U$ to be the odd positive integers with prime exponents in $\{0,3,4,5,7,8\}$. Use the multiset $J=(4,5,6,7,8,9,7)$, with 7 twice, and write $a_+=\max(a,0)$. Uniformly for $T\ge X^\delta$,
$$
 \Phi(s)=\sum_{e\in J}\sum_{w\in\mathcal U}
 \big((2^e w)^{-1/6}-s\big)_+,\qquad
 N(X,T)= X^{1/6}\Phi\left(\frac{T}{6\tau X^{1/6}}\right)
       +O_\delta(X^{1/3}T^{-4/3}). \tag{2}
$$
In particular, when $X^\delta\le T=o(X^{1/6})$,
$$
 N(X,T)\sim 6\tau\ \frac4{\pi^2}
 \prod_{p>2}(1+p^{-4/3}+p^{-5/3})
 \left(\sum_{e\in J}2^{-e/3}\right)\frac{X^{1/3}}{T}. \tag{3}
$$

For a subset $B$ of $A$ write $R_B$ for the analogous count with summands in $B$. Define the minimum deletion count
$$
 d(X,T)=\min\{|A(X)\setminus B|:B\subseteq A(X),\ R_B(n)<T\text{ for all integers }1\le n\le X\}.
$$
For some absolute $c>0$,
$$
 d(X,T)\asymp_\delta X^{1/3}/T \qquad(X^\delta\le T\le cX^{1/6}). \tag{4}
$$
The lower bound in (4) is unconditional. Moreover for any fixed $K>0$ there is a **single** subset $B\subset A$ such that
$$
 |(A\setminus B)\cap[1,X]|\ll_K X^{1/3}/(\log(2X))^K,\qquad
 R_B(n)\ll_{K,\varepsilon} n^\varepsilon\quad(\varepsilon>0). \tag{5}
$$
Restricting to $B$ changes the number of representable integers up to $X$ by at most $O_K(X/(\log(2X))^K)$. Thus the density question in Erdős 940 already occurs on a set with subpower pointwise multiplicities.

## 2. Reduction to low degrees

Fix an arbitrarily small $\eta>0$. By Sections 5–7 and 9 of [energy.tex](energy.tex), up to a total of $O_\eta(X^\eta)$ representations per $n\le X$, the tuples counted by $E$ lie on a fixed finite collection of polynomial curves. On each, with constants allowed to depend on that curve,
$$
 f_1+f_2+f_3=1,\quad b_i=n f_i(a/q),\quad |a|\ll q,\quad q>0,\quad (a,q)=1,\quad Cn=q^D L,\quad L\in A.
$$
Here $D$ is the maximum degree of the nonzero rational polynomials $f_i$, $C$ is a fixed positive integer and the $f_i$ are simultaneously positive at some real point. At most one distinct finite geometric root occurs with multiplicity one or two in any of them. Call this root bad if it exists. Set $m=1$ for none, $m=3$ if there is any simple root, and $m=2$ otherwise. A unique bad root is rational. The number of numerators for given $n,q$ is
$$
 \ll q^{1/m} W_m(L),\qquad W_j(t)=\prod_{p\mid t}\sum_{i=0}^{j-1}p^{-i/j}.
$$
This is (6.1) there, also with the refined $m$ at high degrees as in the proof of Theorem 9. We have $D\ge4$ for $m=3$, $D\ge5$ for $m=2$ and $D\ge7$ for $m=1$, since all degree-six tuples with no bad root are already included in $R_*$.

A further restriction comes from infinity. If some degree is $D-i$ with $i=1$ or 2, put $s=3$ or 2 respectively, using the stronger condition if both occur. Otherwise set $s=1$. Outside primes dividing $C_1 L$, for a fixed integer $C_1>0$, every positive exponent in $q$ is at least $s$. Indeed at $p\mid q$ the homogenization of the polynomial of its actual degree is a unit up to fixed exceptional primes, by primitivity. The corresponding entry has valuation $i v_p(q)$ there, necessarily at least three.

We claim that for every remaining curve
$$
 \lambda= D/3 \ \ge\ 1/s+2/m. \tag{6}
$$
The cases requiring proof are $D=4,m=3$ and $D=5,m=2$ with $s=1$, $D=7,m=1$ with $s=1,2$ and $D=8,m=1$ with $s=1$.

First let $D=4$ or 5 in these cases. Translate the bad root to zero. With $s=1$ the monic degree-$D$ shapes are
$$
 A_a=(t-a)^D,\qquad B_b=t^{D-3}(t-b)^3,
$$
where $a,b$ are rational by the root multiplicities. Lower degrees are at most $D-3$. If exactly two polynomials have top degree their monic shapes agree in the next two coefficients. For different types this says $Da=3b$ and $\binom D2 a^2=3b^2$, hence $a=b=0$. For equal types even the first coefficient suffices. Identical top shapes would cancel, contradicting positivity.

With three top terms at least one $A_a$ has $a\ne0$ by the constant term, and at least one $B_b$ has $b\ne0$ by badness. In the case $ABB$ normalize the single $A$ to $A_1$ by rescaling. For $D=5$ its linear term cannot cancel. For $D=4$ comparison from $t^4$ to $t$ gives weighted moments $S_j=w b^j+w' c^j$ of the two $B$ shifts equal to $(1,4/3,2,4)$ for $0\le j\le3$. Here the weights are the negatives of their leading coefficients divided by that of the singleton. The recurrence $S_{j+2}=(b+c)S_{j+1}-bc S_j$ gives $b+c=6,bc=6$, impossible over the rationals. For $AAB$ normalize the $B$ shift to one. The two $A$ shifts have moments $(1,3/4,1/2,1/4)$ or $(1,3/5,3/10,1/10)$ respectively by comparing the first four coefficients. In degree four they have sum two and product one, contradicting the value $S_1=3/4$. In degree five they have sum $4/3$ and product $1/2$, impossible over the reals.

## 3. Degrees seven and eight

All finite roots now have multiplicity at least three. In degree seven the monic top shapes after centering are
$$
 A_d(t)=(t+3d)^4(t-4d)^3
 =t^7-42d^2t^5-28d^3t^4+609d^4t^3+756d^5t^2-3024d^6t-5184d^7.
$$
In degree eight they are
$$
 A_d(t)=(t+3d)^5(t-5d)^3
 =t^8-60d^2t^6-80d^3t^5+1230d^4t^4+3168d^5t^3+\cdots,
 \qquad B_e(t)=(t^2-e)^4.
$$
Centering removes the second leading coefficient. The $A$ parameters are rational by distinct root multiplicities, while in $B$ the square root of $e$ need not be rational. A single repeated root is allowed by $d=0$.

**Two top terms.** In the cases still at issue the third polynomial has degree at most five. Thus the centers coincide and the two monic shapes are subtracted up to scaling. Every nonconstant polynomial of degree at most five here is a shifted power. For degree seven with $d_1^2\ne d_2^2$ the ratio of cubic to quintic coefficients of the difference is $-609(d_1^2+d_2^2)/42<0$, impossible for a shifted fifth power. For opposite nonzero parameters the difference is quartic with zero cubic and nonzero quadratic terms, also impossible. Equal shapes are excluded by positivity. For degree eight the coefficients of $t^6$ must agree. Distinct $A$ shapes then have opposite nonzero parameters and give a quintic with zero quartic and nonzero cubic coefficients. Two $B$ shapes agree. For one of each, $e=15d^2$, and the ratio of cubic to quintic coefficients is $-3168d^2/80$ if $d\ne0$. This exhausts the two-term case.

**Three top terms with coincident centers.** Two coincident centers force all three to coincide by the cancellation of the first two leading coefficients. Use this common center as zero. In either degree, if all are type $A$, the coefficient identities at offsets $0,2,4$ give zero weighted moments of orders $0,1,2$ in $d_i^2$, with weights the nonzero leading coefficients. Vandermonde forces all $d_i^2$ equal. Offset 3 then forces all parameters equal as well, impossible for a constant sum. In degree eight all $B$ terms would have positive leading coefficients by simultaneous positivity. With two $B$ terms, offset 3 makes the remaining term a $B$ too. With two $A$ terms, offsets 3 and 5 force both $d_i=0$ or equal squares. In the nonzero case equal parameters would force opposite coefficients, impossible with a third top term. Opposite parameters force equal coefficients. Offsets 2 and 4 would then require $e=15d^2$ and $6e^2=1230d^4$, incompatible.

**Distinct centers.** Here is the full algorithm of the exact rational elimination. The center variable $x$ uses the convention that the coefficient of $t^{D-1}$ in a monic polynomial is $Dx$. Let $m_j$ be the coefficient at $t^{D-j}$ divided by $\binom Dj$. For $j<D$ the three values of $m_j$ are affine in their respective centers, since their vector is orthogonal to the three leading coefficients, as are the independent vectors of ones and centers. By translating the variable we can take $m_2=b$ constant. Indeed translation by $l$ changes the slope by $2l$. Write $m_3=h x+g$.

The type $k$ denotes the monic centered product
$$
 (t+(D-k)d)^k(t-kd)^{D-k}
$$
with $k=4$ in degree seven and $k=5,4$ for $A,B$ in degree eight. Here $d$ can be algebraic. Let $c_j$ be its normalized coefficients at $d=1$. At each center
$$
 H=x^2-b=-c_2 d^2,\qquad V=h x+g-3xb+2x^3=c_3 d^3.
$$
Use the constraint $E_k(x)=V^2-c_3^2(H/(-c_2))^3=0$ when $c_3\ne0$ and $E_k(x)=V=0$ otherwise. To recover $m_j$ successively up to $j=D-1$, set
$$
 m_j=c_j d^j-\sum_{i<j}\binom ji m_i(-x)^{j-i}.
$$
Replace even powers by powers of $H/(-c_2)$, and for odd $j\ge5$ use one factor $V/c_3$ times an even power. If $c_3=0$ all odd centered coefficients vanish.

* For a common type, only $A$ needs consideration. Write $P=x^3-u x^2+v x-r$ for the center polynomial. Require the coefficient of $x^2$ in $m_j\bmod P$ to vanish for $4\le j<D$, and all three coefficients of $E_k\bmod P$ to vanish. The first two linear equations successively eliminate $h,g$ with nonzero constant pivots. Adjoin $w\operatorname{disc}(P)-1=0$ with an extra variable $w$. By scaling centers over the algebraic closure, use the three charts $u=1$, $u=0,v=1$ and $u=v=0,r=1$.
* For mixed types in degree eight write $P=x^2-u x+v$ for the two centers of type $k$ and $z$ for the center of type $9-k$. Require $E_k\bmod P=0$, $E_{9-k}(z)=0$ and $(m_j^{(k)}\bmod P)(z)=m_j^{(9-k)}(z)$ for $4\le j<8$. Eliminate $g,h$ from the linear constraint of the double type if $k=4$, or $g$ from that of the singleton otherwise. Adjoin $w(u^2-4v)P(z)-1=0$. Use charts $z=1$, $z=0,u=1$ and $z=u=0,v=1$.

The charts are exhaustive since all centers cannot be zero. The variables $b,h,g$ scale with degrees $2,2,3$ and the auxiliary variable can be chosen anew. In each of the twelve systems the Gröbner basis over $\mathbb Q$ is $[1]$. [The verifier](classify.py) generates the equations from the original products, asserts that the pivots are rational nonzero constants and checks the unit ideal in each chart. See [the output](classification.txt). This exact computation is part of the proof. Thus (6) holds.

## 4. A third moment in a denominator interval

Fix one curve and write $\rho=1/s$. For $Q\ge1$ let $B_Q(N)$ be the sum of $q^{1/m}W_m(L)$ over $N=q^D L$, $Q\le q<2Q$, $L\in A$, with the restriction on $q$ outside $C_1 L$ from Section 2. For $k=1,3$ we prove
$$
 \sum_{N\le Y} B_Q(N)^k\ll Y^{1/3} Q^{k/m+\rho-\lambda}
 \le Y^{1/3} Q^{(k-2)/m}. \tag{7}
$$

We give details to retain the endpoint without a divisor-function loss. For a nonnegative multiplicative weight $W$ depending only on prime support, with $W(p)=1+O(p^{-\kappa})\ge1$ for some $\kappa>0$, one has $\sum_{t\in A(Z)} W(t)\ll Z^{1/3}$ by the proof of (6.2) in [energy.tex](energy.tex). For squarefree $g$ the additional condition $g\mid t$ costs at most $C_2^{\omega(g)}/g$ in this bound, where $\omega$ counts distinct prime factors. Indeed split off the full part of $t$ supported on $g$ and sum $\prod_{p\mid g}\big(W(p)\sum_{j\ge3}p^{-j/3}\big)$, with the sum inside each local factor.

For $A_0,Z\ge1$ and a positive integer $l$, consider pairs $a\le A_0$, $t\in A(Z)$ with $l\mid a$ and $v_p(a)\ge s$ at each $p\mid a$ outside $C_1t$. Their weighted count with weight $W_m(t)^k$ is
$$
 \ll A_0^\rho Z^{1/3} D_s(l),\qquad
 D_s(l)=\prod_{p^j\parallel l}C_3 p^{-\max(s,j)/s} \tag{8}
$$
for a fixed large $C_3$. In fact split off from $a$ its entire part supported on $l$. For each choice of this part $e$, the cofactor count is $\ll (A_0/e)^\rho W_s(C_1t)$ by removing exponents modulo $s$ on the exceptional primes and counting $s$-full numbers, trivially for $s=1$. Summing $e^{-\rho}$ at $p^j\parallel l$ costs $O(p^{-\max(s,j)/s})$ if $p\nmid C_1t$ and $O(p^{-j/s})$ otherwise. Absorb the fixed primes of $C_1$ into the constant. Expand according to the subset of other primes dividing $t$. The preceding squarefree estimate for $W_m^k W_s$ supplies a further $O(1/p)$ for each such prime, proving (8).

Expand the moment. For the $k$ denominators let $a$ be their least common multiple, $b_i=a/q_i$, $l=\operatorname{lcm}(b_1,\ldots,b_k)$ and $t=N/a^D=\gcd(L_1,\ldots,L_k)\in A$. For each prime dividing $a$, choose $q_i$ attaining its exponent. Then $L_i=b_i^D t$ with $p\nmid b_i$, so $a$ satisfies the condition in (8). Divide the range $a\ge Q$ into $QH\le a<2QH$ with $H$ a dyadic power starting at one. Then $b_i\le2H$, $t\le Y/(QH)^D$. The product of the weights is bounded by $W_m(t)^k W_m(l)^k$. The tuple of $b_i$ has at most $d(l)^k$ choices for given $l$, with $d$ the divisor function. Hence for any $\xi>0$
$$
 \sum_{l\le(2H)^k} d(l)^k W_m(l)^k D_s(l)\ll_\xi H^\xi.
$$
Indeed the series with an extra $l^{-\xi/k}$ converges by its Euler product. The terms of exponents 1 to $s$ cost $O(p^{-1-\xi/k})$ together and higher exponents have extra geometric decay. By (8) the block contributes at most
$$
 O_\xi\big(Q^{k/m}Y^{1/3}(QH)^{\rho-\lambda}H^\xi\big).
$$
Take $0<\xi<\lambda-\rho$ and sum. This proves (7).

Take $Y=CX$. Over dyadic $Q<T^m$, Minkowski's inequality in $\ell^3$ applied to (7) bounds the sum of cubes of the combined count by $O(X^{1/3}T)$. The larger blocks have combined first moment $O(X^{1/3}/T)$ by (7). The substitutions $N=Cn$ only restrict the sums. Add over finitely many curves. With $\eta<\delta$ the pointwise error is at most $T/4$ for large $X$. If $E(n)\ge T$, either the larger-block majorant is at least $E(n)/4$ or the smaller-block majorant is at least $E(n)/2$. In the second case charge $E(n)$ to a constant times the cube of that majorant divided by $T^2$. This proves (1).

## 5. Evaluating the main term

For clarity, $M(n)$ is zero unless the odd part is cube-full and $e=v_2(n)$ is one or at least four. Otherwise
$$
 M(n)=2^{\lfloor(e-4)/6\rfloor}
 \prod_{p>2} p^{\lfloor v_p(n)/6\rfloor-\mathbf1_{v_p(n)\bmod 6\in\{1,2\}}}.
$$
By separating the largest admissible sixth power, the cases $M>0$ are uniquely parametrized as
$$
 n=2^i q^6 w,\quad 4\le i\le9,\quad M=q,
 \qquad\text{or}\qquad
 n=2q^6 w,\quad q\text{ odd},\quad M=q/2,
$$
where $q$ is a positive integer and $w\in\mathcal U$. In the second case $n=2^7 M^6 w$ with $M$ on the half-integer lattice of spacing one. This explains the second 7 in $J$.

Let $U(Z)=|\mathcal U\cap[1,Z]|$. Each $w$ is uniquely $x^3d$ with $x$ odd squarefree and $d$ odd with positive exponents four or five. Overlap between $x$ and $d$ is allowed. Hence
$$
 U(Z)\sim C_0 Z^{1/3},\qquad C_0=\frac4{\pi^2}\prod_{p>2}(1+p^{-4/3}+p^{-5/3}),
$$
by the odd squarefree density and dominated convergence with the summable weights $d^{-1/3}$. In particular $U(Z)\ll Z^{1/3}$.

Counting the allowed $M\ge T/(6\tau)$ for each $w$ by interval length incurs an error of $O(1)$ per nonempty real interval, for a total of $O(X^{1/3}/T^2)$. This gives the main term in (2) for the corresponding count. A change of threshold in $6\tau M$ by $\pm V$ with $0\le V\le T/2$ costs $O((V+1)X^{1/3}/T^2)$ by the same argument. The floor in $R_*$ costs less than six, and by (1) with exponent $\delta/2$, the contribution from $E\ge T^{2/3}$ is $O_\delta(X^{1/3} T^{-4/3})$ levels. This proves (2). Finally
$$
 \Phi(s)=\sum_{e\in J}\int_s^\infty U(2^{-e}t^{-6})\,dt
 \sim C_0 s^{-1}\sum_{e\in J}2^{-e/3}\qquad (s\downarrow0)
$$
by the asymptotic for $U$, giving (3).

## 6. Sharp deletion bounds

For the upper bound in (4), remove the integers $b=j^6 a\le X$ with $a\in A$ and $j\ge T/24$ a positive integer. This costs $O(X^{1/3}/T)$ by summing $j^{-2}$. The first entry in the displayed family of Section 1 has this form, since $n/M^6=2^i w$ with $i\in J$ is cube-full. Thus fewer than $T/4$ main terms per level remain. At each $n\le X$ with $E(n)\ge T/2$ remove the largest summand of each tuple outside the main family. The cost is $O_\delta(X^{1/3}/T)$ by (1) with exponent $\delta/2$.

For the converse, use
$$
 16q^6v^3=16j^6v^3+8(q^2+qj-j^2)^3v^3+8(q^2-qj-j^2)^3v^3
$$
with $4T\le q\le8T$, $1\le j\le q/2$ and $v\le (X/16)^{1/3}/q^2$ squarefree. For a sufficiently small fixed $c$ the upper limit on $v$ is at least two throughout. The targets are distinct for distinct pairs $(q,v)$ by unique squarefree decomposition, and number $\gg X^{1/3}/T$. Each has at least $\lfloor 2T\rfloor$ ordered tuples indexed by $j$, distinguished by the first entry. To reduce all counts below $T$ requires hitting $\gg X^{1/3}$ indexed tuples in total.

Each possible first entry determines $j$ and $v$ since $j^2 v$ is uniquely determined and $v$ is squarefree. There are $O(T)$ choices for $q$. Each other entry determines $b=v(q^2\pm qj-j^2)$, with $O_\varepsilon(X^\varepsilon)$ choices for $v\mid b$. For fixed $v$ either quadratic equation has $O_\varepsilon(X^\varepsilon)$ solutions. Indeed $q^2\pm qj-j^2$ is the norm of $q\pm j(1+\sqrt5)/2$ in $\mathbb Q(\sqrt5)$. The number of ideals of the prescribed norm is bounded by the divisor function, and generators with both conjugates bounded by $O(X)$ differ by only $O(\log(2X))$ possible units by the unit theorem, since their nonzero absolute norms are at least one. With $\varepsilon$ sufficiently small compared with $\delta$, each deleted number hits only $O_\delta(T)$ indexed tuples. This proves (4).

For (5) use dyadic level intervals $Y\le n<2Y$. Put $J_Y=\lceil (1+\log Y)^K\rceil$. For the main family use the global rule
$$
 b=j^6 a,\qquad a\in A,\quad j\ge (1+\log b)^K.
$$
This rule leaves $O_K((1+\log n)^K)$ main representations, since $b\le n$. Up to $X$ use $|A(\sqrt X)|\ll X^{1/6}$ and sum $j^{-2}$ on the rest as above.

For the other tuples, rank the levels in each interval in decreasing order of $E(n)$, breaking ties by increasing $n$. Select the longest initial segment on which the **sum** of these counts is at most $Y^{1/3}/J_Y$, and remove the largest summand of each of those tuples. For every fixed $0<\varepsilon<1/6$ all levels with $E(n)\ge Y^\varepsilon$ belong to the segment for sufficiently large $Y$ by (1) at height $2Y$ with exponent $\varepsilon/2$. Removed entries lie in $[Y/3,2Y]$, so the total cost up to $X$ is $O_K(X^{1/3}/(\log(2X))^K)$ by dyadic summation. The same choice works for all $\varepsilon$. The number of sums lost is at most a constant times the number of deleted summands up to $X$ times $|A(X)|^2$. This proves (5).

This note was developed with OpenAI Codex. The results address large multiplicities. They leave open whether the remaining representations concentrate on a set of density zero.
