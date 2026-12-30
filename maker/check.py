import sys
from fmt import *
b=open('tap.bin','rb').read();h,f,o,s=parse(b)
TY=[(1,0),(0x47,1),(0x48,1),(0x43,11),(0x44,11),(0x40,92),(0x41,11),(0x83,21),(0x93,31),(0x73,31),(0x45,41),(0x46,42),(0xd3,43),(0xd8,53),(0x60,66),(0x30,73),(0x11,73),(0xd6,83),(0xf6,102)]
cnt={1:1,0x45:1,0x46:1,0x60:7,0xd6:9,0xd8:13}
A=h['anim'];assert 2<=A<=6
assert h['id']==0x81 and len(f)==19 and len(o)==103+A and [(x[0],x[1]) for x in f]==TY
assert len(b)<0x8a000 and all(k%2==0 for k in o) 
P=b[1900+o[102+A]:];assert len(dec(P,140,163))==45640
for i in range(102,102+A):
    e=(o+[0])[i+1];d=b[1900+o[i]:1900+e];assert d[:2]==b'\x08\x21' and len(d)<=65538;dec(d,240,190)
for x in f[:18]:
    assert x[2]+x[4]<=240 and x[3]+x[5]<=284 and x[4]%2==0
    for k in range(cnt.get(x[0],10)):
        i=x[1]+k
        if 95<=i<102:assert size(b,o,i)==32;continue   # tens of the hour are only blank, 1 or 2
        if i:assert 0<=size(b,o,i)-x[4]*(2 if x[0]==0xd8 and k>10 else 1)*x[5]*2<4,(hex(x[0]),i)
assert all(b[1900+k:1902+k]!=b'\x08\x21' for k in o[1:102]) and b[1900:1902]==b'\x08\x21' and size(b,o,0)<=65535
img(dec(b[1900:1900+o[1]],240,284),240,284).resize((720,852)).save('decoded_bg.png')
print('tap.bin OK',len(b),'bytes, background',o[1])
