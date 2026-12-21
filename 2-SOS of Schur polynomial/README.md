# Sum-of-squares representations of ternary Schur forms

[Read the paper (PDF)](./Schur_SOS.pdf) · [View the certificate archive (ZIP, 31.38 MiB)](./Schur_certificates.zip)

## The question

For a nonnegative integer $k$, consider the ternary Schur form

$$
P_k(x,y,z)=\sum_{\mathrm{cyc}} x^{2k}(x-y)(x-z).
$$

Every member of this family is nonnegative on $\mathbb{R}^3$. Which of them can be written as a finite sum of polynomial squares?

## Main results

**The only exception is the sextic.** The paper proves that $P_k$ is a sum of squares over the reals if and only if $k\ne 2$. In every affirmative case, a representation with rational coefficients also exists. The exceptional form has exponent $4$ and total degree $6$.

The paper also determines the maximum Gram rank and the dimension of the Gram spectrahedron. The first case after the sextic illustrates how the coefficient field matters. The degree-eight form $P_3$ requires at least three squares over the reals and five over the rationals, and both bounds are attained.

The sextic obstruction follows from Choi, Lam and Reznick, [*Positive sextics and Schur’s inequalities*](https://doi.org/10.1016/0021-8693(91)90203-K) (1991). The classification for all positive even exponents was asked in [MathOverflow question 488871, part 2](https://mathoverflow.net/q/488871).

## Check the finite part of the proof

Section 7 uses exact certificates for the 91 even indices $k=4,6,\ldots,184$. The archive contains all data, verification scripts and logs. The remaining indices are handled analytically in the paper.

1. Open the [certificate archive](./Schur_certificates.zip) and select **Download raw file** if GitHub displays a file page.
2. Keep the ZIP intact. Open a terminal in the directory containing it.
3. Run one of the following commands with Python 3.10 or later.

**Windows**

```powershell
py -3 Schur_certificates.zip
```

**macOS or Linux**

```bash
python3 Schur_certificates.zip
```

The verifier uses only the Python standard library. Keep assertions enabled. A successful full run ends with

```text
91 chosen even indices passed every exact check.
```

For a quick check, append selected indices, for example `4 26 114 184`. To run the independent checks, extract the ZIP and follow the instructions in `README.txt` for `check_targets.py` and `verify_blocks.py`.

This manuscript is shared for study and independent verification. It has not undergone journal peer review.
