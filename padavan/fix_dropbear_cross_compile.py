import sys

p = sys.argv[1]
data = open(p, 'rb').read()

old = b'\tautoreconf -v; \\\n\t./configure \\\n'
new = (
    b'\tautoreconf -v; \\\n'
    b'\tac_cv_func_crypt=yes '
    b'ac_cv_lib_crypt_crypt=yes '
    b"ac_cv_func_basename=yes ac_cv_search_basename='none required' "
    b'./configure \\\n\t\t--disable-harden \\\n'
)

assert data.count(old) == 1, 'expected one configure invocation, got %d' % data.count(old)
newdata = data.replace(old, new, 1)
assert newdata.count(b'ac_cv_func_crypt=yes') == 1
assert newdata.count(b'ac_cv_func_basename=yes') == 1
assert newdata.count(b'--disable-harden') == 1
assert newdata.count(b'\r') == data.count(b'\r'), 'CRLF count changed'
open(p, 'wb').write(newdata)
print('OK: dropbear cross-compile cache vars + --disable-harden injected')
