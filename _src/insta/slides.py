# Génère les visuels Instagram (JPEG) à partir de modèles HTML, avec la police et la 3D du site.
import time, io, json, sys
from PIL import Image
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8765'
CSS='''<link rel="stylesheet" href="/_lib/vitrine.css"><style>
html,body{margin:0;width:W;height:H;overflow:hidden}
.s{position:relative;width:W;height:H;box-sizing:border-box;padding:96px 88px;display:flex;flex-direction:column;justify-content:flex-end;overflow:hidden}
.ink{background:#0C100D;color:#E8EBE1}.chalk{background:#E8EBE1;color:#0C100D}.lime{background:#C8F53A;color:#0C100D}
canvas{position:absolute;inset:0;width:100%;height:100%}
.hdr{position:absolute;top:80px;left:88px;right:88px;display:flex;justify-content:space-between;align-items:center;font-stretch:118%;font-weight:800;font-size:30px;letter-spacing:-.02em;z-index:2}
.hdr i{font-style:normal;font-weight:500;font-stretch:100%;opacity:.6;font-size:26px}
.mk{display:flex;align-items:center;gap:14px}
.mk svg{width:44px;height:44px}
h1,h2{font-stretch:125%;font-weight:800;letter-spacing:-.045em;line-height:.95;margin:0 0 36px;position:relative;z-index:2}
h1{font-size:118px}h2{font-size:92px}
em{font-style:normal;color:#C8F53A}.lime em,.chalk em{color:#0C100D;background:#C8F53A;padding:0 .12em;border-radius:.12em}
p{font-size:40px;line-height:1.32;margin:0 0 22px;position:relative;z-index:2;max-width:880px}
.k{font-stretch:112%;font-weight:700;text-transform:uppercase;letter-spacing:.08em;font-size:26px;margin:0 0 26px;color:#C8F53A;position:relative;z-index:2}
.chalk .k,.lime .k{color:#4A5646}
.n{font-stretch:125%;font-weight:800;font-size:260px;line-height:.85;letter-spacing:-.05em;color:#C8F53A;margin:0 0 30px;position:relative;z-index:2}
.src{font-size:26px;opacity:.6;margin-top:10px}
.price{font-stretch:125%;font-weight:800;font-size:110px;letter-spacing:-.04em;line-height:1;margin:0 0 30px}
ul{list-style:none;margin:0;padding:0;position:relative;z-index:2}
li{font-size:38px;line-height:1.3;padding:18px 0 18px 58px;border-top:2px solid currentColor;border-color:rgba(127,127,127,.3);position:relative}
li::before{content:"";position:absolute;left:0;top:28px;width:34px;height:34px;border-radius:50%;background:#C8F53A;box-shadow:inset 0 0 0 9px #0C100D}
.lime li::before{background:#0C100D;box-shadow:inset 0 0 0 9px #C8F53A}
.chalk li::before{background:#C8F53A;box-shadow:inset 0 0 0 9px #0C100D}
.pill{display:inline-block;background:#C8F53A;color:#0C100D;border-radius:999px;padding:22px 40px;font-stretch:112%;font-weight:800;font-size:40px;letter-spacing:.02em;text-transform:uppercase;position:relative;z-index:2;align-self:flex-start}
.lime .pill{background:#0C100D;color:#C8F53A}
.ph{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:430px;height:930px;border-radius:52px;overflow:hidden;box-shadow:0 0 0 12px #0C100D,0 40px 80px -20px rgba(0,0,0,.5)}
.ph img{width:100%;height:100%;object-fit:cover;object-position:top}
.tag{position:absolute;top:110px;left:88px;z-index:3;background:#0C100D;color:#E8EBE1;border-radius:999px;padding:14px 26px;font-weight:800;font-size:30px;text-transform:uppercase;letter-spacing:.06em}
.tag.l{background:#C8F53A;color:#0C100D}
.page{position:absolute;bottom:52px;right:88px;font-size:24px;opacity:.5;z-index:2;font-variant-numeric:tabular-nums}
</style>'''
MARK='<svg viewBox="0 0 32 32"><circle cx="16" cy="16" r="11" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="27" cy="16" r="3.4" fill="#C8F53A"/></svg>'
def top(cls=''): return f'<div class="hdr"><span class="mk">{MARK}Ilian Web Express</span><i>@ilianwebexpress</i></div>'
def gl(pos=''): return f'<canvas data-scene="flux" data-accent="#C8F53A" data-bg="#0C100D" data-ink="#E8EBE1" {pos}></canvas>'
def page(html, w, h):
    return f'<!doctype html><html lang="fr"><head><meta charset="utf-8">{CSS.replace("W",str(w)+"px").replace("H",str(h)+"px")}<script type="module" src="/_lib/scene.js"></script></head><body>{html}</body></html>'
def render(items, out_dir='insta'):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        for name,(w,h),html in items:
            pg=b.new_page(viewport={'width':w,'height':h})
            open('_src/insta/_tmp.html','w').write(page(html,w,h))
            pg.goto(B+'/_src/insta/_tmp.html', wait_until='networkidle'); time.sleep(2.6 if 'canvas' in html else 0.6)
            im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
            im.save(f'{out_dir}/{name}.jpg','JPEG',quality=90,optimize=True); pg.close(); print(name)
        b.close()
