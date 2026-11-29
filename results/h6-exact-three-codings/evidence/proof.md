# Exact-three length-3 images force a small abelian square

**Claim type:** a finite exhaustive-computation theorem about one fixed point. It does not settle Mäkelä's conjecture or establish external priority.

## Statement

Let the 3-uniform morphism h6 on {a,b,c,d,e,f} be

| Letter | Image |
| --- | --- |
| a | ace |
| b | adf |
| c | bdf |
| d | bdc |
| e | afe |
| f | bce |

Let h6^omega(a) be its fixed point. For every non-erasing morphism g from {a,b,c,d,e,f} to nonempty ternary words with exactly three images of length 3 and the other three images of length 1 or 2, the infinite word g(h6^omega(a)) contains an abelian square of half-length K in {2,3,4,5,6}. Every witness found here is already in

    h6^3(a) = acebdfafeadfbdcbceacebceafe.

An abelian square of half-length K is a factor UV with |U|=|V|=K and equal ternary Parikh vectors.

There are exactly

    binomial(6,3) * 27^3 * 12^3 = 680,244,480

labelled maps in this family: choose the three long-image positions, choose each length-3 image in 27 ways, and each remaining length-1-or-2 image in 3+9=12 ways.

## Exhaustive coverage

The twenty choices of long-image positions split into two disjoint groups of ten.

### The ten profiles containing a

Lab 14's C++17 search examines all 10 * 27^3 * 12^3 = 340,122,240 maps, all starts, and all half-lengths 2 through 5 in g(h6^3(a)). It finds a K=2..5 square for 340,121,442 maps. The remaining 798 maps are listed in the survivor table. Their explicit certificates give a K=6 square in the same mapped prefix.

### The ten profiles omitting a

Lab 49 first uses an exact local prune. The source prefix h6^3(a) contains 14 distinct adjacent-letter pairs. For any pair whose two letters both receive length-3 images, equal Parikh vectors of those images give a K=3 square in their concatenation. Exhausting this condition removes 94,919,040 maps. The search scans all starts and K=2..5 for the other 245,203,200 maps; it finds a square for 245,202,918 and lists the 282 remaining maps. Each listed map has an explicit K=6 square in g(h6^3(a)).

Thus the disjoint totals are:

| Witness half-length | Number of maps |
| --- | ---: |
| K=2..5, including the local K=3 prune | 680,243,400 |
| K=6 certificates for the residuals | 1,080 |
| Total | 680,244,480 |

The replay regenerates both survivor sets and all K=6 certificate tables, checks them byte-for-byte against the included expected tables, validates every listed offset and factor, confirms that no residual has a K=2..5 square, and checks the profile and count partition.

Finally, h6(a)=ace begins with a. Hence h6^n(a) are nested prefixes of h6^omega(a). Since g is non-erasing, each finite witness in g(h6^3(a)) remains a factor of g(h6^omega(a)). This proves the stated finite-family result.
