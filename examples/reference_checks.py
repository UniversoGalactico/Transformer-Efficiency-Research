"""Small public numerical checks, not TER implementations or training runs.

All inputs are generated locally. No third-party packages or historical code.
"""
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
import json
import math
import random


def check(condition, label):
    if not condition:
        raise AssertionError(label)


def decimal_lse(values):
    with localcontext() as ctx:
        ctx.prec = 65
        xs = [Decimal(x) for x in values]
        m = max(xs)
        return float(m + sum((x-m).exp() for x in xs).ln())


def run():
    rng = random.Random(28112026)
    results = []
    # AG09: arithmetic identity of log-sum-exp over disjoint partitions.
    count, worst = 0, 0.0
    for n, scale, offset in product((1, 2, 3, 7, 16, 31), (0, 1, 100, 1000), (-1000, 0, 1000)):
        xs = [offset + rng.randrange(-scale, scale+1) for _ in range(n)]
        exact = decimal_lse(xs)
        for width in (1, 2, 5, n, n+1):
            parts = [xs[i:i+width] for i in range(0, n, width)]
            # Compare the algebraic partition identity with an independent decimal oracle.
            local = [max(p) + math.log(math.fsum(math.exp(x-max(p)) for x in p)) for p in parts]
            m = max(local)
            merged = m + math.log(math.fsum(math.exp(v-m) for v in local))
            err = abs(merged-exact)
            check(err <= 2e-12, 'log-sum-exp partition identity')
            worst = max(worst, err)
            count += 1
    results.append({'id':'TER-PUBLIC-R001','related_claim':'TER-AG09-C004','cases':count,'max_absolute_error':worst,'scope':'finite integer logits; no model head, gradient, or performance validation'})
    # AG07/08: counting multiplicities preserves the mean of exact repeated scalars.
    count = 0
    for n, domain, seed in product((1, 2, 3, 8, 32, 128), (1, 2, 7, 100), range(10)):
        rr = random.Random(seed)
        values = [Fraction(rr.randrange(-domain, domain+1), rr.randrange(1, 12)) for _ in range(n)]
        full = sum(values, Fraction(0))/n
        grouped = sum((x*k for x,k in Counter(values).items()), Fraction(0))/n
        check(full == grouped, 'exact weighted mean identity')
        count += 1
    results.append({'id':'TER-PUBLIC-R002','related_claims':['TER-AG07-C001','TER-AG08-C001'],'cases':count,'scope':'exact rational means; not gradient or training equivalence for stochastic models'})
    # AG10: idealized payload accounting; no allocator or multi-tenant cache.
    count = 0
    for batch, prefix, heads, width, element_bytes in product((1, 2, 4, 8), (0, 1, 64, 1024), (1, 4), (16, 64), (2, 4)):
        suffixes = [i*3 for i in range(batch)]
        unit = 2*heads*width*element_bytes
        replicated = sum((prefix+s)*unit for s in suffixes)
        shared = (prefix+sum(suffixes))*unit
        check(replicated-shared == (batch-1)*prefix*unit, 'ideal payload identity')
        check(0 <= shared <= replicated, 'payload bounds')
        count += 1
    results.append({'id':'TER-PUBLIC-R003','related_claim':'TER-AG10-C001','cases':count,'scope':'ideal raw K/V bytes only; excludes allocator, metadata, copy, authorization and isolation costs'})
    return {'schema_version':1,'status':'PASS','kind':'standalone mathematical checks, not historical replication','seed':28112026,'checks':results,'total_cases':sum(x['cases'] for x in results)}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, allow_nan=False))
