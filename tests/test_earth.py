# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from earth_matrix import audit, auc, brier
from repair import audit as repair_audit

def test_auc_perfect(): assert auc([2, 3], [0, 1]) == 1.0
def test_brier_zero(): assert brier([0, 1], [0, 1]) == 0.0
def test_gate_delta(): assert audit(1)['gate_delta'] == 0.0
def test_ppv_low(): assert audit(1)['ppv'] < 0.10
def test_repair_runs(): assert repair_audit(3)['score'] >= 4
