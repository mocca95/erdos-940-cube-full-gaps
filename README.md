# Long gaps and prime clusters in the complement of three cube-full summands

**Tony Montero Canete · Research draft for external review · 23 December 2026**

[Read the paper (PDF)](output/pdf/gaps.pdf) · [LaTeX source](gaps.tex) · [Research log in Spanish](RESEARCH.md) · [Finite checks](check.py)

This is a partial result on [Erdős problem 940](https://www.erdosproblems.com/940). An integer is cube-full if each prime dividing it occurs at least three times. This includes 1. Let $S_3$ be the set of positive integers expressible as a sum of one, two or three cube-full integers, with repetitions allowed.

## Main claim

Fix any positive integer $m$ and any $0<\varepsilon<2/3$. Let $K=\lfloor(\log\log X)^{2/3-\varepsilon}\rfloor$. For all sufficiently large $X$ there are at least

$$X\exp\big(-C(\log X)^{1/4}\big)$$

integers $n$ such that the interval $[n-K,n+K]$ lies in $[X,2X]$ and misses $S_3$ entirely, while $[n,n+C_m]$ contains at least $m$ primes. Here $C$ is absolute and $C_m$ depends only on $m$.

For any fixed radius $H$, a positive lower proportion of primes $p$ have $[p-H,p+H]$ disjoint from $S_3$. For every fixed length, the starting points of empty intervals of that length have positive lower natural density among integers.

The paper leaves the density-zero question open for every $r\ge3$, as well as infinitude of the complement for $r\ge5$.

## What changes from the earlier arguments

[Ghidelli](https://doi.org/10.1112/jlms.12312) proved quantitative gaps for each fixed diagonal cubic. [Beyer de Ryke](https://arxiv.org/abs/2609.35772) gave progressions of arbitrarily small upper relative density for three cube-full summands. [Plasma AI](https://github.com/plasma-ai/erdos-940) formalized complement results for exponents 3 and 4.

Each cube-full number has a unique form $dx^3$ where the nonzero prime exponents of $d$ are 4 or 5. A gap must avoid the values of infinitely many diagonal forms at once. Section 3 weights primes by the squared modulus of a short sum of Hecke characters. This produces a common bias for many cubic residue classes while the contributions from the remaining coefficients stay summable. Sections 4 and 5 combine an upper sieve on representations with [Maynard's prime cluster estimates](https://arxiv.org/abs/1405.2593).

## Reproduce the checks

Run `make check` with Python 3.10 or later and standard Unix tools. The script uses only the Python standard library. The expected output is in [checks.txt](checks.txt).

- Exact cyclic convolutions check the local cubic formulas at split primes up to 199 and lifting at 7, 13 and 19.
- Formal multiplication checks the character identity in a finite example. A separate floating-point experiment measures the bias on 745 split primes.
- Two enumerations of cube-full numbers through one million agree. Three bitset additions give the represented set, also checked by direct enumeration through 5,000. The table counts only gaps inside each listed range and breaks ties by earliest start.

The computations illustrate the argument. All asymptotic claims in the manuscript have analytic proofs.

Run `make paper` to rebuild the PDF with pdfLaTeX. The build uses Latin Modern, microtype, the AMS packages, mathtools, geometry, xcolor, fancyhdr and hyperref.

## Authorship and review

OpenAI Codex (GPT-6) developed and wrote the argument and code at the direction of Tony Montero Canete. A separate Codex agent reviewed the mathematical argument adversarially and checked the revisions. There has been no independent human peer review or formal verification of this manuscript. Priority has not been established.
