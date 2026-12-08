"""Checks every Python snippet shown in the app (they are display-only).

Usage: python3 scripts/check-python.py   (or: npm run check:python)

Each `# #region name` block must compile and run (so every def/class is valid).
Step markers (`# @step`) must trail a line of code.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'src'
REGION = re.compile(r'^# #region (\S+)[^\n]*\n(.*?)^# #endregion', re.S | re.M)
PRELUDE = """
from __future__ import annotations
class TreeNode:
    def __init__(self, val): self.val = val; self.left = None; self.right = None
class ListNode:
    def __init__(self, val): self.val = val; self.next = None
"""

errors, regions = [], 0
files = sorted(ROOT.rglob('*.py'))
for f in files:
    src = f.read_text()
    for m in REGION.finditer(src):
        regions += 1
        name, body = m.group(1), m.group(2)
        label = f'{f.relative_to(ROOT)}#{name}'
        try:
            exec(compile(PRELUDE + body, label, 'exec'), {'__name__': 'check'})
        except Exception as e:  # noqa: BLE001
            errors.append(f'{label}: {type(e).__name__}: {e}')
    for i, line in enumerate(src.splitlines(), 1):
        if re.match(r'^\s*# @[\w-]+\s*$', line):
            errors.append(f'{f.relative_to(ROOT)}:{i}: step marker on a line with no code')

print(f'Checked {regions} Python snippets from {len(files)} files.')
if errors:
    print('\n'.join(errors))
    print(f'\n{len(errors)} error(s).')
    sys.exit(1)
print('All Python snippets compile and run.')
