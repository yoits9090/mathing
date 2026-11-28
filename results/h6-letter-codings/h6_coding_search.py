"""Exact search over all letter-to-letter codings of h6^omega(a).

For each coding g:{a,...,f}->{0,1,2}, test every length-10 factor of
h6^omega(a). Since every forbidden abelian square of half-length 2..5 has
length <=10, the test is complete for this finite family.
"""
from collections import Counter
from itertools import product
from pathlib import Path

H = {
    'a': 'ace', 'b': 'adf', 'c': 'bdf',
    'd': 'bdc', 'e': 'afe', 'f': 'bce',
}
LETTERS = tuple('abcdef')


def windows(s, k):
    return {s[i:i+k] for i in range(len(s)-k+1)}


def exact_bigrams():
    """Least closure of internal and substituted-boundary bigrams."""
    reachable = {'a'}
    while True:
        more = reachable | {ch for x in reachable for ch in H[x]}
        if more == reachable:
            break
        reachable = more
    pairs = {H[x][i:i+2] for x in reachable for i in range(2)}
    while True:
        more = pairs | {H[x][-1] + H[y][0] for x, y in pairs}
        if more == pairs:
            return pairs
        pairs = more


def exact_factors_10():
    # Any length-4 source factor is contained in h6(xy) for some source bigram xy.
    f4 = set()
    for xy in exact_bigrams():
        f4 |= windows(H[xy[0]] + H[xy[1]], 4)
    # Any length-10 fixed-point factor is contained in h6(u) for a source
    # factor u of length at most 4; h6 is 3-uniform and h6^omega(a)=h6(h6^omega(a)).
    f10 = set()
    for u in f4:
        f10 |= windows(''.join(H[ch] for ch in u), 10)
    return f4, f10


def first_bad_square(w):
    for p in range(2, 6):
        for i in range(len(w)-2*p+1):
            if Counter(w[i:i+p]) == Counter(w[i+p:i+2*p]):
                return p, i, w[i:i+2*p]
    return None


def main():
    f2 = exact_bigrams()
    f4, f10 = exact_factors_10()
    print('exact h6 factor counts: |F2|=%d |F4|=%d |F10|=%d' %
          (len(f2), len(f4), len(f10)))
    certificates = []
    survivors = []
    for values in product(range(3), repeat=6):
        code = dict(zip(LETTERS, values))
        witness = None
        for factor in sorted(f10):
            out = ''.join(str(code[ch]) for ch in factor)
            bad = first_bad_square(out)
            if bad is not None:
                p, i, square = bad
                witness = (factor, out, p, i, square)
                break
        if witness is None:
            survivors.append(''.join(map(str, values)))
        else:
            factor, out, p, i, square = witness
            certificates.append((''.join(map(str, values)), factor, out, p, i, square))
    cert_path = Path(__file__).with_name('h6_coding_certificate.tsv')
    with cert_path.open('w') as f:
        f.write('coding_abcdef\tsource_factor\toutput_factor\tperiod\tstart\tsquare\n')
        for row in certificates:
            f.write('\t'.join(map(str, row)) + '\n')
    print('letter-to-letter codings checked:', 3**6)
    print('locally admissible codings:', len(survivors))
    print('explicit counterexample rows:', len(certificates))
    print('certificate:', cert_path.name)
    if survivors:
        print('LOCAL SURVIVORS:', ' '.join(survivors))
    else:
        print('RESULT: every letter-to-letter coding has a period-2..5 square.')


if __name__ == '__main__':
    main()
