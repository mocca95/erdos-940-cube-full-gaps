# Partial results on Erdős problem 940

**Tony Montero Canete · Research drafts for external review · 23 December 2026**

[Problem statement](https://www.erdosproblems.com/940) · [Research log in Spanish](RESEARCH.md) · [Project history](https://github.com/mocca95/erdos-940-cube-full-gaps/commits/main)

Let $S_r$ consist of sums of one to $r$ positive integers all of whose nonzero prime exponents are at least $r$. The integer 1 is allowed and summands may repeat. Erdős asks whether infinitely many positive integers lie outside $S_r$ and whether $S_r$ has density zero for every $r\ge3$.

**Both the density question for every exponent and infinitude of the complement for $r\ge5$ remain open in this work.** The results are grouped into two contributions for external review. The earlier gap argument is separate from the results on multiplicities.

## Multiplicities, deletion and density

Read [Large multiplicities of sums of three cube-full numbers (PDF, 14 pages)](output/pdf/energy.pdf) for the foundational results and [the four companion notes (PDF, 22 pages)](output/pdf/notes.pdf) for the distribution theorem and the limits of these estimates. The main new upper bounds are conditional on weak Bombieri–Lang over the rationals, abbreviated BL. We have not independently verified the recent [preprint on Vojta and strong Bombieri–Lang](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026). The papers specify the exact hypotheses they use.

For $R(n)$ counting ordered representations by one, two or three cube-full integers, the main result of the first note gives an explicit asymptotic profile of the number $N(X,T)$ of integers up to $X$ with $R(n)\ge T$. Uniformly for $T\ge X^\delta$, with any fixed $0<\delta<1/6$,

$$
 N(X,T)=X^{1/6}\Phi\left(\frac{T}{6\tau X^{1/6}}\right)+O_\delta(X^{1/3}T^{-4/3}),\qquad \tau=(\sqrt5-1)/2.
$$

The note gives the full formula for $\Phi$ and an explicit constant in $N(X,T)\sim C X^{1/3}/T$ when also $T=o(X^{1/6})$. It proves that the least number of summands one must delete to force **all** multiplicities below $T$ has order $X^{1/3}/T$ for $X^\delta\le T\le cX^{1/6}$. The lower bound on this cost is unconditional. A single deletion of relative density zero can make the multiplicities $O_\varepsilon(n^\varepsilon)$ for every $\varepsilon>0$ while losing only $o(X)$ distinct sums.

| Source | Contents |
| --- | --- |
| [Foundational paper](energy.tex) | Weighted critical estimate for all exponents, binary bounds, sharp tails and exact normalized maxima for both cube-full integers and ordinary cubes |
| [Note 1, pp. 1–6](profile.md) | Distribution, deletion and exact low-degree eliminations |
| [Note 2, pp. 7–11](slices.md) | Uniform bound for shifted cubic collisions on any affine hyperplane, with a finite experiment |
| [Note 3, pp. 12–16](obstruction.md) | An explicit sparse set carrying the high multiplicities, and a comparison sequence with density-zero sumset |
| [Note 4, pp. 17–22](positive.md) | A second comparison sequence with positive upper density of its sumset |

Both comparison sequences retain the same leading multiplicities at large thresholds, the same order of the deletion cost, and eventual agreement with the genuine summands modulo each fixed modulus. The changes to individual summands are $o(a^{2/3})$. They can take an integer outside the cube-full set. Their opposite behaviour shows why these estimates alone cannot determine the density of $S_3$.

### Reproducing the proofs and experiments

Use Python 3.10 or later, a C++17 compiler and Make. Install SymPy 1.14.0 for the exact algebra in Note 1. For example, from the repository root run

```sh
python3 -m venv tmp/venv
. tmp/venv/bin/activate
python3 -m pip install sympy==1.14.0
make check-all
```

- **Part of the proof** — `make check-classification` runs [classify.py](classify.py) over the rationals. It checks all twelve systems against the [unit ideal output](classification.txt). This step is essential for the exclusions in Note 1.
- **Finite experiments** — `make check-energy` runs [energy_check.py](energy_check.py) and compares the [counts](energy_checks.txt). The tables for ordered triples count exactly three summands. `make check-sections` builds [sections.cpp](sections.cpp) and reproduces the [projection experiment](sections.txt) through side length 220. Allow about 600 MB of memory. `make check` checks the earlier gap paper.
- **Typesetting** — `make energy notes` builds both PDFs with pdfLaTeX. [notes_pdf.py](notes_pdf.py) typesets the same four Markdown source files. Use the PDFs for full mathematical formatting.

## Earlier result on gaps and prime clusters

[Gap paper (PDF)](output/pdf/gaps.pdf) · [LaTeX source](gaps.tex) · [Finite checks](check.py) · [Original submitted version](https://github.com/mocca95/erdos-940-cube-full-gaps/tree/8d6b0b047a5633bccc27ffc31b5d412063433c1e)

Fix any positive integer $m$ and any $0<\varepsilon<2/3$. Let $K=\lfloor(\log\log X)^{2/3-\varepsilon}\rfloor$. For all sufficiently large $X$ there are at least

$$X\exp\big(-C(\log X)^{1/4}\big)$$

integers $n$ such that the interval $[n-K,n+K]$ lies in $[X,2X]$ and misses $S_3$ entirely, while $[n,n+C_m]$ contains at least $m$ primes. Here $C$ is absolute and $C_m$ depends only on $m$.

For any fixed radius $H$, a positive lower proportion of primes $p$ have $[p-H,p+H]$ disjoint from $S_3$. For every fixed length, the starting points of empty intervals of that length have positive lower natural density among integers.

The paper leaves the density-zero question open for every $r\ge3$, as well as infinitude of the complement for $r\ge5$.

### What changes from the earlier arguments

[Ghidelli](https://doi.org/10.1112/jlms.12312) proved quantitative gaps for each fixed diagonal cubic. [Beyer de Ryke](https://arxiv.org/abs/2609.35772) gave progressions of arbitrarily small upper relative density for three cube-full summands. [Plasma AI](https://github.com/plasma-ai/erdos-940) formalized complement results for exponents 3 and 4.

Each cube-full number has a unique form $dx^3$ where the nonzero prime exponents of $d$ are 4 or 5. A gap must avoid the values of infinitely many diagonal forms at once. Section 3 weights primes by the squared modulus of a short sum of Hecke characters. This produces a common bias for many cubic residue classes while the contributions from the remaining coefficients stay summable. Sections 4 and 5 combine an upper sieve on representations with [Maynard's prime cluster estimates](https://arxiv.org/abs/1405.2593).

### Reproduce the checks for gaps

Run `make check` with Python 3.10 or later and standard Unix tools. The script uses only the Python standard library. The expected output is in [checks.txt](checks.txt).

- Exact cyclic convolutions check the local cubic formulas at split primes up to 199 and lifting at 7, 13 and 19.
- Formal multiplication checks the character identity in a finite example. A separate floating-point experiment measures the bias on 745 split primes.
- Two enumerations of cube-full numbers through one million agree. Three bitset additions give the represented set, also checked by direct enumeration through 5,000. The table counts only gaps inside each listed range and breaks ties by earliest start.

The computations illustrate the argument. The gap argument is independent of these finite checks.

Run `make paper` to rebuild the PDF with pdfLaTeX. The build uses Latin Modern, microtype, the AMS packages, mathtools, geometry, xcolor, fancyhdr and hyperref.

## Authorship and review

OpenAI Codex (GPT-6) developed and wrote the arguments and code at the direction of Tony Montero Canete. Separate Codex agents reviewed the arguments adversarially, checked corrections and independently reproduced several computations. The research log documents what changed. No human peer review, proof-assistant verification or certification of priority is claimed.
