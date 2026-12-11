import sys
p = sys.argv[1]
data = open(p, 'rb').read()

# flip these template keys from y -> n (or n -> y for dropbear)
off = [
    'CONFIG_FIRMWARE_ENABLE_IPV6',
    'CONFIG_FIRMWARE_ENABLE_USB',
    'CONFIG_FIRMWARE_INCLUDE_DUMP1090', 'CONFIG_FIRMWARE_INCLUDE_RTL_SDR',
    'CONFIG_FIRMWARE_INCLUDE_UVC', 'CONFIG_FIRMWARE_INCLUDE_AUDIO', 'CONFIG_FIRMWARE_INCLUDE_SERIAL',
    'CONFIG_FIRMWARE_INCLUDE_ARIA', 'CONFIG_FIRMWARE_INCLUDE_ARIA_WEB_CONTROL',
    'CONFIG_FIRMWARE_INCLUDE_FFMPEG_NEW', 'CONFIG_FIRMWARE_INCLUDE_MINIDLNA', 'CONFIG_FIRMWARE_INCLUDE_FIREFLY',
    'CONFIG_FIRMWARE_INCLUDE_TRANSMISSION', 'CONFIG_FIRMWARE_INCLUDE_TRANSMISSION_WEB_CONTROL',
    'CONFIG_FIRMWARE_INCLUDE_OPENVPN', 'CONFIG_FIRMWARE_INCLUDE_SFTP', 'CONFIG_FIRMWARE_INCLUDE_HTTPS',
    'CONFIG_FIRMWARE_INCLUDE_XUPNPD',
    'CONFIG_FIRMWARE_INCLUDE_FTPD', 'CONFIG_FIRMWARE_INCLUDE_SMBD', 'CONFIG_FIRMWARE_INCLUDE_SMBD36',
    'CONFIG_FIRMWARE_INCLUDE_MINIEAP', 'CONFIG_FIRMWARE_INCLUDE_NJIT_CLIENT',
    'CONFIG_FIRMWARE_INCLUDE_VLMCSD',
    'CONFIG_FIRMWARE_INCLUDE_OPENSSH',   # OpenSSH off so dropbear wins
]
on = ['CONFIG_FIRMWARE_INCLUDE_DROPBEAR']

lines = data.split(b'\n')
out = []
seen = {}
for line in lines:
    stripped = line.strip()
    key = stripped.split(b'=', 1)[0].decode() if b'=' in stripped else ''
    if key in off:
        assert stripped in ((key + '=y').encode(), (key + '=n').encode()), 'bad value for %s: %r' % (key, stripped)
        line = (key + '=n').encode()
        seen[key] = 'n'
    elif key in on:
        assert stripped in ((key + '=y').encode(), (key + '=n').encode()), 'bad value for %s: %r' % (key, stripped)
        line = (key + '=y').encode()
        seen[key] = 'y'
    out.append(line)

critical = ['CONFIG_FIRMWARE_INCLUDE_DROPBEAR', 'CONFIG_FIRMWARE_INCLUDE_OPENSSH',
            'CONFIG_FIRMWARE_ENABLE_IPV6', 'CONFIG_FIRMWARE_ENABLE_USB']
missing = set(critical) - set(seen)
assert not missing, 'critical keys not found: %r' % sorted(missing)
optional_missing = set(off + on) - set(seen)
print('note: keys absent in template (skipped): %r' % sorted(optional_missing))
newdata = b'\n'.join(out)
assert newdata != data
assert newdata.count(b'\r') == data.count(b'\r'), 'CRLF changed'
open(p, 'wb').write(newdata)
print('OK: patched %d keys in template' % len(seen))
print('  dropbear=%s openssh=%s ipv6=%s' % (seen['CONFIG_FIRMWARE_INCLUDE_DROPBEAR'], seen['CONFIG_FIRMWARE_INCLUDE_OPENSSH'], seen['CONFIG_FIRMWARE_ENABLE_IPV6']))
