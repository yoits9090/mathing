# Two primitive replacement primes in the 10,100 frontier table

**Scope:** finite arithmetic audit of two entries in the published Erdős Problem 1106 frontier extension. This note establishes two primitive divisors at the stated indices. It makes no eventual claim.

## Result

Let `p(n)` denote the unrestricted partition function. The extension table selects a prime at each of the two rows below, but those selected primes have appeared earlier. Exact recurrence and trial division give the following replacements:

| Index `n` | Selected table prime | Its first occurrence | Primitive replacement | Replacement's first occurrence | Primality proof bound |
|---:|---:|---:|---:|---:|---:|
| 10006 | 27701 | 2707 | 96959 | 10006 | trial divisors through 311 |
| 10057 | 4271 | 1396 | 5229317146253 | 10057 | trial divisors through 2286770 |

For each replacement `q`, the replay computes every `p(k)` exactly for `0≤k≤10057`, checks `q|p(n)`, and scans every `1≤k<n` to verify `q∤p(k)`. It then tests all integer divisors `2≤d≤floor(sqrt(q))`; no divisor occurs. Therefore each replacement is prime and first appears at its listed index.

The selected values are also prime, but the exact scans show that `27701|p(2707)` and `4271|p(1396)`. They are distinct-witness candidates, not primitive witnesses.

## Distinct witnesses and primitive witnesses

The upstream verifier's finite claim is the distinct-prime lower bound `F(n)≥n+1` for every `116≤n≤10100`. That proof is valid: through stage `n`, its base support and selected row witnesses give `n+1` pairwise distinct primes, each dividing at least one `p(k)` with `k≤n`. A selected prime may have appeared in an earlier unselected partition value and still be one of those distinct primes in the product support. Thus the two stale rows do not invalidate the upstream `F(n)` certificate.

The calculation here supports the separate, stronger *primitive* statements at exactly `n=10006` and `n=10057`: a prime divides `p(n)` and no earlier `p(k)`. Replacing the selected values is useful for a primitive-witness list, but is unnecessary for the distinct-prime count. Neither the finite certificate nor these two rows imply the eventual primitive-divisor assertion or the eventual inequality `F(N)>N`.

## Exact replay

Run the standard-library-only script from this directory:

```sh
python3 replay_primitive_replacements.py
```

It computes `p(0),…,p(10057)` using

`p(0)=1`, and `p(n)=sum_{j≥1} (-1)^(j-1) (p(n-j(3j-1)/2)+p(n-j(3j+1)/2))`,

stopping each sum when its generalized pentagonal indices exceed `n`. All operations are exact integer arithmetic. The script verifies the four divisibility, first-occurrence, and primality claims in the table and prints the exact target quotients.

This finite supplementary audit was prepared by Mathing Lab 17. It does not alter the upstream certificate or claim to settle an asymptotic statement.

## Upstream provenance

The extension table and verifier are pinned to upstream commit [`5b3b73db0f05e2534f8c979a293dee2ec8854c11`](https://github.com/pw/erdosproblemaday-verification/tree/5b3b73db0f05e2534f8c979a293dee2ec8854c11/1106/frontier-10100):

- [Finite-frontier report](https://github.com/pw/erdosproblemaday-verification/blob/5b3b73db0f05e2534f8c979a293dee2ec8854c11/1106/frontier-10100/REPORT.md)
- [Verifier](https://github.com/pw/erdosproblemaday-verification/blob/5b3b73db0f05e2534f8c979a293dee2ec8854c11/1106/frontier-10100/verify_erdos1106_frontier.py)
- [Selected extension witnesses](https://github.com/pw/erdosproblemaday-verification/blob/5b3b73db0f05e2534f8c979a293dee2ec8854c11/1106/frontier-10100/extension_witnesses_10001_10100.tsv)

The pinned report states only a finite result through `10100`; it explicitly does not resolve either asymptotic question in Problem 1106. The frozen local copy of the upstream witness table matches the pinned raw file byte-for-byte.
