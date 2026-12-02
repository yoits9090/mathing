"""Enumerate short shared-edge patterns, then run the frozen batch checker on global shuffles."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import factorial
import random
import sys
from unittest.mock import patch

sys.dont_write_bytecode = True
import check_order as order


def favorable(entry, expensive, outgoing):
    return entry < expensive < outgoing or expensive < outgoing < entry or outgoing < entry < expensive


def enumeration(length):
    size = 2 * length + 1
    histogram = Counter()
    for ranks in permutations(range(size)):
        bits = tuple(favorable(ranks[i], ranks[length+1+i], ranks[i+1]) for i in range(length))
        histogram[bits] += 1
    assert len(histogram) == 2**length
    assert set(histogram.values()) == {factorial(size) // 2**length}
    print('adjacent vertices', length, 'patterns', len(histogram), 'orders per pattern', min(histogram.values()))


def trial(m, dense, seed):
    observed = {}
    def shuffled(data, mode):
        edges = list(data['edges'])
        random.Random(seed).shuffle(edges)
        ranks = {(u,v): i for i,(u,v,w) in enumerate(edges)}
        assert len(ranks) == len(edges)
        t,h = data['t'],data['h']
        count = scans = batches = 0
        expected = Fraction(0)
        for block in range(data['blocks']):
            for comb in range(data['copies']):
                s = block*data['vertices'] + comb*(data['a']+h)
                y = s + data['a']
                bits = [favorable(ranks[y+j-1,y+j], ranks[s+j,y+j], ranks[y+j,y+j+1])
                        for j in range(h)]
                for i in range(t,h,t):  # one-based first selected index
                    batches += 1
                    delay = next((d for d in range(t) if bits[i-1+d]), None)
                    if delay is None:
                        scans += t
                    else:
                        count += 1
                        scans += 3+4*(h-i)-3*delay
                    expected += 4*(h-i) + Fraction(4*(t-h+i),2**t)
        observed.update(scans=scans, favorable=count, batches=batches,
                        expected_scans=expected, expected_favorable=Fraction(batches*(2**t-1),2**t))
        nr,adj,slots = order.ref.degree_reduce(data['n'],edges,data['delta'])
        assert nr == data['N'] and slots == data['slots']
        return adj

    counted = [0,0]
    end = order.serial.Audit.end
    def counted_end(s,level,z):
        if level == 1 and s.counting and s.pattern[s.index][1] is not None:
            counted[0] += s.scans[0]
            counted[1] += s.scans[1]
        end(s,level,z)

    with patch.object(order,'permute',shuffled), patch.object(order.serial.Audit,'end',counted_end):
        order.verify(m,dense,'global-shuffle-'+str(seed))
    assert counted == [observed['scans']]*2
    print('seed',seed,'favorable',observed['favorable'],'of',observed['batches'],
          'ideal means (favorable, scans per pass)',observed['expected_favorable'],observed['expected_scans'])


if __name__ == '__main__':
    enumeration(2)
    enumeration(3)
    for seed in (0,1,2859):
        trial(16384,False,seed)
    trial(98304,True,2859)
    trial(98304,False,2859)
