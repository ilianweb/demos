# Visuels Instagram @ilianwebexpress : HTML -> JPEG (Playwright). Sortie : insta/*.jpg
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "insta"; OUT.mkdir(exist_ok=True)
F = f"file://{ROOT}/_fonts"
SH = "file:///tmp"

BASE = f"""
@font-face{{font-family:Syne;src:url({F}/syne-latin-800-normal.woff2);font-weight:800}}
@font-face{{font-family:Syne;src:url({F}/syne-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Manrope;src:url({F}/manrope-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Manrope;src:url({F}/manrope-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Manrope;src:url({F}/manrope-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Manrope;src:url({F}/manrope-latin-800-normal.woff2);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:var(--W);height:var(--H);overflow:hidden}}
body{{font-family:Manrope,sans-serif;background:var(--bg);color:var(--ink);position:relative;-webkit-font-smoothing:antialiased}}
.d{{font-family:Manrope,sans-serif;font-weight:800;letter-spacing:-.035em;line-height:1}}
.top{{position:absolute;left:70px;right:70px;top:58px;display:flex;justify-content:space-between;align-items:center;font:800 22px/1 Manrope;letter-spacing:.16em;text-transform:uppercase;opacity:.8}}
.top .lg{{display:flex;align-items:center;gap:14px;letter-spacing:.04em;text-transform:none;font:800 26px/1 Manrope;letter-spacing:-.01em;opacity:1}}
.top .lg i{{width:38px;height:38px;border-radius:11px;background:var(--acc);display:grid;place-items:center}}
.bot{{position:absolute;left:70px;right:70px;bottom:54px;display:flex;justify-content:space-between;align-items:center;font:700 24px/1 Manrope;opacity:.75}}
.swipe{{display:flex;gap:10px;align-items:center}}
.phone{{position:absolute;border-radius:64px;padding:14px;background:#1e1e22;box-shadow:0 60px 120px -40px rgba(0,0,0,.6),inset 0 0 0 2px rgba(255,255,255,.12)}}
.phone::after{{content:"";position:absolute;top:30px;left:50%;transform:translateX(-50%);width:120px;height:34px;border-radius:20px;background:#0b0b0d}}
.phone .scr{{border-radius:50px;overflow:hidden;width:100%;aspect-ratio:390/844;background:#fff}}
.phone img{{width:100%;height:100%;object-fit:cover;object-position:top;display:block}}
.acc{{color:var(--acc)}}
.chip{{position:absolute;background:#fff;color:#111;border-radius:26px;padding:20px 26px;display:flex;gap:16px;align-items:center;box-shadow:0 30px 60px -24px rgba(0,0,0,.5);font:800 26px/1.15 Manrope}}
.chip small{{display:block;font:600 20px Manrope;color:#6c675f;margin-top:4px}}
.chip i{{width:52px;height:52px;border-radius:15px;display:grid;place-items:center;background:var(--acc);color:#fff;font-style:normal;font-size:26px;flex:none}}
"""
LOGO = '<svg width="24" height="24" viewBox="0 0 32 32"><path d="M6 9l4 14L16 11l6 12L26 9" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

FIT = """<script>document.fonts.ready.then(function(){document.querySelectorAll('h1.d,h2.d,.fit').forEach(function(el){var fs=parseFloat(getComputedStyle(el).fontSize),mh=+el.dataset.h||1e9;el.style.overflowWrap='normal';while((el.scrollWidth>el.clientWidth+1||el.offsetHeight>mh)&&fs>28){fs-=2;el.style.fontSize=fs+'px'}});document.body.dataset.ok=1})</script>"""
def page(css_vars, body, extra=""):
    return f"<!DOCTYPE html><html><head><meta charset=utf-8><style>:root{{{css_vars}}}{BASE}{extra}</style></head><body>{body}{FIT}</body></html>"

def frame(n, tot, label, swipe=True):
    return (f'<div class="top"><span class="lg"><i>{LOGO}</i>Ilian Web Express</span><span>{label}</span></div>'
            f'<div class="bot"><span>@ilianwebexpress</span><span class="swipe">{"Glisse " + ARROW if swipe and n < tot else f"{n}/{tot}"}</span></div>')

def phone(img, x, y, w, rot=0, z=1):
    return f'<div class="phone" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg);z-index:{z}"><div class="scr"><img src="{SH}/{img}"></div></div>'

BRAND = "--W:1080px;--H:1350px;--bg:#111114;--ink:#fff;--acc:#ff5a36;--cream:#f4efe6"
CREAM = "--W:1080px;--H:1350px;--bg:#f4efe6;--ink:#111114;--acc:#ff5a36"
HOT = "--W:1080px;--H:1350px;--bg:#ff5a36;--ink:#fff;--acc:#111114"

SLIDES = {}

# ───── Carrousel OFFRE (8 slides) ─────
T = 8
SLIDES["offre-1"] = page(BRAND, frame(1, T, "Salons · Barbiers · Instituts") +
    '<div style="position:absolute;inset:0;background:radial-gradient(60% 45% at 85% 30%,rgba(255,90,54,.38),transparent 70%)"></div>'
    '<h1 class="d" data-h="420" style="position:absolute;left:70px;top:150px;font-size:112px;width:940px;z-index:3">Votre salon perd des clients <span class="acc">à 23h.</span></h1>'
    '<p style="position:absolute;left:70px;top:600px;width:440px;font:600 34px/1.35 Manrope;color:#cfc9bf;z-index:3">Voici comment les récupérer, sans payer d\'abonnement.</p>'
    + phone("sh_exemple-coiffure_hero.png", 600, 610, 370, 6, 2) + phone("sh_exemple-barbier_hero.png", 380, 760, 320, -7, 1) +
    '<div class="chip" style="left:70px;top:960px;z-index:4"><i>🔔</i><span>Nouvelle réservation<small>Balayage · samedi 10h · 23h12</small></span></div>')

SLIDES["offre-2"] = page(CREAM, frame(2, T, "Le problème") +
    '<h2 class="d" style="position:absolute;left:70px;top:170px;font-size:96px;width:940px">Il est 23h12. Une cliente veut réserver.</h2>'
    '<div style="position:absolute;left:70px;right:70px;top:560px;background:#fff;border-radius:44px;padding:44px;box-shadow:0 40px 80px -50px rgba(0,0,0,.4)">'
    '<div style="display:flex;gap:18px;align-items:center;margin-bottom:34px"><div style="width:74px;height:74px;border-radius:50%;background:#e9c2a6"></div><div><b style="font:800 32px Manrope">Cliente</b><div style="font:600 22px Manrope;color:#8a847b">en ligne il y a 2 min</div></div></div>'
    '<div style="background:#f1efe9;border-radius:30px 30px 30px 8px;padding:24px 30px;font:600 32px/1.35 Manrope;width:640px">Bonsoir, vous avez une place demain pour un balayage ?</div>'
    '<div style="font:600 22px Manrope;color:#8a847b;margin-top:14px">23:12 · Vu</div>'
    '<div style="margin-top:30px;border:3px dashed #d9d1c4;border-radius:30px;padding:24px 30px;font:700 30px Manrope;color:#a49d92">… pas de réponse, le salon est fermé.</div></div>'
    '<p style="position:absolute;left:70px;bottom:130px;width:900px;font:800 44px/1.2 Manrope">Le lendemain, elle a réservé <span class="acc">ailleurs.</span></p>')

SLIDES["offre-3"] = page(BRAND, frame(3, T, "La solution") +
    '<h2 class="d" data-h="420" style="position:absolute;left:70px;top:170px;font-size:84px;width:490px">Votre site.<br>Votre <span class="acc">agenda.</span><br>24h/24.</h2>'
    '<p style="position:absolute;left:70px;top:620px;width:470px;font:600 32px/1.4 Manrope;color:#cfc9bf">Vos clients choisissent la prestation, la personne et l\'heure. En 30 secondes, sans appel ni appli.</p>'
    + phone("sh_exemple-coiffure_slots.png", 590, 190, 420, 4, 2) +
    '<div class="chip" style="left:70px;top:1000px;z-index:4"><i>✓</i><span>RDV confirmé<small>pendant que vous dormez</small></span></div>')

feats = [("📅", "Réservation 24h/24", "créneaux en temps réel"), ("💳", "Acompte en ligne", "fini les lapins"),
         ("🔔", "Rappel automatique", "SMS ou e-mail la veille"), ("🎁", "Carte cadeau", "vendue même fermé"),
         ("⭐", "Avis Google", "mis en avant"), ("❤️", "Fidélité digitale", "10e passage offert")]
SLIDES["offre-4"] = page(CREAM, frame(4, T, "Ce que fait votre site") +
    '<h2 class="d" style="position:absolute;left:70px;top:160px;font-size:92px;width:940px">Tout ce qu\'un site parfait fait.</h2>'
    '<div style="position:absolute;left:70px;right:70px;top:420px;display:grid;grid-template-columns:1fr 1fr;gap:22px">'
    + "".join(f'<div style="background:#fff;border-radius:34px;padding:34px 30px"><div style="font-size:54px;margin-bottom:18px">{i}</div><b style="font:800 34px/1.15 Manrope;display:block">{t}</b><span style="font:600 25px Manrope;color:#8a847b">{s}</span></div>' for i, t, s in feats) +
    '</div>')

SLIDES["offre-5"] = page(BRAND, frame(5, T, "Comparez") +
    '<h2 class="d" style="position:absolute;left:70px;top:160px;font-size:92px;width:940px">Louer une page, ou <span class="acc">avoir</span> votre site ?</h2>'
    '<div style="position:absolute;left:70px;right:70px;top:500px;display:grid;grid-template-columns:1fr 1fr;gap:22px">'
    '<div style="background:#1f1f24;border-radius:36px;padding:40px 34px;color:#9b958c"><b style="font:800 36px/1.1 Manrope;color:#cfc9bf;display:block;margin-bottom:30px">Plateforme</b>'
    + "".join(f'<div style="font:600 28px/1.3 Manrope;margin-bottom:24px;display:flex;gap:14px"><span style="color:#6d675f">✕</span>{t}</div>' for t in ["Abonnement tous les mois", "Concurrents à côté de vous", "Même look que tout le monde", "Vous arrêtez, vous perdez tout"]) +
    '</div><div style="background:#ff5a36;border-radius:36px;padding:40px 34px;color:#fff"><b style="font:800 36px/1.1 Manrope;display:block;margin-bottom:30px">Votre site</b>'
    + "".join(f'<div style="font:700 28px/1.3 Manrope;margin-bottom:24px;display:flex;gap:14px"><span>✓</span>{t}</div>' for t in ["Payé une seule fois", "Zéro concurrent sur votre page", "Design unique, à votre image", "Il vous appartient"]) +
    '</div></div>')

SLIDES["offre-6"] = page(CREAM, frame(6, T, "Le prix") +
    '<h2 class="d" style="position:absolute;left:70px;top:160px;font-size:96px;width:940px">Un prix. Une fois. <span class="acc">Point.</span></h2>'
    '<div style="position:absolute;left:70px;right:70px;top:440px;display:grid;gap:22px">'
    '<div style="background:#fff;border-radius:40px;padding:40px 44px;display:flex;justify-content:space-between;align-items:center"><div><b style="font:800 26px Manrope;letter-spacing:.14em;color:#ff5a36">ESSENTIEL</b><div style="font:600 26px/1.35 Manrope;color:#6c675f;margin-top:10px;width:430px">Site sur-mesure, demandes de RDV sur WhatsApp, avis, horaires</div></div><div class="d fit" style="font-size:104px;width:330px;text-align:right">350€</div></div>'
    '<div style="background:#111114;color:#fff;border-radius:40px;padding:40px 44px;display:flex;justify-content:space-between;align-items:center;position:relative"><span style="position:absolute;top:-20px;right:40px;background:#ff5a36;font:800 20px Manrope;letter-spacing:.12em;padding:12px 18px;border-radius:99px">RECOMMANDÉ</span><div><b style="font:800 26px Manrope;letter-spacing:.14em;color:#ff5a36">COMPLET</b><div style="font:600 26px/1.35 Manrope;color:#bdb7ad;margin-top:10px;width:430px">+ réservation en temps réel, acompte, rappels, carte cadeau, fidélité</div></div><div class="d fit" style="font-size:104px;width:330px;text-align:right">490€</div></div>'
    '</div>'
    '<div style="position:absolute;left:70px;right:70px;bottom:140px;display:flex;gap:16px;flex-wrap:wrap">'
    + "".join(f'<span style="background:#fff;border-radius:99px;padding:18px 26px;font:800 26px Manrope">✓ {t}</span>' for t in ["Sans abonnement", "Sans commission", "En ligne en 48 h"]) + '</div>')

SLIDES["offre-7"] = page(BRAND, frame(7, T, "Pour votre commerce") +
    '<h2 class="d" data-h="260" style="position:absolute;left:70px;top:160px;font-size:92px;width:940px">Adapté à <span class="acc">votre</span> commerce.</h2>'
    '<p style="position:absolute;left:70px;top:450px;width:900px;font:600 32px/1.4 Manrope;color:#cfc9bf">Vos couleurs, vos prestations, vos photos. Barbier, coiffure, ongles… et aussi restaurant, boulangerie, artisan.</p>'
    + phone("sh_exemple-barbier_hero.png", 80, 680, 300, -6, 1) + phone("sh_exemple-coiffure_hero.png", 390, 640, 300, 0, 3) + phone("sh_exemple-institut_hero.png", 700, 680, 300, 6, 2))

SLIDES["offre-8"] = page(HOT, frame(8, T, "Démo gratuite", swipe=False) +
    '<h2 class="d" data-h="420" style="position:absolute;left:70px;top:160px;font-size:118px;width:940px">Votre démo gratuite en 24 h.</h2>'
    '<div style="position:absolute;left:70px;right:70px;top:600px;background:#111114;color:#fff;border-radius:44px;padding:48px">'
    '<div style="font:700 30px Manrope;color:#bdb7ad;margin-bottom:16px">Envoyez-moi en message :</div>'
    '<div class="d fit" style="font-size:140px;color:#ff5a36;width:840px;white-space:nowrap">« DÉMO »</div>'
    '<div style="font:600 30px/1.4 Manrope;color:#e7e2d9;margin-top:18px">+ le nom de votre commerce. Vous recevez un site à votre nom, sans engagement.</div></div>'
    '<div style="position:absolute;left:70px;bottom:120px;font:800 32px Manrope">Vous payez seulement quand il est en ligne.</div>')

# ───── Carrousels EXEMPLES (5 slides chacun) ─────
EX = [
    ("barbier", "exemple-barbier", "Atelier Ferro", "Barbier", "--bg:#121212;--ink:#f1ece3;--acc:#c9a063", "#1c1b1e", "Noir, laiton, choix du barbier."),
    ("coiffure", "exemple-coiffure", "Maison Céleste", "Salon de coiffure", "--bg:#f6f1ea;--ink:#2a211c;--acc:#b8613f", "#fffdf9", "Terracotta, crème, forfait mariée."),
    ("institut", "exemple-institut", "Studio Nacre", "Ongles & regard", "--bg:#fbf4f2;--ink:#34222a;--acc:#c2557a", "#ffffff", "Rose nacré, nail art, fidélité."),
]
for key, slug, nom, metier, vars_, surf, tag in EX:
    V = "--W:1080px;--H:1350px;" + vars_
    lbl = f"Site exemple · {metier}"
    SLIDES[f"{key}-1"] = page(V, frame(1, 5, lbl) +
        f'<div style="position:absolute;inset:0;background:radial-gradient(55% 45% at 80% 35%,color-mix(in srgb,var(--acc) 30%,transparent),transparent 70%)"></div>'
        f'<div style="position:absolute;left:70px;top:170px;font:800 24px Manrope;letter-spacing:.18em;text-transform:uppercase;color:var(--acc)">{metier}</div>'
        f'<h2 class="d" data-h="300" style="position:absolute;left:70px;top:220px;font-size:96px;width:460px">{nom}</h2>'
        f'<p style="position:absolute;left:70px;top:560px;width:440px;font:600 32px/1.4 Manrope;opacity:.75">{tag} Réservation, acompte et rappels intégrés.</p>'
        f'<div style="position:absolute;left:70px;top:820px;width:440px;display:grid;gap:14px">'
        + "".join(f'<div style="background:{surf};border-radius:22px;padding:20px 24px;font:800 26px Manrope;display:flex;gap:14px;align-items:center"><span style="color:var(--acc)">✓</span>{t}</div>' for t in ["Réservation 24h/24", "Acompte en ligne", "Rappel la veille"]) +
        '</div>' + phone(f"sh_{slug}_art.png", 560, 200, 420, 4, 2))
    steps = [("slots", "Réservation en 30 s", "Prestation, personne, créneau. Les heures prises sont barrées automatiquement."),
             ("pay", "Acompte en ligne", "Votre client bloque son créneau en payant une partie. Fini les rendez-vous oubliés."),
             ("done", "Confirmé + rappel", "Confirmation par SMS, rappel la veille, ajout à l'agenda en un clic.")]
    for i, (shot, h, p) in enumerate(steps, start=2):
        SLIDES[f"{key}-{i}"] = page(V, frame(i, 5, lbl) +
            f'<div style="position:absolute;left:70px;top:160px;font:800 26px Manrope;color:var(--acc)">0{i-1}</div>'
            f'<h2 class="d" data-h="330" style="position:absolute;left:70px;top:205px;font-size:76px;width:450px">{h}</h2>'
            f'<p style="position:absolute;left:70px;top:560px;width:430px;font:600 30px/1.42 Manrope;opacity:.75">{p}</p>'
            + phone(f"sh_{slug}_{shot}.png", 560, 170, 430, 0, 2))
    SLIDES[f"{key}-5"] = page(V, frame(5, 5, lbl, swipe=False) +
        f'<h2 class="d" data-h="330" style="position:absolute;left:70px;top:170px;font-size:76px;width:450px">Carte cadeau & fidélité</h2>'
        f'<p style="position:absolute;left:70px;top:520px;width:430px;font:600 30px/1.42 Manrope;opacity:.75">Vendez des cartes cadeaux même quand vous êtes fermé.</p>'
        f'<div style="position:absolute;left:70px;bottom:130px;width:440px;background:var(--acc);color:#fff;border-radius:34px;padding:34px">'
        f'<div style="font:800 34px/1.2 Manrope">Le même pour votre {"salon" if key != "institut" else "institut"} ?</div>'
        f'<div style="font:700 26px/1.35 Manrope;margin-top:10px;opacity:.9">Écrivez « DÉMO » en message. Démo gratuite en 24 h.</div></div>'
        + phone(f"sh_{slug}_gift.png", 560, 170, 430, 0, 2))

# ───── Post « 3 étapes » ─────
SLIDES["etapes"] = page(CREAM, frame(1, 1, "Comment ça marche", swipe=False) +
    '<h2 class="d" style="position:absolute;left:70px;top:160px;font-size:100px;width:940px">Votre site en <span class="acc">3 étapes.</span></h2>'
    '<div style="position:absolute;left:70px;right:70px;top:450px;display:grid;gap:22px">'
    + "".join(f'<div style="background:{"#111114" if n == 3 else "#fff"};color:{"#fff" if n == 3 else "#111114"};border-radius:38px;padding:36px 40px;display:flex;gap:34px;align-items:center"><div class="d" style="font-size:84px;color:#ff5a36;width:150px;flex:none">0{n}</div><div><b style="font:800 40px/1.15 Manrope;display:block">{t}</b><span style="font:600 27px/1.35 Manrope;opacity:.7">{s}</span></div></div>'
              for n, t, s in [(1, "Démo gratuite en 24 h", "Envoyez le nom de votre commerce."), (2, "Vous ajustez", "Couleurs, textes, photos : tout se change."), (3, "En ligne en 48 h", "Vous testez, puis vous payez. Une fois.")]) + '</div>')

# ───── Story ─────
STORY = "--W:1080px;--H:1920px;--bg:#111114;--ink:#fff;--acc:#ff5a36"
SLIDES["story"] = page(STORY,
    '<div style="position:absolute;inset:0;background:radial-gradient(70% 40% at 80% 30%,rgba(255,90,54,.45),transparent 70%)"></div>'
    '<div style="position:absolute;left:80px;top:180px;font:800 30px Manrope;letter-spacing:.2em;color:#ff5a36">NOUVEAU</div>'
    '<h1 class="d" style="position:absolute;left:80px;top:240px;font-size:130px;width:920px">Des sites qui remplissent l\'agenda.</h1>'
    + phone("sh_exemple-coiffure_slots.png", 300, 760, 480, -4, 2) +
    '<div style="position:absolute;left:80px;right:80px;bottom:160px;background:#ff5a36;border-radius:44px;padding:44px;text-align:center;z-index:5">'
    '<div style="font:800 40px/1.2 Manrope">Démo gratuite de votre salon</div><div class="d fit" style="font-size:96px;margin-top:12px;white-space:nowrap;width:832px">Écris « DÉMO »</div></div>')

# ───── Photo de profil ─────
SLIDES["profil"] = ("<!DOCTYPE html><html><head><style>*{margin:0}html,body{width:1080px;height:1080px}body{background:#ff5a36;display:grid;place-items:center}</style></head><body>"
    '<svg width="700" height="700" viewBox="0 0 32 32"><path d="M5.5 9l4.2 14.5L16 11l6.3 12.5L26.5 9" fill="none" stroke="#fff" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg></body></html>')

# ───── Image de partage du site ─────
SLIDES["og"] = page("--W:1200px;--H:630px;--bg:#111114;--ink:#fff;--acc:#ff5a36",
    '<div style="position:absolute;inset:0;background:radial-gradient(60% 70% at 85% 30%,rgba(255,90,54,.4),transparent 70%)"></div>'
    '<h1 class="d" style="position:absolute;left:70px;top:120px;font-size:96px;width:700px">Le site qui remplit votre agenda.</h1>'
    '<div style="position:absolute;left:70px;bottom:70px;font:700 30px Manrope;color:#cfc9bf">Ilian Web Express · démo gratuite en 24 h</div>'
    + phone("sh_exemple-coiffure_hero.png", 860, 90, 280, 6, 2))

SIZES = {"story": (1080, 1920), "profil": (1080, 1080), "og": (1200, 630)}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in SLIDES.items():
            w, h = SIZES.get(name, (1080, 1350))
            pg = await b.new_page(viewport={"width": w, "height": h})
            tmp = pathlib.Path(f"/tmp/ig_{name}.html"); tmp.write_text(html, encoding="utf-8")
            await pg.goto(f"file://{tmp}"); await pg.wait_for_timeout(300)
            if "FIT" and "fonts.ready" in html: await pg.wait_for_selector("body[data-ok]", timeout=5000)
            ext = "png" if name == "og" else "jpg"
            await pg.screenshot(path=str(OUT / f"{name}.{ext}"), type="png" if ext == "png" else "jpeg", quality=None if ext == "png" else 92)
            await pg.close()
        await b.close()
    print(len(SLIDES), "visuels")

asyncio.run(main())
