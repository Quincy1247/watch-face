import sys,os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
d=open(sys.argv[1],'rb').read();n=os.urandom(12);open('live.bin','wb').write(n+AESGCM(bytes.fromhex(sys.argv[2])).encrypt(n,d,None));print(len(d))
