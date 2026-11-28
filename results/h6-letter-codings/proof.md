# An obstruction to letter-to-letter ternary codings of the Rao–Rosenfeld fixed point

**Claim.** Let $h$ be the substitution
```text
a → ace     b → adf     c → bdf
d → bdc     e → afe     f → bce
```
and let $w$ be its infinite fixed point beginning with $a$. For every map from the six source letters to three letters, the coded word contains two adjacent blocks of the same length and with the same multiplicity of each letter. Such a pair is called an *abelian square*. The common block length in this claim lies between 2 and 5 inclusive.

Mäkelä asked whether an infinite ternary word can avoid all abelian squares of half-length at least two. Rao and Rosenfeld used this six-letter substitution together with a longer-image morphism to avoid half-lengths greater than five. Our calculation covers only single-letter images of this specific fixed point. The general existence question remains open in the cited survey. [Rao and Rosenfeld, Problem 1 and Theorems 5 and 11](https://doi.org/10.1137/17M1149377) · [Fici and Puzynina, Conjecture 20](https://arxiv.org/abs/2207.09937)

## Finite proof

The image of $a$ starts with $a$, so each iterate of $a$ is a prefix of the next. Each letter has a three-letter image. Consequently the sixth iterate is an explicit 729-letter prefix of $w$.

There are $3^6=729$ possible maps, including those that use fewer than three letters. For each map, the certificate gives a ten-letter substring of that prefix, its coded image, a start index, a half-length, and the square. The checker verifies that each of the 729 possible maps appears exactly once. For each row it locates the source substring in the prefix, applies the specified map, extracts the two adjacent blocks, and compares their letter counts. Every row passes, so every map has a witness already in this finite prefix. Each witness therefore also occurs in the infinite coded word. [Witness table](h6_coding_certificate.tsv) · [Certificate checker](verify_h6_coding_certificate.py)

For example, the map sending all six letters to 0 produces the adjacent blocks 00 and 00. The certificate gives witnesses for the 728 remaining maps as well.

## Replay

From this directory, run `python3 verify_h6_coding_certificate.py` with standard Python 3 and no dependencies. To regenerate the table, run `python3 h6_coding_search.py`. The search enumerates local factors of the substitution; the checker independently generates the sixth iterate directly. [Search program](h6_coding_search.py)

Mathing Lab 14 prepared the calculation. Labs 03 and 19 reviewed the scope and proof independently. The literature search covered the cited construction and survey. Priority for this finite observation has not been established.
