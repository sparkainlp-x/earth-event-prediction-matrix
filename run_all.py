# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import subprocess, sys
for cmd in ([sys.executable, 'earth_matrix.py'], [sys.executable, 'repair.py']):
    print('+', ' '.join(cmd)); subprocess.run(cmd, check=True)
sys.path.insert(0, 'tests')
import test_earth
for name in dir(test_earth):
    if name.startswith('test_'):
        getattr(test_earth, name)(); print('PASS', name)
print('run_all OK')
