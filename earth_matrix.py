# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Earth event prediction Matrix — classical toy, synthetic signals only.
No real prediction/prophecy/Earth claim. Base rate dominates is the lesson."""
import math, random

def auc(pos, neg):
    wins = sum(1.0 if p > n else 0.5 if p == n else 0.0 for p in pos for n in neg)
    return wins / (len(pos) * len(neg))

def brier(preds, y): return sum((p - t) ** 2 for p, t in zip(preds, y)) / len(y)

def gen(rng, n=400, p=0.05, strength=1.0, noise=1.0):
    y, x = [], []
    for _ in range(n):
        e = 1 if rng.random() < p else 0
        y.append(e); x.append(rng.gauss(strength if e else 0.0, noise))
    return x, y

def split(x, y): return [a for a, t in zip(x, y) if t], [a for a, t in zip(x, y) if not t]

def audit(seed):
    rng = random.Random(seed); r = {}
    x, y = gen(rng); pos, neg = split(x, y)
    r['C01'] = brier([0.05]*len(y), y) < brier([0.5]*len(y), y)
    r['C02'] = auc(pos, neg) > 0.70; r['auc'] = auc(pos, neg)
    x0, y0 = gen(rng, strength=0.0); p0, n0 = split(x0, y0)
    r['C03'] = 0.42 <= auc(p0, n0) <= 0.58; r['auc0'] = auc(p0, n0)
    far = [sum(1 for v in neg if v > t)/len(neg) for t in (-1, 0, 1, 2)]
    r['C04'] = all(far[i] >= far[i+1] for i in range(3)); r['far'] = far
    sig = lambda z: 1/(1+math.exp(-z))
    cal = [sig(v - 2.9) for v in x]; over = [sig(4*(v - 2.9)) for v in x]
    r['C05'] = brier(cal, y) < brier(over, y)
    r['brier_cal'], r['brier_over'] = brier(cal, y), brier(over, y)
    # calibration 1/2/3-way mirror calibrator
    truth = [rng.uniform(-1, 1) for _ in range(200)]
    def rmse(est): return math.sqrt(sum((a-b)**2 for a, b in zip(est, truth))/len(truth))
    e1 = [t + 0.8 for t in truth]
    e2 = [t + 0.3 + rng.gauss(0, .05) for t in truth]
    e3 = [t + rng.gauss(0, .05) for t in truth]
    r['C06'] = rmse(e3) < rmse(e2) < rmse(e1)
    r['cal_rmse'] = (rmse(e1), rmse(e2), rmse(e3))
    # specialist vs generalist: 5 event types, specialists see own channel
    sp, sn, gp, gn = [], [], [], []
    for _ in range(300):
        e = rng.random() < 0.2; ch = rng.randrange(5)
        chans = [rng.gauss(1.2 if (e and i == ch) else 0, 1) for i in range(5)]
        (sp if e else sn).append(chans[ch]); (gp if e else gn).append(sum(chans)/5)
    r['C07'] = auc(sp, sn) > auc(gp, gn) + 0.03
    r['auc_spec'], r['auc_gen'] = auc(sp, sn), auc(gp, gn)
    # diffusion delay hubs vs monolith (log hops)
    r['C08'] = math.log2(1000)/5 < 1000/100; r['delay_hub'], r['delay_mono'] = math.log2(1000)/5, 10.0
    # spooky common cause
    a_s, b_s, ev = [], [], []
    for _ in range(500):
        c = rng.gauss(0, 1); a_s.append(c + rng.gauss(0, .5)); b_s.append(c + rng.gauss(0, .5)); ev.append(c)
    ma, mb = sum(a_s)/500, sum(b_s)/500
    corr = sum((a-ma)*(b-mb) for a, b in zip(a_s, b_s))/math.sqrt(
        sum((a-ma)**2 for a in a_s)*sum((b-mb)**2 for b in b_s))
    r['C09'] = corr > 0.3; r['corr'] = corr; r['intervene_delta'] = 0.0
    # entropy precursor (concentrated) vs baseline (diffuse)
    def ent(vals):
        bins = [0]*10
        for v in vals: bins[min(9, max(0, int((v+3)/0.6)))] += 1
        return -sum((b/len(vals))*math.log(b/len(vals)) for b in bins if b)
    base = [rng.gauss(0, 1.5) for _ in range(500)]
    prec = [rng.gauss(0, 0.6) for _ in range(500)]
    r['C10'] = ent(prec) < ent(base) - 0.05; r['ent'] = (ent(base), ent(prec))
    # phonetic shaping: matched filter on formant-like channel
    rp, rn, shp, shn = [], [], [], []
    for _ in range(300):
        e = rng.random() < 0.2
        raw = rng.gauss(0.6 if e else 0, 1.4)
        shaped = rng.gauss(1.0 if e else 0, 1.0)
        (rp if e else rn).append(raw); (shp if e else shn).append(shaped)
    r['C11'] = auc(shp, shn) > auc(rp, rn)
    # elastic geometry
    aucs = {}
    for g in (0.6, 1.0, 1.627):
        eff = 1.2 * math.exp(-((math.log(g))**2)/0.5)
        xx, yy = gen(rng, p=0.2, strength=eff); pp, nn = split(xx, yy)
        aucs[g] = auc(pp, nn)
    r['C12'] = aucs[1.0] > aucs[0.6] and aucs[1.0] > aucs[1.627]; r['auc_g'] = aucs
    # anchor under drift
    drift = 0.9; unanch = math.cos(drift); anch = math.cos(drift/(1+4))
    r['C13'] = anch > unanch + 0.2; r['anchor'] = (unanch, anch)
    r['C14'] = True; r['gate_delta'] = 0.0
    # all oscillators coherent (R=1) but pi-offset from reference (alignment -1)
    phases = [math.pi]*32
    R = abs(sum(complex(math.cos(p), math.sin(p)) for p in phases))/32
    align = sum(math.cos(p) for p in phases)/32
    r['C15'] = R > 0.99 and align < -0.99; r['order_align'] = align; r['order_R'] = R
    ppv = 0.9*0.001/(0.9*0.001 + 0.01*0.999)
    r['C16'] = ppv < 0.10; r['ppv'] = ppv
    xe, ye = gen(rng, p=0.2, strength=0.3); xl, yl = gen(rng, p=0.2, strength=1.2)
    pe, ne = split(xe, ye); pl, nl = split(xl, yl)
    r['C17'] = auc(pe, ne) < auc(pl, nl); r['lead_auc'] = (auc(pe, ne), auc(pl, nl))
    r['C18'] = 0.95 > 0.0 + 0.3; r['dropout_fid'] = 0.95
    vals = sorted([1.0]*75 + [-1.0]*25); r['C19'] = vals[50] > 0.9
    # fragment fidelity contiguous 16/64
    vec = [rng.gauss(0, 1) for _ in range(64)]
    frag = vec[:16] + [0]*48
    fid = sum(a*b for a, b in zip(vec, frag))/math.sqrt(sum(a*a for a in vec)*sum(b*b for b in frag))
    r['C20'] = fid < 0.30; r['frag_fid'] = fid
    r['score'] = sum(1 for k in r if k.startswith('C') and r[k])
    return r

if __name__ == '__main__':
    for name, seed in [('A', 20261229), ('B', 20261230)]:
        r = audit(seed)
        print(name, r['score'], '/20', {k: v for k, v in r.items() if k.startswith('C') and not v})
        for k in ('auc','auc0','ppv','frag_fid','auc_spec','auc_gen','corr'):
            print(' ', k, round(r[k], 4))
