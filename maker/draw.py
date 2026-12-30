import json,datetime
from playwright.sync_api import sync_playwright
D=json.load(open('face.json'))
K='#FFC65C'
S=f'fill="none" stroke="{K}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"'
C=f'<path d="M7 16a4 4 0 0 1 .4-8A5.5 5.5 0 0 1 18 8.8 3.7 3.7 0 0 1 17.6 16z" {S}/>'
I={'sun':f'<g {S}><circle cx="12" cy="12" r="4.4"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/></g>',
'moon':f'<path d="M19.5 14.5A8 8 0 0 1 9.5 4.5a8 8 0 1 0 10 10z" {S}/>',
'partly':C+f'<path d="M15.5 4.6a4 4 0 0 1 5.6 5" {S}/>','cloud':C,
'rain':C+f'<path d="M8.5 19l-1 2.5M12.5 19l-1 2.5M16.5 19l-1 2.5" {S}/>',
'snow':C+f'<path d="M8 20v.1M12 21.5v.1M16 20v.1" {S}/>',
'storm':C+f'<path d="M12.5 17.5l-2 3h3l-2 3" {S}/>'}
x=D['today']
Y=datetime.date.fromisoformat(D['date']);days=[Y+datetime.timedelta(i) for i in range(15)]
P=D['plan'];key=lambda e:f'{e.month}/{e.day}';W=lambda e:'Mo Tu We Th Fr Sa Su'.split()[e.weekday()]
X=lambda e:(P.get(key(e)) or [0]*4)[3:] and (P.get(key(e)) or [0,0,0,[]])[3] or []
N=[max(len(X(days[i])),len(X(days[i+7]))) for i in range(1,8)];M=len(X(Y));B=lambda n:n and 2+8.6*n
T=D['todos'][:8];R=max(3,-(-len(T)//2))
while 1:
    h=R*12.4+6;A=172-h;y=(A-20-(M and 2+9*M)-sum(map(B,N)))/7
    if y>=9.3 or R<=2:break
    R-=1
if y<8.5:raise SystemExit('TOO MANY EXTRAS: keep only the first extra of each day in face.json and run again')
T=T[:2*R];y=min(y,12);z=min(11.2,y+1)
t=''.join('<div>'+''.join(f'<p><b>{i+1}</b>{T[i]}</p>' for i in r if i<len(T))+'</div>' for r in(range(R),range(R,2*R)))
e=P.get(key(Y));q=e and e[2] and e[2]+(' gm' if e[2]=='1' else ' gms')
NS=' style="font-size:12.2px;gap:5px"' if e and len(e[0]+e[1])>12 else ''
g=f'<p class="n"{NS}><b>{Y:%a} {key(Y)}</b><b>{e[0]}</b><span>{e[1]}</span><i>{q or ""}</i></p>' if e else f'<p class="n"><b>{Y:%a} {key(Y)}</b><span>Available today</span></p>'
g='<div class="q">'+g+''.join(f'<h6>{a}</h6>' for a in X(Y))+'</div>'
L=''.join(f'<p>{a}<svg width="13" height="13" viewBox="0 0 24 24">{I[i]}</svg><b>{n}°</b></p>' for a,(i,n) in x.get('later',{}).items())
def cell(e,n):
    v=P.get(key(e))
    a=f'<p><u>{W(e)}</u><b>{e.day}</b><s>{v[0]}</s><span>{v[1]}</span><i>{v[2]}</i></p>' if v else f'<p class="o"><u>{W(e)}</u><b>{e.day}</b><span>Available</span></p>'
    return f'<section style="height:{y+B(n)}px">{a}'+''.join(f'<h6>{a}</h6>' for a in X(e))+'</section>'
g+='<div class="m">'+''.join('<div>'+''.join(cell(days[i+k],N[k]) for k in range(7))+'</div>' for i in(1,8))+'</div>'
H=f'''<style>*{{box-sizing:border-box;margin:0;font-style:normal}}body{{width:240px;height:284px;background:#000;color:#fff;font-family:Inter,sans-serif;position:relative;overflow:hidden;white-space:nowrap}}.w{{position:absolute;left:16px;top:47px}}.w div{{display:flex;align-items:center;gap:4px;font-size:24px;line-height:28px;font-weight:700;letter-spacing:-1px}}.w p{{font-size:12.5px;line-height:15px;color:#9BA3B4;margin-top:0;font-weight:500}}.c{{position:absolute;left:11px;right:11px;border-radius:17px;background:#181C24;overflow:hidden}}.l{{display:flex;align-items:center;padding:0 4px 0 10px}}.l div{{width:52%}}.l div+div{{width:48%}}.l p{{font-size:11.6px;line-height:12.4px;font-weight:600;letter-spacing:-.15px}}.l b{{display:inline-block;width:14px;color:#4CC9F0;letter-spacing:-1px}}.n{{display:flex;gap:7px;padding:0 13px;color:#1E0A00;font-family:Roboto;font-stretch:75%;font-size:13.6px;line-height:18px;font-weight:800}}.q{{background:linear-gradient(100deg,#FF9A3D,#F2561D);margin-bottom:1px}}h6+h6{{border:0!important;padding:0!important}}.q h6{{margin:0 13px;border-top:1px solid #1E0A0066;padding-top:1px;font:700 9.2px/9px Inter;color:#1E0A00}}.m h6{{margin-left:29px;border-top:1px solid #4A556B;padding-top:1px;font-size:9px;line-height:8.6px;font-weight:500;color:#C9D1E0}}.m div+div h6{{margin-left:14px}}.n span{{flex:1}}.m{{display:flex;gap:8px;padding:0 0 0 10px;font-family:Roboto;font-stretch:75%}}.m div{{width:104px;flex:none}}.m div+div{{width:88px}}.m div+div u{{display:none}}.m p{{display:flex;font-size:{z}px;line-height:{y}px;font-weight:600}}.m p *{{flex:none}}.m u{{text-decoration:none;width:15px;color:#9BA3B4;font-weight:500}}.m b{{width:14px;color:#FF9A3D}}.m s{{text-decoration:none;min-width:24px;padding-right:2px}}.m i{{margin-left:auto;padding-left:3px;color:#4CC9F0;font-weight:800}}.m .o *{{color:#6B7485;font-weight:500}}.k{{position:absolute;left:16px;top:27px;display:flex;gap:11px;font-size:12px;line-height:15px;font-weight:500;color:#9BA3B4}}.k p{{display:flex;align-items:center;gap:4px}}.k b{{color:#fff;font-weight:700}}.hl{{position:absolute;left:17px;top:76px;font-size:11.5px;line-height:14px;font-weight:500;color:#9BA3B4}}.hl b{{color:#fff;font-weight:600}}.colon{{position:absolute;left:153px;width:10px;top:43px;text-align:center;font:700 34px/34px Inter}}.pct{{position:absolute;left:219px;top:27px;width:12px;font:700 11.5px/15px Inter;color:#fff}}</style><div class="k">{L}</div><div class="hl">H <b>{x["hi"]}°</b>&nbsp; L <b>{x["lo"]}°</b></div><div class="colon">:</div><div class="pct">%</div><div class="c l" style="top:96px;height:{h}px">{t}</div><div class="c g" style="top:{101+h}px;height:{A}px">{g}</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');v=b.new_page(viewport={'width':240,'height':284},device_scale_factor=4);v.set_content(H);v.wait_for_timeout(300);v.evaluate("document.querySelectorAll('.m p,.n').forEach(p=>{let z=parseFloat(getComputedStyle(p).fontSize);while(p.scrollWidth>p.clientWidth&&z>8)p.style.fontSize=(z-=.2)+'px'});document.querySelectorAll('.m h6').forEach(p=>{let z=9;while(p.scrollWidth>p.clientWidth&&z>7.5)p.style.fontSize=(z-=.2)+'px'})");v.screenshot(path='bg4.png')
    # glyph sheets: every tile is drawn on pure black, 4x, one row per set
    def sheet(name,w,h,items,css):
        v.set_viewport_size({'width':w*len(items),'height':h})
        v.set_content('<style>*{margin:0;box-sizing:border-box}body{background:#000;color:#fff;font-family:Inter;display:flex}div{width:'+str(w)+'px;height:'+str(h)+'px;flex:none;overflow:hidden;white-space:nowrap;'+css+'}</style>'+''.join('<div>'+i+'</div>' for i in items));v.wait_for_timeout(150);v.screenshot(path=name+'.png')
    d=list('0123456789')
    sheet('clock',26,38,d,'text-align:center;font-size:41px;line-height:38px;font-weight:700;letter-spacing:-1px')
    sheet('batt',8,14,d,'display:flex;justify-content:center;font-size:12px;line-height:14px;font-weight:700')
    sheet('temp',14,26,d+['-'],'display:flex;justify-content:center;font-size:23px;line-height:26px;font-weight:700')
    sheet('deg',28,26,['°','°'],'font-size:23px;line-height:26px;font-weight:700')
    sheet('ap',16,12,['AM','PM'],'text-align:center;font-size:9.5px;line-height:12px;font-weight:700;color:#9BA3B4')
    ic=lambda n:f'<svg width="22" height="22" viewBox="0 0 24 24">{I[n]}</svg>'
    fog=f'<svg width="22" height="22" viewBox="0 0 24 24"><path d="M4 8h16M6 12h12M4 16h16" {S}/></svg>'
    # watch weather codes: 0 cloudy, 1 fog, 2 overcast, 3 rain, 4 snow, 5 sun, 6 sandstorm, 7 haze, 8 spare
    sheet('wx',22,22,[ic('partly'),fog,ic('cloud'),ic('rain'),ic('snow'),ic('sun'),fog,fog,ic('cloud')],'')
