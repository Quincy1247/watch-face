# pages behind the tap area: 240x190, the watch shows them from y=94 down
import json,html,sys
from playwright.sync_api import sync_playwright
D=json.load(open('face.json'));T=D['more'][:20];n=max(1,-(-len(T)//2));q=html.escape
def groups(ev,room=163):
    out=[[]];u=0
    for e in ev:
        h=15+12.5*len(e[2])+5
        if u+h>room+5 and out[-1]:out.append([]);u=0
        out[-1].append(e);u+=h
    return out
G=groups(D['details'])
if len(G)>4:print('NOTE: the last days do not fit on 4 schedule pages and are left out')
G=G[:4];tot=2+len(G)
def line(i,l):
    a,_,b=l.partition(' ')
    return f'<p><b>{q(a)}</b>{q(b)}</p>' if a[:1].isdigit() and ':' in a else f'<p class="{"a" if i==0 else "x"}">{q(l)}</p>'
def page(k,title,body):return f'<div class="h"><b>{title}</b><i>'+''.join(f'<u class="{"on" if j==k else ""}"></u>' for j in range(tot))+f'</i></div>{body}'
P=[page(1,'To-dos',f'<div class="t" style="grid-template-rows:repeat({max(n,1)},{min(16,163/max(n,1)):.1f}px)">'+''.join(f'<p><b>{i+1}</b>{q(t)}</p>' for i,t in enumerate(T))+'</div>')]
for k,g in enumerate(G):P.append(page(k+2,'Schedule','<div class="s">'+''.join(f'<section><h3><b>{q(e[0])}</b>{q(e[1])}</h3>'+''.join(line(i,l) for i,l in enumerate(e[2]))+'</section>' for e in g)+'</div>'))
CSS='''*{box-sizing:border-box;margin:0;font-style:normal;text-decoration:none}body{width:240px;height:190px;background:#000;color:#fff;font-family:Inter;white-space:nowrap;overflow:hidden}
.c{position:absolute;left:11px;right:11px;top:2px;height:187px;border-radius:17px;background:#181C24;overflow:hidden}.h{display:flex;align-items:center;justify-content:space-between;height:19px;padding:0 13px;background:#FF7F32;color:#1E0A00;font-size:12.5px;font-weight:800}
.h i{display:flex;gap:4px}.h u{width:5px;height:5px;border-radius:5px;background:#A84A12}.h u.on{background:#1E0A00;width:11px}
.t{display:grid;grid-auto-flow:column;grid-template-columns:52% 48%;padding:3px 4px 0 10px}.t p{font-size:11.6px;font-weight:600;letter-spacing:-.15px;display:flex;align-items:center}.t b{width:17px;flex:none;color:#4CC9F0;letter-spacing:-.8px}
.s{padding:3px 11px 0 12px;font-family:Roboto;font-stretch:75%}.s section{margin-bottom:5px}.s h3{font-size:13px;line-height:15px;font-weight:700;display:flex;gap:7px}.s h3 b{color:#FF9A3D}.s p{font-size:11.6px;line-height:12.5px;font-weight:500;color:#DDE3EE}.s p b{display:inline-block;width:25px;color:#fff;font-weight:700}.s .a{color:#4CC9F0}.s .x{color:#AEB7C8}'''
with sync_playwright() as p:
    v=p.chromium.launch(executable_path='/usr/bin/google-chrome').new_page(viewport={'width':240,'height':190},device_scale_factor=4)
    for i,b in enumerate(P):
        v.set_content(f'<style>{CSS}</style><div class="c">{b}</div>');v.wait_for_timeout(250)
        bad=v.evaluate("()=>{const c=document.querySelector('.c').getBoundingClientRect();return [...document.querySelectorAll('.t p,.s p,.s h3')].filter(p=>{const r=document.createRange();r.selectNodeContents(p);const a=r.getBoundingClientRect(),e=p.getBoundingClientRect();return a.right>e.right+1||a.bottom>c.bottom-2}).map(p=>p.textContent)}")
        if bad:print('TOO LONG:',bad)
        v.screenshot(path=f'page{i+1}.png')
print('pages',len(P))
