# Instagram v2 : visuels pensés pour le patron qui fait défiler son fil (test, avant/après, offre, stories).
#   python3 _src/insta/v2.py            tout
#   python3 _src/insta/v2.py t1 s2      seulement ces visuels
import sys, time, io
sys.path.insert(0, '_src/insta')
from PIL import Image
from playwright.sync_api import sync_playwright
from slides import CSS, top, B

F = (1080, 1350); S = (1080, 1920)
Q = "'"
EXTRA = '''<style>
.big{font-stretch:125%;font-weight:800;font-size:300px;line-height:.8;letter-spacing:-.06em;color:transparent;-webkit-text-stroke:4px #C8F53A;margin:0 0 34px;position:relative;z-index:2}
.note{font-size:30px;opacity:.62;position:relative;z-index:2}
.hl{color:#C8F53A}
.chalk .hl{color:#0C100D;background:#C8F53A;padding:0 .1em}
.duo{position:absolute;top:300px;left:0;right:0;display:flex;justify-content:center;gap:44px;z-index:1}
.duo .ph{position:relative;left:auto;top:auto;transform:none;width:420px;height:910px}
.duo .tag{top:18px;left:18px;font-size:24px;padding:10px 18px}
</style>'''


def gl(shape, ox=0, oy=0, s=1, dim=1):
    return (f'<canvas data-morph data-shapes="{shape}" data-theme="dark" data-a="#E8EBE1" data-b="#C8F53A" '
            f'data-bg="#0C100D" data-ox="{ox}" data-oy="{oy}" data-os="{s}" data-mobile-y="{oy}" data-mobile-scale="{s}"></canvas>')


def page(html, w, h):
    css = CSS.replace('<link rel="stylesheet" href="/_lib/vitrine.css">', '<link rel="stylesheet" href="/_lib/vitrine.css">' + EXTRA)
    return (f'<!doctype html><html lang="fr"><head><meta charset="utf-8">{css.replace("W", str(w) + "px").replace("H", str(h) + "px")}'
            f'<script type="module" src="/_lib/solo.js"></script></head><body>{html}</body></html>')


def pg(i, n): return f'<div class="page">{i}/{n}</div>'


items = []
# ---------- Carrousel T : le test des 10 secondes ----------
T = [
    f'<div class="s ink">{gl("phone", 0, 1.25, .74)}{top()}<p class="k">Test · 10 secondes</p><h1>Ouvrez votre site sur votre téléphone.</h1><p>Puis répondez honnêtement à ces 5 questions. Glissez →</p>',
    f'<div class="s ink">{top()}<p class="big">1</p><h2>Votre numéro se voit sans faire défiler&nbsp;?</h2><p>Un client pressé veut juste appeler. S{Q}il doit chercher votre numéro, il appelle le suivant.</p>',
    f'<div class="s ink">{top()}<p class="big">2</p><h2>Votre bouton «&nbsp;Devis&nbsp;» ouvre vraiment un formulaire&nbsp;?</h2><p>Cette semaine, j{Q}ai étudié 8 sites d{Q}entreprises notées 4,7 ou plus sur Google. <span class="hl">Sur 2 d{Q}entre eux, le bouton devis ne menait nulle part.</span></p>',
    f'<div class="s ink">{top()}<p class="big">3</p><h2>Vos avis Google sont sur votre site&nbsp;?</h2><p>93 % des Français lisent les avis avant de choisir un prestataire. Si les vôtres sont bons, montrez-les là où le client décide.</p><p class="src">Source : Ifop pour Guest Suite, janvier 2026</p>',
    f'<div class="s ink">{top()}<p class="big">4</p><h2>La page s{Q}affiche en moins de 3 secondes&nbsp;?</h2><p>Au-delà, 53 % des visiteurs sur téléphone repartent sans rien lire.</p><p class="src">Source : Google, 2016</p>',
    f'<div class="s ink">{top()}<p class="big">5</p><h2>Aucune faute dans le premier écran&nbsp;?</h2><p>Vu cette semaine, chez des pros très bien notés&nbsp;: «&nbsp;Permis acccompagné&nbsp;», un menu «&nbsp;Mécanique, Carrosserie&nbsp;» chez un déménageur, des blocs «&nbsp;Accordion Label&nbsp;» laissés vides.</p>',
    f'<div class="s lime">{top()}<p class="k">Un seul «&nbsp;non&nbsp;»&nbsp;?</p><h1 style="font-size:108px">Écrivez AVANT en message.</h1><p>Je vous envoie votre site corrigé, gratuitement, sous 24 h. Vous payez seulement s{Q}il passe en ligne.</p>',
]
for i, h in enumerate(T, 1): items.append((f't{i}', F, h + pg(i, len(T)) + '</div>'))

# ---------- Carrousel V : avant / après (entreprise fictive) ----------
V = [
    f'<div class="s chalk">{top()}<p class="k">Avant / après</p><h2>Même entreprise. Mêmes textes. Pas le même effet.</h2><p>Exemple sur une entreprise fictive, Déménagements Altaïr. Glissez →</p>',
    f'<div class="s ink" style="justify-content:flex-start"><span class="tag">Avant</span><div class="ph"><img src="/assets/avant.webp"></div>',
    f'<div class="s ink" style="justify-content:flex-start"><span class="tag l">Après</span><div class="ph"><img src="/assets/apres.webp"></div>',
    f'<div class="s ink">{gl("valide", 0, 1.7, .62, .8)}{top()}<p class="k">Ce qui a changé</p><ul><li>Le numéro en haut, sur chaque écran</li><li>Un devis en 30 secondes, sans changer de page</li><li>La note Google visible dès l{Q}ouverture</li><li>Une 3D à ses couleurs, légère sur téléphone</li></ul><p style="margin-top:28px">Votre avant/après gratuit&nbsp;: écrivez <b class="hl">AVANT</b>.</p>',
]
for i, h in enumerate(V, 1): items.append((f'v{i}', F, h + pg(i, len(V)) + '</div>'))

# ---------- Carrousel O : l'offre ----------
O = [
    f'<div class="s ink">{gl("star", 0, 1.75, .62)}{top()}<p class="k">Les prix</p><h1>Ce que vous payez. Ce que vous recevez.</h1><p>Sans engagement, sans surprise. Glissez →</p>',
    f'<div class="s ink">{top()}<p class="k">Vous avez déjà un site</p><p class="price">Refonte · dès 490 €</p><ul><li>Je pars de votre site&nbsp;: nom, textes et services gardés</li><li>Appel et devis à portée de pouce</li><li>Votre note Google mise en avant</li><li>Retouches incluses pendant 1 mois</li></ul>',
    f'<div class="s ink">{top()}<p class="k">Vous démarrez</p><p class="price">Lancement · 290 €</p><ul><li>Votre site en ligne en 48 h</li><li>Votre fiche Google créée ou complétée</li><li>Un QR code pour vos premiers avis</li></ul><p class="note" style="margin-top:24px">Nom de domaine en plus, environ 10 € par an, à votre nom.</p>',
    f'<div class="s ink">{top()}<p class="k">Vos avis Google</p><p class="price">49 €<span style="font-size:44px;letter-spacing:0;font-weight:500"> / mois</span></p><ul><li>Une réponse à chaque avis sous 24 h, dans votre ton</li><li>Les avis négatifs&nbsp;: je vous montre la réponse avant</li><li>Sans engagement, arrêt en un message</li></ul>',
    f'<div class="s lime">{top()}<p class="k">La garantie</p><h2>Vous voyez avant. Vous payez après.</h2><ul><li>Avant/après gratuit en 24 h</li><li>En ligne en 48 h</li><li>Payé seulement une fois en ligne</li></ul><p style="margin-top:26px">Écrivez <b>AVANT</b> en message.</p>',
]
for i, h in enumerate(O, 1): items.append((f'o{i}', F, h + pg(i, len(O)) + '</div>'))

# ---------- Stories ----------
SS = [
    f'<div class="s ink">{gl("phone", 0, 1.25, .74)}{top()}<p class="k">Test rapide</p><h1 style="font-size:104px">Ouvrez votre site sur votre téléphone.</h1><p>Votre numéro se voit sans faire défiler&nbsp;? Si non, vous perdez des appels.</p>',
    f'<div class="s ink">{top()}<p class="big" style="font-size:380px">2/8</p><h2 style="font-size:84px">boutons «&nbsp;Devis&nbsp;» cassés.</h2><p>8 sites d{Q}entreprises notées 4,7 ou plus sur Google, étudiés cette semaine. Sur 2, le bouton devis ne menait nulle part.</p>',
    f'<div class="s chalk">{top()}<div class="duo"><div class="ph"><span class="tag">Avant</span><img src="/assets/avant.webp"></div><div class="ph"><span class="tag l">Après</span><img src="/assets/apres.webp"></div></div><p class="k">Entreprise fictive</p><h2 style="font-size:84px">Mêmes textes. Un site qui fait appeler.</h2>',
    f'<div class="s lime">{top()}<h1 style="font-size:110px">Écrivez AVANT en message.</h1><p>Je vous envoie l{Q}avant/après de votre site, gratuitement, sous 24 h.</p><span class="pill">Lien en bio</span>',
]
for i, h in enumerate(SS, 1): items.append((f'z{i}', S, h + '</div>'))


def render(items, out_dir='insta'):
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader'])
        for name, (w, h), html in items:
            pgx = b.new_page(viewport={'width': w, 'height': h})
            open('_src/insta/_tmp.html', 'w').write(page(html, w, h))
            pgx.goto(B + '/_src/insta/_tmp.html', wait_until='networkidle'); time.sleep(3.4 if 'canvas' in html else 0.7)
            Image.open(io.BytesIO(pgx.screenshot())).convert('RGB').save(f'{out_dir}/{name}.jpg', 'JPEG', quality=90, optimize=True)
            pgx.close(); print(name)
        b.close()


only = sys.argv[1:]
render([x for x in items if not only or x[0] in only])
