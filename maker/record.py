# the record of what is on the watch, kept encrypted: record.py seal|open <in> <out> <key>
import sys,os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
m,a,b,k=sys.argv[1:5];c=AESGCM(bytes.fromhex(k));d=open(a,'rb').read()
if m=='seal':n=os.urandom(12);d=n+c.encrypt(n,d,b'record')
else:d=c.decrypt(d[:12],d[12:],b'record')
open(b,'wb').write(d)
