import sys
p = sys.argv[1]
data = open(p, 'rb').read()

exact = {
    b'{ "wl_radio_x", "1" }': b'{ "wl_radio_x", "0" }',
    b'{ "rt_radio_x", "1" }': b'{ "rt_radio_x", "0" }',
}
for old, new in exact.items():
    assert data.count(old) == 1, 'expected exactly one %r, got %d' % (old, data.count(old))

newdata = data
for old, new in exact.items():
    newdata = newdata.replace(old, new, 1)

assert newdata != data
assert newdata.count(b'"wl_radio_x", "0"') == 1
assert newdata.count(b'"rt_radio_x", "0"') == 1
assert newdata.count(b'\r') == data.count(b'\r'), 'CRLF changed'
assert len(newdata) == len(data), 'size changed unexpectedly'

open(p, 'wb').write(newdata)
print('OK: default radios disabled (wl_radio_x=0, rt_radio_x=0)')
