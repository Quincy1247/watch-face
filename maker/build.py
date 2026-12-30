import os,struct,numpy as np
from PIL import Image
from fmt import *
def px(im):
    a=np.asarray(im.convert('RGB')).astype('uint16');return ((a[...,0]>>3<<11)|(a[...,1]>>2<<5)|(a[...,2]>>3)).astype('>u2')
def rle(a):
    h,w=a.shape;out=bytearray(b'\x08\x21'+bytes(2*h))
    for y in range(h):
        x=0
        while x<w:
            n=1
            while x+n<w and n<255 and a[y,x+n]==a[y,x]:n+=1
            out+=a[y,x:x+1].tobytes()+bytes([n]);x+=n
        if len(out)>65535:return None
        struct.pack_into('<H',out,2+2*y,len(out))
    return bytes(out)
INK=[(0,0,0),(24,28,36),(255,127,50),(255,255,255),(76,201,240),(30,10,0),(107,116,133),(174,183,200)]
_P=set(INK)
for _x in INK:
    for _y in ((24,28,36),(255,127,50)):
        if _x!=_y:_P.add(tuple((_y[k]+_x[k])//2 for k in range(3)))
_P=np.array(sorted(_P));_PEN=np.array([0 if tuple(x) in INK else 1 for x in _P]);TH=float(os.environ.get('TH','0.8'))
def flat(im):
    # the ink colours of the design plus one in-between shade each: long runs, so it sends fast
    a=np.asarray(im.convert('RGB')).astype(int);
    d=np.sqrt(((a[:,:,None,:]-_P[None,None])**2).sum(-1));return Image.fromarray(_P[(d*(1+TH*_PEN)+4*TH*_PEN).argmin(-1)].astype('uint8'))   # an in-between shade only where it really helps
def calm(im,q):
    return im if not q else im.convert('RGB').quantize(q,method=Image.Quantize.MEDIANCUT,kmeans=2,dither=Image.Dither.NONE).convert('RGB')
def grey(im,n=4):
    a=np.asarray(im.convert('L')).astype(float)/255;g=(np.round(a*(n-1))/(n-1)*255).astype('uint8');return Image.fromarray(np.dstack([g,g,g]))
def down(p,w,h):return Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS)
def tiles(p,w,h):
    im=Image.open(p).convert('RGB');n=im.width//(w*4);im=im.resize((w*n,h),Image.LANCZOS);return [im.crop((i*w,0,i*w+w,h)) for i in range(n)]
blk=lambda w,h,n:[Image.new('RGB',(w,h))]*n
bg=down('bg4.png',240,284);clock=[i.crop((0,3,26,35)) for i in tiles('clock.png',26,38)];temp=[i.crop((0,4,14,22)) for i in tiles('temp.png',14,26)];deg=[i.crop((0,4,28,22)) for i in tiles('deg.png',28,26)];ap=tiles('ap.png',16,12);batt=[i.crop((0,2,8,12)) for i in tiles('batt.png',8,14)];wx=tiles('wx.png',22,22)
hide=4   # y of the unused fields: black tiles on the black strip at the very top
blobs=[bg]+blk(4,4,10)+clock+blk(4,4,10)+blk(4,4,10)+ap+batt+temp+deg+blk(4,4,7)+blk(4,4,10)+wx+[blk(26,32,1)[0]]+clock[1:3]+blk(4,4,7)
CX=100;CY=47
fields=[(0x01,0,0,0,240,284),(0x47,1,192,hide,4,4),(0x48,1,206,hide,4,4),(0x43,11,CX+64,CY,26,32),(0x44,11,CX+91,CY,26,32),(0x40,92,CX-1,CY,26,32),(0x41,11,CX+26,CY,26,32),
(0x83,21,53,hide,4,4),(0x93,31,187,hide,4,4),(0x73,31,121,hide,4,4),(0x45,41,218,70,16,12),(0x46,42,218,70,16,12),(0xd3,43,204,29,8,10),(0xd8,53,68,49,14,18),(0x60,66,54,hide,4,4),(0x30,73,158,hide,4,4),(0x11,73,114,hide,4,4),(0xd6,83,14,47,22,22)]
import glob,os
QUALITY=int(os.environ.get('Q','40'))   # colours per picture
frames=[flat(bg.crop((0,94,240,284)))]+[flat(down(f'page{i+1}.png',240,190)) for i in range(len(glob.glob('page[0-9].png')))]
fields.append((0xf6,102,0,94,240,190))   # tap to change: frame 0 is the normal screen
def compose(bat='73',t='41',hh='01',mm='14',wi=5,pm=1):
    im=bg.copy();P=lambda i,x,y:im.paste(blobs[i],(x,y));f={a[0]:a for a in fields}
    P(92+int(hh[0]),f[0x40][2],CY);P(11+int(hh[1]),f[0x41][2],CY);P(11+int(mm[0]),f[0x43][2],CY);P(11+int(mm[1]),f[0x44][2],CY);P(41+pm,218,70);P(83+wi,14,47)
    w=len(bat)*10-2;[P(43+int(c),204-w//2+10*i,29) for i,c in enumerate(bat)]
    idx=[53+(10 if c=='-' else int(c)) for c in t];w=16*len(t)+28;x=68-w//2
    for i in idx:P(i,x,49);x+=16
    P(65,x,49);return im
def flat_top(im):
    q=im.quantize(12,method=Image.Quantize.MEDIANCUT,kmeans=2,dither=Image.Dither.NONE).convert('RGB');return q
def thumb():
    # small picture for the watch's own face list only
    from PIL import ImageDraw
    im=compose().resize((140,163),Image.LANCZOS);d=ImageDraw.Draw(im);d.rectangle((0,54,140,163),fill=(0,0,0))
    d.rounded_rectangle((6,56,133,87),9,fill=(24,28,36));d.rounded_rectangle((6,91,133,157),9,fill=(24,28,36));d.rounded_rectangle((6,91,133,108),9,fill=(255,127,50));d.rectangle((6,101,133,108),fill=(255,127,50));return im
def make(num=50247):
    top=flat_top(bg);top.paste((0,0,0),(0,94,240,284))   # the tap pictures cover everything below y=94
    bl=[top]+blobs[1:]+frames+[thumb()]
    assert len(bl)==103+len(frames);body=b'';off=[]
    for i,b in enumerate(bl):
        a=px(b);d=a.tobytes()
        if i==0 or 102<=i<102+len(frames):
            for q in ((0,64,32,16) if QUALITY==0 else (QUALITY,16,12)):
                r=rle(px(calm(b,q)))
                if r:break
            assert r,'too detailed';assert dec(r,b.width,b.height)==px(calm(b,q)).tobytes();print('picture',i,len(r),'q',q);d=r
        # clock digits stay plain: packed ones came up as static on the real watch until the face was changed
        assert not(11<=i<21 or 92<=i<102) or d[:2]!=b'\x08\x21'
        if i==len(bl)-1:
            r=rle(px(calm(b,10)))
            if r and len(r)<len(d):d=r
        off.append(len(body));body+=d+bytes(-len(d)%4)   # keep every picture on a 4-byte step
    h=bytes([0x81,len(fields),len(bl)])+struct.pack('<H',num)+b''.join(struct.pack('<BBHHHH',*f) for f in fields).ljust(390,b'\0')+bytes(5)+struct.pack('<250I',*(off+[0]*(250-len(off))))+struct.pack('<H',len(frames))+bytes(498)
    assert len(h)==1900;return h+body
if __name__=='__main__':
    o=make();open('tap.bin','wb').write(o);print('file',len(o))
    s=Image.new('RGB',(1460,852));s.paste(compose().resize((720,852),Image.LANCZOS),(0,0));s.paste(compose('100','-8','12','58',3,0).resize((720,852),Image.LANCZOS),(740,0));s.crop((0,0,720,852)).save('base.png')
    W=[compose()]
    for f in frames[1:]:
        i=compose();i.paste(f,(0,94));W.append(i)
    s=Image.new('RGB',(3*380+20,((len(W)+2)//3)*450+20),(40,44,52))
    for k,i in enumerate(W):s.paste(i.resize((370,438),Image.LANCZOS),(10+(k%3)*380,10+(k//3)*450))
    s.save('watch-face.png')
