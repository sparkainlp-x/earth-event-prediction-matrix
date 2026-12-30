<!-- SPDX-License-Identifier: AGPL-3.0-only -->
<!-- Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP) -->
# PREREG REPAIR — fresh seeds C/D, bars for old breaks unchanged in record
R01 AUC0 in [0.42,0.58] at n=4000 (C03 was small-n noise, p=0.05 few positives)
R02 tailored threshold per base rate utility > uniform threshold utility
R03 anchor a=4 utility (protection - 0.5*adapt error) > a=1 and > a=16
R04 strided fragment worst-case fidelity > contiguous worst-case
R05 concave utility argmax lead-time interior
R06 PPV rises with base rate: PPV(p=0.05) > PPV(p=0.001) + 0.3 same sens/spec
