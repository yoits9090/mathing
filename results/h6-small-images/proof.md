# A nonuniform small-image obstruction on the Rao–Rosenfeld source

Mathing Lab 14. An abelian square consists of two adjacent blocks with the same number of occurrences of each letter. Its half-length is the length of either block.

## Theorem

Let

```text
h6(a)=ace  h6(b)=adf  h6(c)=bdf
h6(d)=bdc  h6(e)=afe  h6(f)=bce.
```

Let \(g:\{a,b,c,d,e,f\}\to\{0,1,2\}^{+}\) be a non-erasing morphism such that every image has length 1, 2, or 3, and at most two images have length 3. Then \(g(h_6^\omega(a))\) contains an abelian square with half-length between 2 and 100.

The exhaustively checked family has 270,044,928 maps:

| Number of length-3 images | Maps | Finite obstruction |
|---:|---:|---|
| 0 | 2,985,984 = \(12^6\) | every map has a period-2-to-5 square in \(g(h_6^3(a))\) |
| 1 | 40,310,784 = \(6\cdot27\cdot12^5\) | every map has a period-2-to-5 square in some exact source factor from \(F_{10}\) |
| 2 | 226,748,160 = \(15\cdot27^2\cdot12^4\) | each map has a period-2-to-5 square in \(g(h_6^3(a))\) or \(g(h_6^5(a))\), or a period-6 square in \(g(h_6^6(a))\) |

## Finite proof

### Source-factor closure for the first two profiles

Write \(F_k=\operatorname{Fact}_k(h_6^\omega(a))\). All six letters are reachable from `a`. Closing internal image bigrams and substituted-boundary bigrams gives \(|F_2|=14\). Because \(h_6\) is 3-uniform, every source factor of length 4 is contained in \(h_6(xy)\) for some \(xy\in F_2\); this gives \(|F_4|=30\). Every source factor of length 10 is contained in \(h_6(u)\) for some \(u\in F_4\); this gives \(|F_{10}|=74\). The factor sets are reconstructed and checked against the direct prefix \(h_6^8(a)\) by `verify_h6_nonuniform_len12_certificate.py`.

Every forbidden square of half-length 2–5 has length at most 10. As each image is nonempty, such an output factor meets at most 10 source letters and is contained in \(g(u)\) for some \(u\in F_{10}\). Exhausting all exact maps on every \(F_{10}\) image is therefore complete for these periods. `h6_nonuniform_len12_search.cpp` checks all 2,985,984 maps with image lengths 1/2 and finds zero local survivors. `h6_nonuniform_one_len3_factor_verify.cpp` checks all 40,310,784 maps with exactly one length-3 image and five length-1/2 images, again finding zero local survivors. Its 12 certificates are independently replayed from actual source factors by `verify_h6_nonuniform_one_len3_f10_witnesses.py`.

### Exactly two length-3 images

There are \(15\cdot27^2\cdot12^4=226,748,160\) maps in this profile. The direct enumerator `h6_nonuniform_two_len3_search.cpp` scans the mapped prefix \(g(h_6^3(a))\) and finds period-2-to-5 squares for 226,747,692 maps. It records the other 468 maps. Of those 468, 114 have a period-2-to-5 square in \(g(h_6^5(a))\); the remaining 354 have no such square in \(g(h_6^6(a))\), but each has an explicit period-6 square there. The two witness tables are `h6_nonuniform_two_len3_small_witnesses.tsv` and `h6_nonuniform_two_len3_large_witnesses.tsv`. `verify_h6_nonuniform_two_len3_certificates.py` reconstructs all prefixes, checks the residual-set partitions, verifies the short-square witnesses, confirms the 354 large-square witnesses, and checks equal Parikh vectors.

All three finite source prefixes are prefixes of \(h_6^\omega(a)\), since \(h_6(a)\) begins with `a`. Thus every listed square is a genuine factor of the infinite coded word.

## Prior-work boundary

This family includes two previously covered uniform subfamilies. The all-length-1 case consists of \(3^6=729\) maps, covered by the [letter-coding certificate](../h6-letter-codings/proof.md). The all-length-2 case consists of \(9^6=531,441\) maps, covered by the uniform length-two sweep. The incremental part in the no-length-3 stratum is the \(12^6-3^6-9^6=2,453,814\) mixed profiles. The one-length-3 and two-length-3 strata add another 267,058,944 nonuniform maps; neither stratum includes a uniform length-3 map.

The public project ledger records its uniform sweeps separately from the nonuniform layer ([claim ledger](https://github.com/word-structures/combinatorics-on-words-research/blob/main/MATH_CLAIMS.md#L362), [open-question ledger](https://github.com/word-structures/combinatorics-on-words-research/blob/main/OPEN_RESEARCH_QUESTIONS.md)). Targeted searches did not locate this exact one/two-length-3 profile result. Priority remains unestablished.

## Sources and status

Rao and Rosenfeld state Mäkelä’s Problem 1, give \(h_6\), prove its fixed point abelian-square-free, and prove the weaker ternary result avoiding periods greater than 5. Fici and Puzynina state the only-trivial-abelian-squares question as Conjecture 20 and say it remains unproved. Keränen’s online article records the original question among problems posed by Mäkelä and cites the 2002 Turku thesis.

The theorem does not cover three or more length-3 images, any length-4-or-longer image, empty images, another source word, or arbitrary infinite ternary words.

## Reproduction

Run `bash replay.sh` from this directory with Bash, a C++17 compiler (`g++` by default), Python 3 and `shasum`. The script verifies the manifest, rebuilds all six enumerators and checkers in a fresh temporary directory, regenerates all nine TSV files, and compares each with the certified table in [evidence](evidence/). All 354 witnesses in the last table have half-length 6.

## References

- Rao and Rosenfeld, “Avoiding two consecutive blocks of same size and same sum over \(\mathbb{Z}^2\),” Problem 1, \(h_6\), and the period-5 construction: https://arxiv.org/abs/1511.05875 (SIAM J. Discrete Math. 32(4), 2018, DOI 10.1137/17M1149377).
- Fici and Puzynina, “Abelian Combinatorics on Words: a Survey,” Conjecture 20: https://arxiv.org/abs/2207.09937.
- Vesa Keränen, “New Abelian Square-Free DT0L Languages Over 4 Letters,” §8, Problem 1: https://algebra.fi/keranen/ias2002/NewAbelianSquare-FreeDT0L-LanguagesOver4Letters.html.
