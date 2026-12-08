import sys, time
from playwright.sync_api import sync_playwright
# usage: shot.py <path> <outprefix> [full]
path, out = sys.argv[1], sys.argv[2]
full = len(sys.argv) > 3
url = 'http://127.0.0.1:8765' + path
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    for name, vp, dpr in [('desktop', {'width':1440,'height':900}, 1), ('mobile', {'width':390,'height':844}, 2)]:
        ctx = b.new_context(viewport=vp, device_scale_factor=dpr, is_mobile=(name=='mobile'), has_touch=(name=='mobile'))
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type in ('error','warning') else None)
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto(url, wait_until='networkidle')
        time.sleep(2.5)
        pg.screenshot(path=f'{out}-{name}.png')
        if full:
            pg.add_style_tag(content='html.js .reveal{opacity:1!important;transform:none!important}')
            pg.evaluate('window.scrollTo(0, document.body.scrollHeight)'); time.sleep(0.6)
            pg.evaluate('window.scrollTo(0, 0)'); time.sleep(0.6)
            pg.screenshot(path=f'{out}-{name}-full.png', full_page=True)
        if errs: print(name, 'ERRORS:', errs[:6])
        ctx.close()
    b.close()
print('ok')
