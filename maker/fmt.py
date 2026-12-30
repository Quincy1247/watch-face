import struct
def parse(b):
    n=b[1];m=b[2];h=dict(id=b[0],num=b[3]|b[4]<<8,anim=struct.unpack_from('<H',b,1400)[0],pad=b[395:400].hex())
    f=[struct.unpack_from('<BBHHHH',b,5+10*i) for i in range(n)]
    o=[struct.unpack_from('<I',b,400+4*i)[0] for i in range(250)];s=[struct.unpack_from('<H',b,1400+2*i)[0] for i in range(250)]
    return h,f,o[:m],s[:m]
def size(b,o,i):return (o[i+1] if i+1<len(o) else len(b)-1900)-o[i]
def dec(d,w,h):
    if d[:2]!=b'\x08\x21':return d[:w*h*2]
    out=b'';p=2+2*h
    for y in range(h):
        e=struct.unpack_from('<H',d,2+2*y)[0];r=b''
        while p<e:r+=d[p:p+2]*d[p+2];p+=3
        assert len(r)==w*2,(y,len(r));out+=r
    return out
def img(raw,w,h):
    import numpy as np;from PIL import Image
    a=np.frombuffer(raw,'>u2').reshape(h,w).astype(int)
    return Image.fromarray(np.dstack([(a>>11)*255//31,(a>>5&63)*255//63,(a&31)*255//31]).astype('uint8'))
