"""Independent replay of the h6 letter-to-letter coding obstruction."""
from collections import Counter
from itertools import product
from pathlib import Path

if not __debug__:
    raise SystemExit('Run the certificate checker without Python optimization.')

H = {
    'a': 'ace', 'b': 'adf', 'c': 'bdf',
    'd': 'bdc', 'e': 'afe', 'f': 'bce',
}
LETTERS = 'abcdef'

# Directly generate an iterate, separately from the closure construction in the search.
w = 'a'
for _ in range(6):
    w = ''.join(H[ch] for ch in w)
direct_f10 = {w[i:i+10] for i in range(len(w)-9)}

# The finite source-factor set is listed by the exact search's certificate rows.
rows = Path(__file__).with_name('h6_coding_certificate.tsv').read_text().splitlines()[1:]
seen = set()
for line in rows:
    code_s, source, output, p_s, i_s, square = line.split('\t')
    assert len(code_s) == 6 and len(source) == len(output) == 10
    code = dict(zip(LETTERS, map(int, code_s)))
    assert source in direct_f10
    assert ''.join(str(code[ch]) for ch in source) == output
    p, i = int(p_s), int(i_s)
    assert 2 <= p <= 5 and 0 <= i <= len(output) - 2*p
    assert len(square) == 2*p
    assert output[i:i+p] == square[:p]
    assert output[i+p:i+2*p] == square[p:]
    assert Counter(square[:p]) == Counter(square[p:])
    seen.add(code_s)
assert len(rows) == 729 and len(seen) == 729
assert seen == {''.join(map(str, v)) for v in product(range(3), repeat=6)}
print('direct h6^6 length:', len(w))
print('certificate assignments verified:', len(seen))
print('all source factors, output images, and square witnesses verify')
