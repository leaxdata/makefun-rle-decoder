import os
from operator import mul

name = os.listdir('/input')[0]
with open('/input/' + name, 'rb') as f:
    data = f.read()
letters = data.translate(bytes.maketrans(b'0123456789', b' ' * 10)).split()
counts = data.translate(bytes.maketrans(b'abcdefghijklmnopqrstuvwxyz', b' ' * 26)).split()
out = b''.join(map(mul, letters, map(int, counts)))
with open('/output/' + name[:-3] + '.out', 'wb') as f:
    f.write(out)
    f.write(b'\n')
