import sys, time
from PIL import Image
from playwright.sync_api import sync_playwright
url='http://127.0.0.1:8765'+sys.argv[1]; out=sys.argv[2]
marks=sys.argv[3].split(',')  # fractions of page or #ids
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
    for name,vp,dpr,mob in [('d',{'width':1440,'height':900},1,False),('m',{'width':390,'height':844},1,True)]:
        c=b.new_context(viewport=vp,device_scale_factor=dpr,is_mobile=mob,has_touch=mob); pg=c.new_page(); errs=[]
        pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: errs.append(m.text) if m.type=='error' else None)
        pg.goto(url,wait_until='networkidle'); time.sleep(2)
        ims=[]
        for m in marks:
            if m.startswith('#'): pg.evaluate(f"window.scrollTo(0, document.querySelector('{m}').getBoundingClientRect().top + scrollY - 40)")
            else: pg.evaluate(f"window.scrollTo(0, {m}*(document.body.scrollHeight-innerHeight))")
            time.sleep(2.4); ims.append(Image.open(__import__('io').BytesIO(pg.screenshot())))
        w=ims[0].width//2; h=ims[0].height//2
        cols=4; rows=(len(ims)+cols-1)//cols
        sheet=Image.new('RGB',(cols*(w+6),rows*(h+6)),'white')
        for i,im in enumerate(ims): sheet.paste(im.resize((w,h)),((i%cols)*(w+6),(i//cols)*(h+6)))
        sheet.save(f'{out}-{name}.png'); print(name,errs[:5]); c.close()
    b.close()
