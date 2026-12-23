import os
from operator import mul

name = os.listdir('/input')[0]
with open('/input/' + name, 'rb') as f:
    data = f.read()
letters = data.translate(bytes(32 if 48 <= i <= 57 else i for i in range(256))).split()
counts = data.translate(bytes(32 if 97 <= i <= 122 else i for i in range(256))).split()
out = b''.join(map(mul, letters, map(int, counts)))
with open('/output/' + name[:-3] + '.out', 'wb') as f:
    f.write(out)
    f.write(b'\n')
