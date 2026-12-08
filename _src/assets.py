import time, io
from PIL import Image
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8765'
HIDE='.preview,.changes-box{display:none!important}html.js .rv,html.js .reveal{opacity:1!important;transform:none!important}'
def save(png, path, crop=None, size=None, q=82):
    im=Image.open(io.BytesIO(png)).convert('RGB')
    if crop: im=im.crop(crop)
    if size: im=im.resize(size, Image.LANCZOS)
    if path.endswith('.jpg'): im.save(path, 'JPEG', quality=86, optimize=True)
    else: im.save(path, 'WEBP', quality=q, method=6)
    print(path, im.size)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    m=b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2, is_mobile=True, has_touch=True)
    pg=m.new_page()
    pg.goto(B+'/_src/avant/altair.html', wait_until='networkidle'); time.sleep(.5)
    save(pg.screenshot(), 'assets/avant.webp')
    for slug in ['demenagement','auto-ecole','conciergerie']:
        pg.goto(B+f'/exemples/{slug}/', wait_until='networkidle'); pg.add_style_tag(content=HIDE); time.sleep(3)
        shot=pg.screenshot()
        if slug=='demenagement': save(shot,'assets/apres.webp')
        save(shot, f'assets/ex-{slug}.webp', crop=(0,0,780,1000))
    m.close()
    d=b.new_context(viewport={'width':1200,'height':630}, device_scale_factor=1)
    pg=d.new_page(); pg.goto(B+'/', wait_until='networkidle'); time.sleep(3)
    pg.add_style_tag(content='.top{display:none}')
    save(pg.screenshot(), 'assets/og.jpg')
    b.close()
