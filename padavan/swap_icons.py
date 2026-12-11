import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()

# WiFi row: <tr id="row_radio"> ... </tr>
m1 = re.search(r'[ \t]*<tr id="row_radio">.*?</tr>\s*', s, re.S)
assert m1, 'row_radio not found'
wifi = m1.group(0)
assert 'iconRouter' in wifi, 'wifi block missing iconRouter'

# next row = client list, must immediately follow
rest = s[m1.end():]
m2 = re.match(r'[ \t]*<tr>.*?</tr>\s*', rest, re.S)
assert m2, 'following tr not found'
client = m2.group(0)
assert 'iconClient' in client, 'following tr is not the client row'

swapped = s[:m1.start()] + client + wifi + rest[m2.end():]
assert swapped != s
assert len(swapped) == len(s), 'SIZE CHANGED: %d -> %d' % (len(s), len(swapped))
# verify in the HTML body region (after </head>) — each icon div appears exactly once there
body = swapped.split('</head>', 1)[1]
assert body.count('id="iconClient"') == 1 and body.count('id="iconRouter"') == 1, 'body icon count wrong'
assert body.index('id="iconClient"') < body.index('id="iconRouter"'), 'order wrong after swap'
open(p, 'w', encoding='utf-8', newline='').write(swapped)
print('OK: swapped, size %d, client before router' % len(swapped))
