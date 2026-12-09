"""Check all closed acceptance intervals for one emitted final phase."""
import json
from math import isqrt
from pathlib import Path

import numpy as np

from vqcc.bitsim import INVSQRT_MAX_X, PRECISION_BITS, invsqrt_reference

TURN = 1 << 64
NUMERATOR = 1 << 130
N = 3_133_452
assert N == INVSQRT_MAX_X and PRECISION_BITS == 24
previous_low = first_high = None
min_gap = min_pair = None
seen = 0
for start in range(1, N + 1, 65536):
    xs = range(start, min(N + 1, start + 65536))
    target, tolerance = invsqrt_reference(np.asarray(xs))
    for x, actual_target, actual_tolerance in zip(xs, target, tolerance, strict=True):
        r = isqrt(NUMERATOR // x)
        assert r*r*x <= NUMERATOR < (r+1)*(r+1)*x
        center = (r + 1) // 2  # unwrapped; x=1 gives one turn
        radius = min(r // (1 << 25), TURN // 2)
        assert center % TURN == int(actual_target) and radius == int(actual_tolerance)
        low, high = center - radius, center + radius
        if previous_low is None:
            first_high = high
        else:
            gap = previous_low - high
            assert gap > 0, (x - 1, x, gap)
            if min_gap is None or gap < min_gap:
                min_gap, min_pair = gap, [x - 1, x]
        previous_low = low
        seen += 1
assert seen == N
wrap_gap = TURN + previous_low - first_high
assert wrap_gap > 0
out = dict(inputs=seen, adjacent_pairs=seen-1, min_adjacent_gap_units=min_gap,
           min_pair=min_pair, circular_seam_gap_units=wrap_gap,
           units_per_turn=TURN, intervals="closed", every_interval_disjoint=True)
result = Path('run/result.json')
result.write_text(json.dumps(out,indent=2)+'\n')
print(result.read_text(),end='')
