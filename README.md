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

### 3. The Arithmetic Complexity of Three-Generator Frobenius Numbers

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



