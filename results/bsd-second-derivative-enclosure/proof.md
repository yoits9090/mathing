# Replay companion: (L''(234446.a1,1))

This directory is a portable replay copy of the reviewed numerical companion to the exact Fricke-minus formula in [Mathing PR #5](https://github.com/yoits9090/mathing/pull/5). It reproduces a rigorous enclosure; it does not prove exact vanishing.

## Result

For (E=234446.a1), (N=234446), and (y=N^{-1/2}), the reviewed formula is

\[
L''(E,1)=-4\pi i\int_{iy}^{1+iy}f(z)Z_2(z)\,dz,
\quad
Z_2(z)=\zeta''(0,z)+2\ell\zeta'(0,z)+\ell^2\zeta(0,z),
\quad \ell=\log(iy).
\]

The replay encloses the real and imaginary coordinates of (L''(E,1)) in

\[
[-6.81\cdot10^{-41},6.81\cdot10^{-41}].
\]

**This interval includes zero. Analytic order two versus order four remains open.** The enclosure is not evidence of exact vanishing by itself.

## Reproduce

The only runtime dependencies are pinned in this directory:

- Python `3.9.6` (`.python-version`)
- `python-flint==0.6.0` (`requirements.txt`), using Arb ball arithmetic

Run from this directory:

```sh
python3.9 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python replay.py
```

The script checks the Python and python-flint versions before computing. It resolves the adjacent coefficient file from `__file__`, so the current working directory is irrelevant. It prints no timing-dependent data. A successful run ends with `mechanical bound checks: PASS`; all component caps and the final coordinate cap are compared as Arb intervals before that line is emitted.

The independent review replay used Python 3.9.6, python-flint 0.6.0, Darwin 25.5.0 arm64. The release-copy replay records its full runtime string in `replay.log`.

## Coefficient provenance and integrity

`234446_a1_qexp_200001.csv` contains the official LMFDB q-expansion coefficients (a_0,\ldots,a_{10000}) for the normalized newform associated to `234446.a1`. The canonical [LMFDB curve record](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) gives the curve model

\[
y^2+xy=x^3-x^2-79x+289.
\]

The exact source is the [LMFDB q-expansion download through index 10,000](https://www.lmfdb.org/EllipticCurve/Q/download_qexp/234446.a1/10000). A direct download checked on 2026-11-29 returned 36,916 bytes with SHA-256

```text
5ee028a0b5346b5b2be599e4e35f366b3e1ba649df9697858630fccdf4fa7265
```

The script verifies this digest and byte count, checks all 10,001 integer entries and (a_0=0,a_1=1), and independently recomputes (a_p=p+1-\#E(\mathbf F_p)) for (p=3,5,7,11,13,17,19,23,29,31) from the displayed curve model. The source URL, digest, count, and point-count checks are included in the deterministic replay output.

The complete companion is frozen by `SHA256SUMS`; verify it with:

```sh
shasum -a 256 -c SHA256SUMS
```

## Bound checked by the replay

The path is divided into 1,024 panels, each integrated with a 40-point Gauss–Legendre rule. Arb encloses all nodes and weights. On each panel, the Bernstein ellipse with (rho=4) has semi-axes

\[
\alpha=17/16384,\qquad \beta=15/16384,
\]

and the replay verifies (\eta=N^{-1/2}-\beta>0.00114975097709). Interval evaluation of (Z_2) on containing rectangles, together with Deligne's bound for the normalized weight-two newform and (d(n)\le2\sqrt n), gives the checked caps

\[
|Z_2|<38.73810926462,\quad |f|<38323.11439762,
\quad |fZ_2|<1.485\cdot10^6.
\]

The degree-79 Chebyshev truncation is integrated exactly by the 40-point rule. Positivity of the Gauss weights gives the full-form quadrature remainder

\[
|I-Q(fZ_2)|\le \frac{4M\rho^{-80}}{1-\rho^{-1}}<5.417496471\cdot10^{-42}.
\]

For the omitted Fourier terms beginning at (n=10001), the bound (|a_n|\le2n) yields

\[
|f-f_{10000}|\le 2r_y^{10001}\left(\frac{10001}{1-r_y}+\frac{r_y}{(1-r_y)^2}\right)<6.793101612\cdot10^{-51},
\quad r_y=e^{-2\pi y}.
\]

Multiplying by the kernel bound gives a weighted tail below (2.631519125\cdot10^{-49}). This also bounds the omitted tail in the finite quadrature sum: the exact Gauss weights are positive and, after panel scaling, sum to total path length 1. Thus the two errors needed to compare the full integral with the computed truncated finite sum are the full-form quadrature remainder and this quadrature-weighted Fourier tail. After multiplying by (4\pi), the total omitted-error modulus is below (6.807827176\cdot10^{-41}). The computed finite-sum real and imaginary coordinates are each below (3.86\cdot10^{-48}) in absolute value. The script checks every displayed rounded cap outward and verifies the final (6.81\cdot10^{-41}) coordinate enclosure.

## Sources

- Exact Fricke-minus identity: [reviewed formula in PR #5](https://github.com/yoits9090/mathing/pull/5); original derivation source, Diamantis–Strömberg, [published article](https://doi.org/10.1007/s40687-022-00363-x) and [arXiv version](https://arxiv.org/abs/2209.09229).
- Curve and coefficient record: [LMFDB curve 234446.a1](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1); [q-expansion endpoint](https://www.lmfdb.org/EllipticCurve/Q/download_qexp/234446.a1/10000).
- Coefficient bound: Deligne, *La conjecture de Weil I*, [doi:10.1007/BF02684373](https://doi.org/10.1007/BF02684373).
- Interval arithmetic runtime: [python-flint 0.6.0](https://pypi.org/project/python-flint/0.6.0/).
