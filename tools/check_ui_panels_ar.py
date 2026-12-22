#!/usr/bin/env python3
"""Every English string the shared dialogs (waraq-libs crates/ui-panels/src/dialog/words.rs) show must have an Arabic
row in locales/ar/common.tsv or in an app's ar file. Strings already known to lack one are listed in
tools/ui_panels_ar_baseline.txt and may only shrink: a string missing and not listed fails the check.

usage: check_ui_panels_ar.py <words.rs> [--write-baseline]"""
import glob, re, sys, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
words = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
english = {e.replace('\\"', '"').replace('\\\\', '\\') for e in re.findall(r'"[\w.]+"\s*=\s*"((?:[^"\\]|\\.)*)"', words)}
have = set()
for f in glob.glob(str(root / 'locales' / 'ar' / '*.tsv')):
    for line in open(f, encoding='utf-8'):
        parts = line.rstrip('\r\n').split('\t')
        if len(parts) >= 3 and parts[2].strip():
            have.add(parts[1])
            if parts[0] == '@plural':
                have.update(parts[1].split('|'))
missing = sorted(english - have)
base_file = root / 'tools' / 'ui_panels_ar_baseline.txt'
if '--write-baseline' in sys.argv:
    base_file.write_text('\n'.join(missing) + '\n', encoding='utf-8')
    print(f'baseline written: {len(missing)}')
    sys.exit(0)
known = set(base_file.read_text(encoding='utf-8').splitlines()) if base_file.exists() else set()
new = [m for m in missing if m not in known]
for m in new:
    print('no Arabic row:', m)
fixed = sorted(known - set(missing))
for m in fixed:
    print('now translated, remove from the baseline:', m)
sys.exit(1 if new or fixed else 0)
