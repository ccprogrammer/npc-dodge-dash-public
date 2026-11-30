# Folds the file-level UPPERCASE constants of init.lua into one table K (Lua: max 200 locals per function; the main
# chunk had 210). "local NAME = v" -> "K.NAME = v", every other use NAME -> K.NAME.   python -I fold_constants.py <init.lua>
import re, sys

p = sys.argv[1]
src = open(p, encoding='utf-8').read()
lines = src.split('\n')
KEEP = {'DATA', 'GROUPS', 'CLIPS'}
names = []
decl = re.compile(r'^local ((?:[A-Z][A-Z0-9_]*)(?:\s*,\s*[A-Z][A-Z0-9_]*)*)(\s*=.*)$')
first = None
for i, l in enumerate(lines):
    m = decl.match(l)
    if not m:
        continue
    vs = [v.strip() for v in m.group(1).split(',')]
    if any(v in KEEP for v in vs):
        continue
    names += vs
    lines[i] = ', '.join('K.' + v for v in vs) + m.group(2)
    if first is None:
        first = i
assert first is not None
lines.insert(first, 'local K = {}   -- tuning constants (one local instead of dozens: Lua allows 200 per function)')
out = '\n'.join(lines)
# uses: NAME not preceded by a word char or '.', not followed by a word char
for n in sorted(set(names), key=len, reverse=True):
    out = re.sub(r'(?<![\w.])' + re.escape(n) + r'(?!\w)', 'K.' + n, out)
# the declaration lines were turned into K.NAME already; the pass above must not double them
out = out.replace('K.K.', 'K.')
open(p, 'w', encoding='utf-8', newline='\n').write(out)
print('folded', len(set(names)), 'constants:', ', '.join(sorted(set(names)))[:400])
