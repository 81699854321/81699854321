# Pengyu Zhu

## Mathematical Research

My research interests include analytic number theory, combinatorics,
and mathematical inequalities.

## Preprints

### 1. The Janous Cyclic Product Inequality and the Lagrangian of Tight Cycles

**Author:** Pengyu Zhu

**Date:** December 21, 2026

**Status:** Preprint

[Read the full paper (PDF)](https://github.com/81699854321/81699854321/blob/main/1-Walther%20Janous%E2%80%98s%20conjecture-1992/Walther%20Janous%E2%80%98s%20conjecture-1992.pdf)

#### Abstract

In 1992, Walther Janous proposed the following cyclic inequality
as Problem 1754* in Crux Mathematicorum.

Let $n$ and $k$ be positive integers with $2\leq k<n$, and let
$x_1,\ldots,x_n$ be nonnegative real numbers satisfying
$\sum_{i=1}^{n}x_i=1$. Janous conjectured that

$$
\sum_{i=1}^{n}x_ix_{i+1}\cdots x_{i+k-1}
\leq
\max\left\lbrace\frac{1}{k^k},\frac{1}{n^{k-1}}\right\rbrace,
$$

where the indices are taken modulo $n$.

In this paper, we give a complete proof of Janous's conjecture
and characterize all equality cases.

Our approach combines the method of Lagrange multipliers,
circular rearrangement inequalities, and techniques from
discrete integrable systems. The key ingredient is a
symmetrization argument based on the periodic
Itoh–Narita–Bogoyavlensky lattice, whose conservation laws
allow us to establish reflection symmetry at a suitably
chosen interior maximizer.

We then derive a geometric decay estimate for consecutive
cyclic products, reducing the remaining problem to a
collection of one-variable inequalities.

As a consequence, we determine the exact Lagrangian of
uniform tight cycles and characterize all optimal weightings.

**Keywords:** Janous conjecture, cyclic inequalities,
hypergraph Lagrangians, tight cycles, rearrangement inequalities,
discrete integrable systems.

#### Original Problem

W. Janous, Problem 1754*, Crux Mathematicorum,
18 (1992), no. 6, 175.

---

### 2. Sum-of-Squares Representations of Ternary Schur Forms

**Author:** Pengyu Zhu

**Date:** December 21, 2026

**Status:** Preprint

[Read the full paper (PDF)](https://github.com/81699854321/81699854321/blob/main/2-SOS%20of%20Schur%20polynomial/SOS%20of%20Schur%20polynomial.pdf) · [Download the exact certificates (ZIP)](https://raw.githubusercontent.com/81699854321/81699854321/main/2-SOS%20of%20Schur%20polynomial/Schur_certificates.zip)

#### Abstract

For each nonnegative integer $k$, consider the ternary Schur form

$$
P_k(x,y,z)=\sum_{\mathrm{cyc}}x^{2k}(x-y)(x-z).
$$

Every such form is nonnegative on $\mathbb{R}^3$. When can it be written
as a sum of squares of polynomials?

We prove that **the sextic is the only exception**. More precisely,
$P_k$ is a sum of squares over $\mathbb{R}$ if and only if $k\ne 2$.
Whenever a representation exists, the polynomials in the sum can be
chosen with rational coefficients.

The proof begins with the observation that setting two variables equal
turns the entire form into a single square,

$$
P_k(x,y,y)=x^{2k}(x-y)^2.
$$

Applying this observation on all three planes where two variables
coincide, we obtain a necessary and sufficient condition involving two
symmetric forms of lower degree. We then combine moment identities for
complete homogeneous symmetric polynomials with exact rational
certificates for 91 even indices.

We also determine the maximum Gram rank and the dimension of the Gram
spectrahedron. In degree eight, the minimum number of squares depends
on the coefficient field. It is three over $\mathbb{R}$ and five over
$\mathbb{Q}$.

**Keywords:** Schur's inequality, sums of squares, symmetric polynomials,
Gram spectrahedra, exact rational certificates.

#### Background

The sextic obstruction follows from M. D. Choi, T. Y. Lam and B. Reznick,
[*Positive sextics and Schur's inequalities*](https://doi.org/10.1016/0021-8693(91)90203-K),
*Journal of Algebra* **141** (1991), 36–77, equation (9.5) and Corollary 5.22.

The classification problem for all positive even exponents was posed in
[Question 2 of MathOverflow post 488871](https://mathoverflow.net/q/488871)
on March 5, 2025.

<details>
<summary>How to verify the 91 exact certificates</summary>

Section 7 covers the even indices $k=4,6,\ldots,184$.
Download the ZIP above and open a terminal in the directory containing
it. Keep the archive intact. The verifier requires Python 3.10 or later
and uses only the standard library.

**Windows**

```powershell
py -3 Schur_certificates.zip
```

**macOS and Linux**

```bash
python3 Schur_certificates.zip
```

A successful run ends with

```text
91 chosen even indices passed every exact check.
```

For the independent checks, extract the archive and follow the
instructions in `README.txt` for `check_targets.py` and `verify_blocks.py`.

</details>



---

### 3. The Arithmetic Complexity of Ternary Frobenius Numbers

**Author:** Pengyu Zhu

**Date:** December 21, 2026

**Status:** Preprint

[Read the full paper (PDF)](https://github.com/81699854321/81699854321/blob/main/3-Arithmetic%20complexity%20of%20ternary%20Frobenius%20number/The%20arithmetic%20complexity%20of%20ternary%20Frobenius%20numbers.pdf) · [Numerical checks (Python)](https://github.com/81699854321/81699854321/blob/main/3-Arithmetic%20complexity%20of%20ternary%20Frobenius%20number/Frobenius_checks.py)

<!-- [LaTeX source](https://github.com/81699854321/81699854321/blob/main/3-Arithmetic%20complexity%20of%20ternary%20Frobenius%20number/Frobenius_Arithmetic.tex) -->

#### Abstract

For two coprime positive integers $a$ and $b$, the largest integer that
cannot be written as a nonnegative integer combination of $a$ and $b$
is $ab-a-b$.

**Can a fixed number of arithmetic operations still suffice for three generators?**

Let $g(a,b,c)$ denote the Frobenius number for nonnegative coefficients.
Requiring all three coefficients to be positive gives

$$
f(a,b,c)=g(a,b,c)+a+b+c.
$$

For $1\leq a < b < c\leq X$ with $\gcd(a,b,c)=1$, let $C(X)$ be the
minimum worst-case number of steps needed to compute $f$. We allow a
different computation tree for each $X$. Each rational arithmetic
operation, floor, integer remainder, ordinary gcd or comparison costs
one step at arbitrary precision. Only $0$ and $1$ are free constants.

We prove that **no fixed number of steps suffices**. More precisely,

$$
(\log\log X)^{1/3} \ll C(X) \ll \sqrt{\log X}.
$$

The lower bound holds even for pairwise coprime triples with $c=2a-1$
when we only require an approximation of $f$ within a fixed factor.

For the upper bound, we use Farey intervals to combine several
Euclidean steps into a single batch. The operation count includes
the cost of building the table of intervals. The optimal order of
$C(X)$ remains open.

When the generators are polynomials in an integer parameter, we also
determine the growth exponent of $f$ from the degrees of a suitably
chosen basis of polynomial relations.

**Keywords:** Frobenius number, arithmetic complexity, computation trees,
Farey sequences, numerical semigroups.

#### Background

In 1990, F. Curtis showed that no finite collection of polynomial
formulas suffices to compute the three-generator Frobenius number.
Our work asks what happens when we also allow floors, remainders
and greatest common divisors.

F. Curtis, [*On formulas for the Frobenius number of a numerical semigroup*](https://doi.org/10.7146/math.scand.a-12330),
*Mathematica Scandinavica* **67** (1990), 190–192.

<details>
<summary>How to reproduce the numerical checks</summary>

Download the Python script above and run it from the directory
containing the file. It requires Python 3.9 or later and uses only
the standard library.

**Windows**

```powershell
py -3 Frobenius_checks.py
```

**macOS and Linux**

```bash
python3 Frobenius_checks.py
```

The script compares the batch algorithm with a shortest-path algorithm
on all 135,739 admissible triples with $c\leq 100$. Five Farey orders
give 678,695 comparisons. It also checks the examples in Section 12
and tests individual steps of the table construction on small inputs.

</details>


---

### 4. Monochromatic Three-Term Progressions of Unit Step in Euclidean Space

We also find a sharp distinction between open and closed balls.
In every dimension $d\geq 3$, two colors suffice on the open ball
of radius $3/2$, while the closed ball of the same radius requires
exactly three.

<details>
<summary>How often must a monochromatic progression occur?</summary>

For every three-coloring in dimension $d\geq 28$, we can choose a
single unit vector $v$ and count the centers $x$ for which
$x-v,x,x+v$ all have the same color. On the rescaled rational grids
of Section 2, the upper limiting proportion of such centers exceeds

$$
\frac{1}{2\,000\,000}\quad(d=28),\qquad
\frac{1}{250\,000}\quad(d\geq 29).
$$

The direction may depend on the coloring but stays fixed as the
grids grow. The estimates concern proportions on finite grids. We make
no claim about the Lebesgue density of the centers.

</details>

**Keywords:** Euclidean Ramsey theory, arithmetic progressions,
chromatic number, spherical harmonics, computer-assisted proofs.

#### Background

Currier, Moore and Yip proved that every two-coloring of the plane
contains a monochromatic three-term progression of unit step.
Together with the hexagonal coloring, their theorem shows that the
planar minimum is exactly three.

G. Currier, K. Moore and C. H. Yip,
[*Any two-coloring of the plane contains monochromatic 3-term arithmetic progressions*](https://arxiv.org/abs/2402.14197),
*Combinatorica* **44** (2024), 1367–1380.

<details>
<summary>How to verify the upper bound in dimension 28</summary>

Only the main verification archive is needed for the critical
dimension bound. Extract `L3_29.zip` and `L3_28_checks.zip` into
separate directories. Use Python 3.10 or later with assertions
enabled, a C++17 compiler and `sha256sum`.

1. In `L3_29`, follow Appendix B.2 to regenerate the two Boolean
   formulas and replay both proofs. The two runs end at the empty
   clause after 420,798 and 12,857,592 additions, respectively.
2. In `L3_28_checks`, run `python3 run_checks.py` to reproduce the
   seven archived checks.
3. In the same directory, run the additional Python code in
   Appendix B.3 to verify the strengthened frequency bound in
   Theorem 2.1. The final check certifies eight intervals with
   maximum subdivision depth seven.

Appendix B.1 lists the files needed for the other results.

</details>


---

### 5. Smale's Mean Value Constants
**What is the smallest degree in which the minimum exceeds this value?**

We prove that $K_n$ increases strictly with $n$ and that all critical
ratios of an extremizer have the same modulus. Rational sum-of-squares
certificates give the sharp values

$$
K_6=\frac{5}{6},\qquad K_7=\frac{6}{7},\qquad K_8=\frac{7}{8}.
$$

In each of these degrees, $S(p)=K_n$ holds precisely for $p(z)=z+Cz^n$
with $C\neq 0$. In degree nine, we obtain $8/9\leq K_9<0.89694195$.

Combining explicit constructions with strict monotonicity, we obtain

$$
K_n>1-\frac{1}{n}\quad(n\geq 873),
\qquad K_n>1\quad(n\geq 1101).
$$

One counterexample of degree 873 has **872 distinct critical points**, so
every critical point is simple.

#### Why degree 873?

In one family with a tenfold critical point, the degree-872 example
falls short of $1-1/n$ by about $3.21\times 10^{-9}$. At degree 873,
the corresponding example exceeds it by about $3.73\times 10^{-6}$.

This narrow crossing leaves open the possibility of an earlier
counterexample in another family. If $d_{\star}$ and $d_1$ denote the first
degrees for which $K_n>1-1/n$ and $K_n>1$, respectively, our bounds are

$$
9\leq d_{\star}\leq 873,\qquad 13\leq d_1\leq 1101.
$$

Both exact thresholds remain open.

<details>
<summary>A criterion across degrees and the growth of coefficients</summary>

Both $K_n$ and the proposed bound $1-1/n$ increase with $n$. Thus even a proof
of $K_{872}=871/872$ would leave the smaller degrees unsettled.
We give a single criterion for the first failure in terms of the
number of variables appearing in monomials of a resultant expansion.

We also study a dilation-invariant coefficient norm $R(p)$ that vanishes
exactly on the family $z+Cz^n$. For any sequence of counterexamples
with degrees tending to infinity, we prove that $R(p)\gg (\log n)^{3/2}/\sqrt{\log\log n}$.

For each fixed $b$ with $1<b<4$, the least possible norm among
polynomials of degree $n$ satisfying $S(p)\geq b$ has order $n^2$.

</details>

**Keywords:** Smale's mean value conjecture, critical points, extremal
polynomials, resultants, sums of squares, interval arithmetic.

#### Original Problem

S. Smale, [*The fundamental theorem of algebra and complexity theory*](https://doi.org/10.1090/S0273-0979-1981-14858-8),
*Bulletin of the American Mathematical Society* **4** (1981), no. 1, 1–36.
