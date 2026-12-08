# Reel v2 (9:16, 15 s) : les particules racontent ce que vit un client, image par image.
import time, io, os, subprocess, shutil
from PIL import Image
from playwright.sync_api import sync_playwright
B = 'http://127.0.0.1:8765'
SC = [  # forme, texte (court, lisible sans le son)
    ('carton', 'Un client cherche<br>un déménageur.'),
    ('star', 'Il vous trouve.<br><em>4,9 étoiles.</em>'),
    ('phone', 'Il ouvre<br>votre site.'),
    ('scatter', 'Le bouton «&nbsp;Devis&nbsp;»<br>ne marche pas.'),
    ('camion', 'Il appelle<br><em>le suivant.</em>'),
    ('valide', 'Je répare ça<br>en <em>48 h.</em>'),
]
shapes = ','.join(s for s, _ in SC)
secs = ''.join(f'<section data-shape="{i}"><p>{t}</p></section>' for i, (_, t) in enumerate(SC))
html = f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="/_lib/vitrine.css"><style>
html,body{{margin:0;background:#0C100D}}
canvas{{position:fixed;inset:0;width:100vw;height:100vh}}
section{{position:relative;z-index:1;height:100vh;display:flex;align-items:flex-end;padding:0 26px 120px;box-sizing:border-box}}
p{{margin:0;font-stretch:125%;font-weight:800;font-size:38px;line-height:1;letter-spacing:-.04em;color:#E8EBE1;text-shadow:0 4px 30px #0C100D}}
em{{font-style:normal;color:#C8F53A}}
.hd{{position:fixed;top:26px;left:24px;right:24px;z-index:2;display:flex;justify-content:space-between;align-items:center;color:#E8EBE1;font-stretch:118%;font-weight:800;font-size:15px}}
.hd i{{font-style:normal;font-weight:500;font-stretch:100%;opacity:.6;font-size:13px}}
.end{{position:fixed;inset:0;z-index:3;background:#C8F53A;color:#0C100D;display:flex;flex-direction:column;justify-content:flex-end;padding:0 26px 110px;opacity:0}}
.end b{{font-stretch:125%;font-weight:800;font-size:42px;line-height:.95;letter-spacing:-.045em}}
.end span{{font-size:18px;margin-top:16px;font-weight:500}}
</style><script type="module" src="/_lib/solo.js"></script></head><body>
<canvas data-morph data-shapes="{shapes}" data-theme="dark" data-a="#E8EBE1" data-b="#C8F53A" data-bg="#0C100D" data-mobile-y="1.05" data-mobile-scale="0.7"></canvas>
<div class="hd"><span>Ilian Web Express</span><i>@ilianwebexpress</i></div>
{secs}<div class="end" id="end"><b>Avant/après gratuit.<br>Écrivez AVANT en message.</b><span>@ilianwebexpress · vous payez seulement s'il passe en ligne</span></div>
</body></html>'''
open('_src/insta/_reel.html', 'w').write(html)
out = '/tmp/reel2'; shutil.rmtree(out, ignore_errors=True); os.makedirs(out)
FPS, HOLD, MOVE, END = 30, 1.75, 0.55, 2.2
n = 0
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'])
    c = b.new_context(viewport={'width': 360, 'height': 640}, device_scale_factor=3, is_mobile=True, has_touch=True)
    pg = c.new_page(); pg.clock.install()
    pg.goto(B + '/_src/insta/_reel.html', wait_until='networkidle')
    pg.clock.run_for(300)
    def shot():
        global n
        pg.clock.run_for(int(1000 / FPS))
        Image.open(io.BytesIO(pg.screenshot())).convert('RGB').save(f'{out}/{n:04d}.jpg', quality=92); n += 1
    for i in range(len(SC)):
        for f in range(int((HOLD + (0.6 if i == 0 else 0)) * FPS)): shot()
        if i < len(SC) - 1:
            for f in range(int(MOVE * FPS)):
                k = (f + 1) / (MOVE * FPS); e = k * k * (3 - 2 * k)
                pg.evaluate(f'window.scrollTo(0, {(i + e) * 640})'); shot()
    for f in range(int(END * FPS)):
        k = min(1, f / 9); pg.evaluate(f"document.getElementById('end').style.opacity = {k}"); shot()
    b.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{out}/%04d.jpg', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '25', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', 'insta/reel2.mp4'], check=True)
print(n, 'images')
