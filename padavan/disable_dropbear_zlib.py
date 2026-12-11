import sys
p = sys.argv[1]
data = open(p, 'rb').read()
old = b'--enable-zlib'
new = b'--disable-zlib'
assert data.count(old) == 1, 'expected one --enable-zlib, got %d' % data.count(old)
newdata = data.replace(old, new, 1)
assert newdata.count(b'--disable-zlib') == 1
assert newdata.count(b'\r') == data.count(b'\r')
open(p, 'wb').write(newdata)
print('OK: dropbear zlib disabled')
