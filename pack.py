import sys,os,numpy as np
from PIL import Image
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
im=Image.open(sys.argv[1]).convert('RGB')
def c(w,h):
    a=np.asarray(im.resize((w,h),Image.LANCZOS)).astype('uint16')
    return ((a[...,0]>>3<<11)|(a[...,1]>>2<<5)|(a[...,2]>>3)).astype('>u2').tobytes()
d=c(240,284)+c(140,163);n=os.urandom(12)
open('face.bin','wb').write(n+AESGCM(bytes.fromhex(sys.argv[2])).encrypt(n,d,None));print(len(d))
