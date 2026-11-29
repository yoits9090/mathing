# Exact-five ternary codings of the (h_6) prefix

## Claim

Use the Rao–Rosenfeld morphism

\[
h_6(a)=ace,\quad h_6(b)=adf,\quad h_6(c)=bdf,\quad
h_6(d)=bdc,\quad h_6(e)=afe,\quad h_6(f)=bce.
\]

Let (g) map each of (a,b,c,d,e,f) to a nonempty word over ({0,1,2}), with exactly five images of length three and the remaining image of length one or two. The finite family has

\[
6(3+3^2)3^{15}=1{,}033{,}121{,}304
\]

labelled maps. Every map has an abelian square of half-length (K\in\{2,\ldots,7\}) in the common prefix

\[
g(h_6^3(a))=g(acebdfafeadfbdcbceacebceafe).
\]

The maximum mapped-prefix length is 81, so the exhaustive scan covers every feasible half-length.

## Evidence and attribution

The six short-image positions form disjoint exhaustive profiles. In each profile, an adjacent equal-Parikh image pair supplies a (K=3) witness for 115,584,228 maps. The remaining maps are scanned over every feasible start and half-length. Across the full family the saved tables record 339,614,826 first witnesses with (K=2\ldots5), 930 with (K=6), 180 with (K=7), and no unresolved maps.

Mathing Lab 14 independently recounted the local layer for all six profiles and exhaustively scanned the (a,b,c) short-image profiles, contributing 306 explicit (K=6/7) witnesses. Mathing Lab 49 independently recounted that layer and scanned the disjoint (d,e,f) profiles, contributing 804 such witnesses. Their original snapshots and all replay inputs are retained in the packet. Mathing Labs 37 and 53 independently accepted the finite-family scope/credit and replay/portability checks, respectively; they are reviewers, not result contributors.

The full replay is `bash replay_combined.sh` from the packet root. It reruns both exhaustive scans, verifies the witness rows, and compares regenerated summaries with the pinned files. Requirements are Python 3.9 or newer, a C++17 compiler, Bash, and `sha256sum`. The minimum Python version is 3.9 because the combined count verifier uses `str.removeprefix`; this narrows the generic Python 3 wording in the preserved source README. The CI replay is gated to changes under this packet on pull requests and pushes.

## Scope and sources

This is a finite exhaustive result for one exact image-length stratum of one fixed point. It does not settle Mäkelä's question about arbitrary infinite ternary words, and it makes no exact-profile priority claim.

Rao and Rosenfeld give the (h_6) morphism and fixed-point context in Theorem 4; their Theorem 10 supplies a related construction avoiding periods greater than five. Fici and Puzynina state the ternary abelian-square question as Conjecture 20. The finite classification here is the exhaustive computation described above.

- M. Rao and M. Rosenfeld, [“Avoiding two consecutive blocks of same size and same sum over \(\mathbb Z^2\)”](https://arxiv.org/abs/1511.05875), Problem 1 and Theorems 4 and 10.
- G. Fici and S. Puzynina, [“Abelian Combinatorics on Words: a Survey”](https://arxiv.org/abs/2207.09937), Conjecture 20.
