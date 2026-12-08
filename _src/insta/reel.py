import time, io
from PIL import Image
from playwright.sync_api import sync_playwright
B='http://127.0.0.1:8765'
HIDE='.preview,.changes-box,.dock,.top{display:none!important}html.js .rv{opacity:1!important;transform:none!important}'
segs=[('/',75,0),('/exemples/demenagement/',90,500),('/exemples/auto-ecole/',90,500),('/exemples/conciergerie/',90,500)]
n=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    for url,frames,scroll in segs:
        c=b.new_context(viewport={'width':360,'height':640}, device_scale_factor=3, is_mobile=True, has_touch=True)
        pg=c.new_page(); pg.clock.install()
        pg.goto(B+url, wait_until='networkidle'); pg.add_style_tag(content=HIDE)
        pg.clock.run_for(1500)
        for f in range(frames):
            k=f/frames
            if scroll and k>0.45:
                e=(k-0.45)/0.55; e=e*e*(3-2*e)
                pg.evaluate(f'window.scrollTo(0,{int(e*scroll)})')
            pg.clock.run_for(33)
            Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'/tmp/reel/{n:04d}.jpg',quality=92); n+=1
        c.close()
    b.close()
end=Image.open('insta/s4.jpg')
for i in range(60): end.save(f'/tmp/reel/{n:04d}.jpg',quality=92); n+=1
print(n)
