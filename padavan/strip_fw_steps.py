import sys
p = sys.argv[1]
data = open(p, 'rb').read()

lines = data.split(b'\n')
exact = {
    b'<#FW_desc1#>': 1,
    b'<li><#FW_desc2#></li>': 1,
    b'<li><#FW_desc3#></li>': 1,
}
found = {k: 0 for k in exact}
out = []
for line in lines:
    stripped = line.strip()
    if stripped in exact:
        found[stripped] += 1
    else:
        out.append(line)

assert found == exact, 'expected lines not found exactly once: %r' % found
new = b'\n'.join(out)

# remaining steps must be intact and re-numbered 1/2/3 by <ol>
for k in (b'<#FW_desc4#>', b'<#FW_desc5#>', b'<#FW_desc6#>'):
    assert new.count(k) == 1, 'missing remaining step: %r' % k
for k in (b'<#FW_desc1#>', b'<#FW_desc2#>', b'<#FW_desc3#>'):
    assert k not in new, 'removed step still present: %r' % k
assert new.count(b'<li>') == data.count(b'<li>') - 2, 'li count wrong'
assert len(new) < len(data), 'size did not shrink'
assert new.count(b'\r') == 0, 'CRLF introduced'

open(p, 'wb').write(new)
print('OK: removed steps 1-3, size %d -> %d' % (len(data), len(new)))
