# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import math, random
from earth_matrix import auc, gen, split

def audit(seed):
    rng = random.Random(seed); r = {}
    x, y = gen(rng, n=4000, strength=0.0); p, n = split(x, y)
    r['R01'] = 0.42 <= auc(p, n) <= 0.58; r['auc0_big'] = auc(p, n)
    # utility: benefit TP - cost FP, tailored threshold by base rate
    def util(thr, base):
        xx, yy = gen(rng, n=2000, p=base, strength=1.2)
        tp = sum(1 for a, t in zip(xx, yy) if t and a > thr)
        fp = sum(1 for a, t in zip(xx, yy) if not t and a > thr)
        return tp - 0.2 * fp
    tailored = util(2.0, 0.001) + util(0.5, 0.2)
    uniform = util(1.0, 0.001) + util(1.0, 0.2)
    r['R02'] = tailored > uniform; r['util'] = (tailored, uniform)
    def anch_util(a):
        prot = math.cos(0.9/(1+a)); err = abs(0.8) * a/(1+a)
        return prot - 0.5*err
    r['R03'] = anch_util(4) > anch_util(1) and anch_util(4) > anch_util(16)
    # fragment worst-case quarter erasure
    vec = [rng.gauss(0, 1) for _ in range(64)]
    def fid(keep):
        f = [vec[i] if i in keep else 0 for i in range(64)]
        return sum(a*b for a, b in zip(vec, f))/math.sqrt(sum(a*a for a in vec)*sum(b*b for b in f) or 1)
    cont_worst = min(fid(set(range(q*16, q*16+16)) - set(range(q*16, q*16+16))) for q in range(4))
    strided = set(range(0, 64, 4))
    strided_worst = min(fid(strided - set(range(q*16, q*16+16))) for q in range(4))
    r['R04'] = strided_worst > cont_worst; r['frag_worst'] = (cont_worst, strided_worst)
    # concave utility over lead time
    U = [(t, 2*(1-math.exp(-0.8*t)) - 0.25*t) for t in [0.5*i for i in range(1, 13)]]
    best = max(U, key=lambda z: z[1])[0]
    r['R05'] = 0.5 < best < 6.0; r['lead_best'] = best
    ppv = lambda p: 0.9*p/(0.9*p + 0.01*(1-p))
    r['R06'] = ppv(0.05) > ppv(0.001) + 0.3; r['ppv2'] = (ppv(0.001), ppv(0.05))
    r['score'] = sum(1 for k in r if k.startswith('R') and r[k])
    return r

if __name__ == '__main__':
    for name, seed in [('C', 777001), ('D', 777002)]:
        r = audit(seed); print(name, r['score'], '/6', r)
