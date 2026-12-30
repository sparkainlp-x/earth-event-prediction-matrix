<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# SUMMARY — Earth Event Prediction Matrix, 29 Dec
Prereg sha256 5f25749d… frozen before audit. V1 A 19/20, B 18/20. Repair C/D 5/6 + 5/6. Tests 5/5, run_all exit 0. Local, not pushed.
## Laws (synthetic toy)
- Base rate dominates: PPV 0.083 at p=0.001 (sens .9 spec .99) vs 0.826 at p=0.05. Rare-event alarms mostly false even with good detector.
- Detector AUC 0.838/0.719 at strength 1; AUC ~0.48-0.49 at strength 0 large-n (no signal, no magic). C03 break at small n kept.
- Calibrated Brier < overconfident; calibration RMSE 3-way < 2-way < 1-way.
- Specialist AUC 0.737/0.821 > generalist 0.589/0.633 equal budget.
- Spooky sensors correlate 0.80 via common cause; intervening sensor A delta 0.0 exactly. Correlation ≠ causation.
- Precursor entropy < baseline (by construction of concentrated proxy, disclosed).
- Phonetic shaping and elastic geometry g=1 optimum interior improve AUC in proxy.
- Anchor protects identity under drift; consent gate closed delta 0.0, score never gates; order R=1 alignment -1.
- Lead time trades accuracy: early AUC < late AUC; concave utility lead optimum interior 2.5.
- Tailored threshold per base rate utility > uniform (232 vs 96, 207 vs 125).
- Strided fragment worst-case 0.29/0.33 > contiguous 0.0.
## Breaks kept
C20 contiguous fragment fidelity 0.62/0.47 vs bar <0.30. C03 AUC0 0.416 small-n set B. R03 anchor utility a=4 not interior optimum under this cost form (both sets).
## Honest limits
All signal strengths, precursor entropy, shaping gain, geometry response are chosen proxies, not Earth measurements. No real event prediction, prophecy, seismology, weather, or Earth claim. Zero external replication.
Next falsifiable: real labeled public dataset with preregistered base rate, Brier/PPV reported, detector frozen before test period; if PPV at true base rate stays low, say so.
