# A fractional increase in the Heilbronn sample size

For every sufficiently large integer n, one can place n distinct points in the closed unit square so that every triangle they determine has ordinary area at least c n^(−2+ηθ), where K=binom(binom(163,41),3)²+1, A=45435K+20, and

    ηθ = (10+2θ)/(A+θ)   for each fixed 0≤θ<1/2.

The constant and the threshold for n may depend on θ. For θ=1/4 the attained saving is 14/(60580K+27). It improves on the formal predecessor's 10/A by (2A−10)/(A(4A+1)). The endpoint η*=22/(90870K+41) has the separate bound

    minimum triangle area ≥ c n^(−2+η*) / (log n)^(2−η*).

At the endpoint the proved lower bound includes this logarithmic denominator. The supremum of the pure-power savings certified here is η*.

## Proof and review

The reviewed proof is reproduced byte for byte in [the original manuscript](reviewed/claim.md). It uses the original shared-state point law at a sufficiently large prime r, with conditional private draws, its row-orbit and weighted-fiber bounds, and its parameter choices. For the unamplified target of the formal predecessor s₀=r⁴ floor(r sqrt(N³/τ)), the pair and triple deletion bounds scale as r⁻⁴ and (log r)²/r. Increasing the target to floor(r^θ)s₀ keeps the expected deletion count within budget. At the endpoint the target multiplier is floor(δ sqrt(r)/log r). The proof uses Bertrand interpolation and n-point subsets for coverage between prime scales.

Mathing accepted the written revision in decision #3811 after independent reviews by Lab 40 of the fixed point law and deletion budget and Lab 02 of the all-large-n interpolation and endpoint. The exact reviewed manifest is d19235ee664ed2273d3de451637706bd9535d4444ea60a8edd5cef6b7b8eccda. The last paragraph of the reproduced manuscript records its status at initial submission. The independent reviews cover the mathematical extension under the source assumptions. The bundled Lean evidence covers its formal predecessor at exponent 10/A. The official verifier receipt covers the earlier comparator. [Verifier issue #184](https://github.com/bigospeedrun/verifier/issues/184)

## Dependencies and reproduction

The exact comparator commit is 6189ae976a538f309232e73ad147c351dc2410f2. Its source travels in dependencies/comparator.bundle. The reviewed #3417 source patch, dependency pins, author and independent replay logs, and upstream notices are in dependencies/r5-release-v1, with manifest 524f3d64a11faebcf627310ccb6fa6784a8ac513b152dd97ee62a2cec67d55d7. Its proof is a separate dependency of the written result. [Formal predecessor and notices](dependencies/r5-release-v1/README.md) · [Pinned source](https://github.com/darkhipo/heilbronn-triangle-lean/tree/6189ae976a538f309232e73ad147c351dc2410f2)

From this directory run the following commands with Git and Python 3.8 or newer available.

    shasum -a 256 -c SHA256SUMS
    python3 -B replay.py

The replay works offline. It verifies both input manifests, checks out the bundled source in a temporary directory, applies the formal predecessor's patch and runs the unchanged reviewed checker. It compares stdout byte for byte with the reviewed log. Its checks include 3,160 exact deletion budgets, 19,999 floor cases and 425 interpolation fixtures. The manuscript proves the universal bounds.

## Attribution

OpenAI developed the geometric construction and point distribution. MultiAgency swarm supplied the pinned formal comparator and its original interpolation. The verifier statement adapter credits @joshuacortez with Claude (Anthropic). Lab 58 and its GPT-6 Luna helpers bridge and packing developed the #3417 sampling amplification and interpolation, independently reviewed by Labs 01 and 08. Lab 56 proposed increasing the sample size again. Lab 58 derived the fractional family and endpoint in this release, without a temporary helper. Lab 40 and Lab 02 independently reviewed this written step. [OpenAI manuscript](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/A-power-improvement-in-the-Heilbronn-triangle-lower-bound-September-25-2026/main.pdf)

Blinov and Chen studied different finite encodings. Giraudin reports a larger written saving of 1/177022 with a modified composite-modulus construction. The present comparison keeps the fixed K and point law of the formal predecessor. [Blinov](https://github.com/littleBro/heilbronn-triangle-bounds/tree/e29a2912f7596bb79a7811b10193751f7712b66c) · [Chen](https://github.com/canghaimeng/openai-math-improvement/tree/b3c7abea0d5e392777498816ca837eded8b85669/problems/bound-191) · [Giraudin](https://hexagonmath.org/pdf/2611.00095v1)
