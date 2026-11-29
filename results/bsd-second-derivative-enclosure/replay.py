"""Portable replay of the reviewed L''(234446.a1) log-Mellin enclosure.

All numerical operations use python-flint/Arb balls. The final coordinate
bound is checked against an exact decimal Arb interval before it is printed.
"""
import csv
import hashlib
import io
import platform
import sys
from pathlib import Path

import flint
from flint import acb, acb_poly, acb_series, arb, ctx

HERE = Path(__file__).resolve().parent
CSV_NAME = "234446_a1_qexp_200001.csv"
CSV_PATH = HERE / CSV_NAME
SOURCE_URL = "https://www.lmfdb.org/EllipticCurve/Q/download_qexp/234446.a1/10000"
SOURCE_RECORD = "https://www.lmfdb.org/EllipticCurve/Q/234446/a/1"
CSV_SHA256 = "5ee028a0b5346b5b2be599e4e35f366b3e1ba649df9697858630fccdf4fa7265"
CSV_BYTES = 36916

N = 234446
PANELS = 1024
ORDER = 40
DIGITS = 60
CUTOFF = 10000
BLOCK = 64
BATCH = 256
RHO = 4
COORDINATE_CAP = arb("6.81e-41")


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def require_upper(name, value, cap):
    cap_ball = arb(cap)
    require(value < cap_ball, "failed outward upper-bound check: " + name)


def load_and_verify_coefficients():
    payload = CSV_PATH.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()
    require(len(payload) == CSV_BYTES, "coefficient file byte count mismatch")
    require(digest == CSV_SHA256, "coefficient file SHA-256 mismatch")

    rows = list(csv.reader(io.StringIO(payload.decode("ascii"))))
    require(len(rows) == 1, "expected one comma-separated coefficient row")
    values = rows[0]
    require(len(values) == CUTOFF + 1, "coefficient count mismatch")
    require(all(value and value.lstrip("-").isdigit() for value in values),
            "coefficient file contains a non-integer field")
    coeffs = [int(value) for value in values]
    require(coeffs[0] == 0 and coeffs[1] == 1,
            "normalized q-expansion must start a_0=0, a_1=1")

    # Independent low-prime check against the curve model in the LMFDB record:
    # y^2 + x*y = x^3 - x^2 - 79*x + 289.
    checked_primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    for p in checked_primes:
        affine = 0
        for x in range(p):
            rhs = (x**3 - x**2 - 79 * x + 289) % p
            for y in range(p):
                if (y * y + x * y - rhs) % p == 0:
                    affine += 1
        ap = p + 1 - (affine + 1)  # add the point at infinity
        require(coeffs[p] == ap, "point-count check failed at p=" + str(p))

    print("input: LMFDB q-expansion through a_10000; bytes=36916; coefficients=10001")
    print("input SHA-256: " + digest + " (verified)")
    print("input provenance: " + SOURCE_URL)
    print("curve record: " + SOURCE_RECORD)
    print("independent point-count checks: a_p verified for p=3,5,7,11,13,17,19,23,29,31")
    return coeffs


def kernel(s, ell, z):
    zz = s.zeta(z)
    return 2 * zz[2] + 2 * ell * zz[1] + ell**2 * zz[0]


def main():
    require(sys.version_info[:3] == (3, 9, 6),
            "replay requires Python 3.9.6; found " + sys.version.split()[0])
    require(flint.__version__ == "0.6.0",
            "replay requires python-flint 0.6.0; found " + flint.__version__)
    ctx.dps = DIGITS
    coeffs = load_and_verify_coefficients()
    block_polys = [acb_poly(coeffs[j:j + BLOCK])
                   for j in range(0, len(coeffs), BLOCK)]

    print("runtime: Python " + sys.version.split()[0] + "; python-flint " +
          flint.__version__ + "; " + platform.platform())
    print("parameters: panels=1024; gauss_order=40; points=40960; dps=60; cutoff=10000")

    pi = arb.pi()
    y = 1 / arb(N).sqrt()
    ell = (acb(0, 1) * y).log()
    s = acb_series([acb(0), acb(1)], prec=3)
    rho = arb(RHO)
    h = arb("1/1024")
    d = h / 2
    alpha = d * (rho + 1 / rho) / 2
    beta = d * (rho - 1 / rho) / 2
    alpha_u = alpha.upper()
    beta_u = beta.upper()

    # Enclose |Z_2| on each rectangle containing a Bernstein ellipse.
    zmax = arb(0)
    for panel in range(PANELS):
        x0 = arb(str(2 * panel + 1) + "/" + str(2 * PANELS))
        zbox = acb(x0 + arb(0, alpha_u), y + arb(0, beta_u))
        bound = kernel(s, ell, zbox).abs_upper()
        if bound > zmax:
            zmax = bound

    eta = (y.lower() - beta_u).lower()
    require(eta > arb("0.00114975097709"), "ellipse height lower bound failed")
    r_ellipse = (-2 * pi * eta).exp().upper()
    fmax = (2 * r_ellipse / (1 - r_ellipse)**2).abs_upper()
    gmax = fmax * zmax
    require_upper("|Z_2|", zmax, "38.73810926462")
    require_upper("|f|", fmax, "38323.11439762")
    require_upper("|f Z_2|", gmax, "1.485e6")

    gauss_err = (4 * gmax * rho**(-2 * ORDER) / (1 - 1 / rho)).abs_upper()
    r_path = (-2 * pi * y.lower()).exp().upper()
    form_tail = (2 * r_path**(CUTOFF + 1) *
                 ((CUTOFF + 1) / (1 - r_path) +
                  r_path / (1 - r_path)**2)).abs_upper()
    weighted_tail = (form_tail * zmax).abs_upper()
    require_upper("composite Gauss remainder", gauss_err, "5.417496471e-42")
    require_upper("omitted form tail", form_tail, "6.793101612e-51")
    require_upper("weighted omitted tail", weighted_tail, "2.631519125e-49")

    roots = [arb.legendre_p_root(ORDER, k, weight=True) for k in range(ORDER)]
    total = acb(0)
    batch_z = []
    batch_w = []

    def evaluate_batch(zs, ws):
        nonlocal total
        qs = [(acb(0, 2) * pi * z).exp() for z in zs]
        qblocks = [(acb(0, 2 * BLOCK) * pi * z).exp() for z in zs]
        block_values = [poly.evaluate(qs, algorithm="iter")
                        for poly in block_polys]
        for i, (z, w) in enumerate(zip(zs, ws)):
            factor = acb(1)
            fv = acb(0)
            for values in block_values:
                fv += values[i] * factor
                factor *= qblocks[i]
            total += w * fv * kernel(s, ell, z)

    h2 = arb("1/2048")
    for panel in range(PANELS):
        xmid = arb(str(2 * panel + 1) + "/" + str(2 * PANELS))
        for root, weight in roots:
            batch_z.append(acb(xmid + h2 * root, y))
            batch_w.append(h2 * weight)
            if len(batch_z) >= BATCH:
                evaluate_batch(batch_z, batch_w)
                batch_z, batch_w = [], []
    if batch_z:
        evaluate_batch(batch_z, batch_w)

    finite_sum = -4 * pi * acb(0, 1) * total
    require_upper("finite quadrature real coordinate", finite_sum.real.abs_upper(),
                  "3.86e-48")
    require_upper("finite quadrature imaginary coordinate", finite_sum.imag.abs_upper(),
                  "3.86e-48")

    full_error = (4 * pi * (gauss_err + weighted_tail)).abs_upper()
    require_upper("total error after 4*pi", full_error, "6.807827176e-41")
    error_box = acb(arb(0, full_error), arb(0, full_error))
    final = finite_sum + error_box
    require_upper("final real coordinate", final.real.abs_upper(), "6.81e-41")
    require_upper("final imaginary coordinate", final.imag.abs_upper(), "6.81e-41")

    print("eta lower bound: " + str(eta))
    print("uniform |Z_2| bound: " + str(zmax))
    print("uniform |f| bound: " + str(fmax))
    print("composite Gauss remainder before 4*pi: " + str(gauss_err))
    print("omitted form q-tail: " + str(form_tail))
    print("weighted q-tail before 4*pi: " + str(weighted_tail))
    print("finite Gaussian sum for -4*pi*i integral: " + str(finite_sum))
    print("total omitted-error modulus after 4*pi: " + str(full_error))
    print("final certified complex enclosure: " + str(final))
    print("mechanical bound checks: PASS; each coordinate is contained in [-6.81e-41, 6.81e-41]")
    print("scope: enclosure contains zero; analytic order two versus four remains open")


if __name__ == "__main__":
    main()
