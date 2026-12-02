# Générateur des sites EXEMPLES haut de gamme (vitrine Instagram d'Ilian Web Express).
# Marques fictives. Usage : python3 _outils/vitrine.py  -> écrit exemple-*/index.html
import json, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE_ILIAN = "https://demos.5zv44jkgf8.workers.dev/"

def e(s): return html.escape(str(s), quote=True)

def font_faces(fonts):
    out = []
    for fam, file, w, st in fonts:
        out.append(f"@font-face{{font-family:'{fam}';src:url('../_fonts/{file}') format('woff2');font-weight:{w};font-style:{st};font-display:swap}}")
    return "\n".join(out)

TEMPLATE = r"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>%%NOM%% · %%METIER%% — site exemple Ilian Web Express</title>
<meta name="description" content="%%DESC%%">
<meta name="robots" content="noindex">
<meta name="theme-color" content="%%BG%%">
<link rel="icon" href="data:image/svg+xml,%%FAVICON%%">
<style>
%%FONTFACES%%
:root{
  --bg:%%BG%%;--bg2:%%BG2%%;--surface:%%SURFACE%%;--ink:%%INK%%;--muted:%%MUTED%%;--line:%%LINE%%;
  --acc:%%ACC%%;--acc2:%%ACC2%%;--on-acc:%%ONACC%%;--ok:#2f9e63;
  --display:%%DISPLAY%%;--sans:%%SANS%%;--r:%%RADIUS%%;
  --dw:%%DW%%;--dls:%%DLS%%;--dtt:%%DTT%%;
}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:76px;-webkit-text-size-adjust:100%}
body{font:16px/1.6 var(--sans);background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased;overflow-x:hidden;padding-bottom:84px}
@media(min-width:900px){body{padding-bottom:0}}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;cursor:pointer}
svg{display:block}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
.d{font-family:var(--display);font-weight:var(--dw);letter-spacing:var(--dls);text-transform:var(--dtt);line-height:1.02}
.kick{font:600 12px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--acc)}
.muted{color:var(--muted)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:52px;padding:0 26px;border-radius:999px;border:1.5px solid transparent;font:600 15.5px/1 var(--sans);transition:transform .15s,background .2s,border-color .2s,box-shadow .2s;white-space:nowrap}
.btn:active{transform:scale(.97)}
.btn-acc{background:var(--acc);color:var(--on-acc);box-shadow:0 14px 30px -14px var(--acc)}
.btn-acc:hover{filter:brightness(1.06)}
.btn-ghost{border-color:var(--line);background:transparent}
.btn-ghost:hover{border-color:var(--ink)}
.btn svg{width:18px;height:18px}

/* bandeau exemple */
.promo{position:relative;z-index:70;background:#0e0e10;color:#e9e6df;font-size:13px;line-height:1.35;padding:9px 14px;display:flex;align-items:center;justify-content:center;gap:10px;flex-wrap:wrap;text-align:center}
.promo b{color:#fff}
.promo a{background:#fff;color:#0e0e10;font-weight:700;padding:6px 12px;border-radius:999px;font-size:12.5px}

/* nav */
nav.top{position:sticky;top:0;z-index:60;background:color-mix(in srgb,var(--bg) 84%,transparent);backdrop-filter:blur(14px) saturate(1.3);-webkit-backdrop-filter:blur(14px) saturate(1.3);border-bottom:1px solid var(--line)}
nav.top .wrap{display:flex;align-items:center;justify-content:space-between;height:66px;gap:16px}
.logo{display:flex;align-items:center;gap:10px}
.logo .d{font-size:24px}
.logo small{font:600 10.5px/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--muted);display:block;margin-top:3px}
.nl{display:none;gap:26px;font-size:14.5px;font-weight:500;color:var(--muted)}
.nl a:hover{color:var(--ink)}
@media(min-width:900px){.nl{display:flex}}
nav.top .btn{min-height:42px;padding:0 18px;font-size:14px}

/* héros */
.hero{position:relative;overflow:hidden;isolation:isolate}
.hero .wrap{display:grid;gap:34px;padding-top:44px;padding-bottom:70px;align-items:center}
@media(min-width:900px){.hero .wrap{grid-template-columns:1.08fr .92fr;padding-top:76px;padding-bottom:100px}}
.pill{display:inline-flex;align-items:center;gap:9px;border:1px solid var(--line);background:var(--surface);padding:7px 14px 7px 11px;border-radius:999px;font-size:13px;font-weight:500}
.pill .dot{width:8px;height:8px;border-radius:50%;background:#999}
.pill.open .dot{background:var(--ok);box-shadow:0 0 0 0 rgba(47,158,99,.55);animation:pu 2s infinite}
@keyframes pu{70%{box-shadow:0 0 0 9px rgba(47,158,99,0)}100%{box-shadow:0 0 0 0 rgba(47,158,99,0)}}
.hero h1{font-size:clamp(48px,12vw,104px);margin:22px 0 20px}
.hero h1 em{font-style:italic;color:var(--acc)}
.hero p.lead{font-size:18px;color:var(--muted);max-width:500px}
.hero .cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px}
.proofs{display:flex;gap:26px;flex-wrap:wrap;margin-top:34px}
.proofs div{font-size:13px;color:var(--muted)}
.proofs b{display:block;font-family:var(--display);font-weight:var(--dw);font-size:28px;color:var(--ink);letter-spacing:var(--dls);line-height:1.1}
.art{position:relative;aspect-ratio:4/5;max-width:470px;width:100%;margin:0 auto}
.art>svg{width:100%;height:100%}
.float{position:absolute;background:var(--surface);border:1px solid var(--line);border-radius:18px;padding:12px 14px;box-shadow:0 24px 50px -26px rgba(0,0,0,.45);font-size:13px;display:flex;gap:10px;align-items:center;animation:fl 6s ease-in-out infinite}
.float b{display:block;font-size:14px}
.float .ic{width:36px;height:36px;border-radius:11px;background:var(--acc);color:var(--on-acc);display:grid;place-items:center;flex:none}
.float .ic svg{width:18px;height:18px}
.f1{left:-4%;bottom:16%}.f2{right:-3%;top:12%;animation-delay:-3s}
@keyframes fl{50%{transform:translateY(-8px)}}
@media(prefers-reduced-motion:reduce){.float,.pill.open .dot,.marq-in{animation:none!important}}

/* bande défilante */
.marq{border-block:1px solid var(--line);overflow:hidden;background:var(--bg2)}
.marq-in{display:flex;gap:40px;width:max-content;padding:16px 0;animation:mq 32s linear infinite}
.marq-in span{font-family:var(--display);font-weight:var(--dw);letter-spacing:var(--dls);text-transform:var(--dtt);font-size:22px;white-space:nowrap;display:flex;align-items:center;gap:40px}
.marq-in span::after{content:"✦";color:var(--acc);font-size:14px}
@keyframes mq{to{transform:translateX(-50%)}}

section{padding:84px 0}
.head{max-width:640px;margin-bottom:40px}
.head h2{font-size:clamp(38px,8vw,64px);margin:14px 0 14px}
.head p{color:var(--muted);font-size:17px}

/* prestations */
.tabs{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;margin-bottom:24px;padding-bottom:4px}
.tabs::-webkit-scrollbar{display:none}
.tab{flex:none;border:1.5px solid var(--line);background:transparent;border-radius:999px;padding:10px 18px;font-weight:600;font-size:14px}
.tab[aria-selected=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.svc{display:grid;gap:12px}
@media(min-width:760px){.svc{grid-template-columns:1fr 1fr}}
.sv{display:flex;align-items:center;gap:16px;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:18px 18px 18px 20px;transition:border-color .2s,transform .2s}
.sv:hover{border-color:var(--acc);transform:translateY(-2px)}
.sv .t{flex:1;min-width:0}
.sv h3{font:600 17px/1.3 var(--sans);margin-bottom:3px}
.sv p{font-size:13.5px;color:var(--muted)}
.sv .pr{text-align:right;flex:none}
.sv .pr b{display:block;font-family:var(--display);font-weight:var(--dw);font-size:24px;letter-spacing:var(--dls);line-height:1}
.sv .pr small{color:var(--muted);font-size:12.5px}
.sv .go{flex:none;width:40px;height:40px;border-radius:50%;border:1.5px solid var(--line);display:grid;place-items:center;background:transparent;transition:.2s}
.sv:hover .go{background:var(--acc);border-color:var(--acc);color:var(--on-acc)}
.sv .go svg{width:16px;height:16px}
.hide{display:none!important}

/* équipe */
.team{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}
.mem{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
.mem .ph{aspect-ratio:1/1;display:grid;place-items:center;position:relative}
.mem .ph svg{width:100%;height:100%}
.mem .in{padding:16px 18px 18px}
.mem h3{font-family:var(--display);font-weight:var(--dw);letter-spacing:var(--dls);text-transform:var(--dtt);font-size:26px;line-height:1.1}
.mem p{font-size:13.5px;color:var(--muted);margin-top:4px}

/* réservation */
.book{background:var(--bg2);border-block:1px solid var(--line)}
.bk{display:grid;gap:30px}
@media(min-width:960px){.bk{grid-template-columns:.8fr 1.2fr;align-items:start}}
.perks{list-style:none;display:grid;gap:14px;margin-top:8px}
.perks li{display:flex;gap:14px;align-items:flex-start}
.perks .ic{flex:none;width:40px;height:40px;border-radius:12px;background:var(--surface);border:1px solid var(--line);display:grid;place-items:center;color:var(--acc)}
.perks .ic svg{width:19px;height:19px}
.perks b{display:block;font-size:15px}
.perks span{font-size:13.5px;color:var(--muted)}
.card{background:var(--surface);border:1px solid var(--line);border-radius:calc(var(--r) + 8px);box-shadow:0 40px 80px -50px rgba(0,0,0,.5);overflow:hidden}
.steps{display:flex;border-bottom:1px solid var(--line)}
.steps span{flex:1;text-align:center;font-size:11.5px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);padding:14px 4px;position:relative}
.steps span.on{color:var(--ink)}
.steps span.on::after{content:"";position:absolute;left:18%;right:18%;bottom:-1px;height:2.5px;border-radius:3px;background:var(--acc)}
.steps span.done{color:var(--acc)}
.pane{padding:22px 20px 24px}
@media(min-width:560px){.pane{padding:28px}}
.pane h3{font:600 19px/1.3 var(--sans);margin-bottom:4px}
.pane .sub{font-size:13.5px;color:var(--muted);margin-bottom:18px}
.opt{display:grid;gap:8px}
.o{display:flex;align-items:center;gap:12px;width:100%;text-align:left;border:1.5px solid var(--line);background:transparent;border-radius:14px;padding:13px 14px;transition:.15s}
.o:hover{border-color:var(--muted)}
.o[aria-pressed=true]{border-color:var(--acc);background:color-mix(in srgb,var(--acc) 9%,transparent)}
.o .t{flex:1}
.o b{display:block;font-size:15px;font-weight:600}
.o small{color:var(--muted);font-size:12.5px}
.o .p{font-weight:700}
.av{width:38px;height:38px;border-radius:50%;flex:none;display:grid;place-items:center;font-weight:700;font-size:14px;color:#fff}
.days{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-bottom:4px;margin-bottom:16px}
.days::-webkit-scrollbar{display:none}
.day{flex:none;width:62px;border:1.5px solid var(--line);background:transparent;border-radius:14px;padding:9px 0;text-align:center}
.day span{display:block;font-size:11px;text-transform:uppercase;letter-spacing:.06em;color:var(--muted)}
.day b{display:block;font-size:20px;font-weight:700;line-height:1.3}
.day[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:var(--bg)}
.day[aria-pressed=true] span{color:inherit;opacity:.7}
.day:disabled{opacity:.35;cursor:not-allowed}
.slots{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
@media(min-width:560px){.slots{grid-template-columns:repeat(5,1fr)}}
.slot{border:1.5px solid var(--line);background:transparent;border-radius:11px;padding:10px 0;font-weight:600;font-size:14px}
.slot[aria-pressed=true]{background:var(--acc);border-color:var(--acc);color:var(--on-acc)}
.slot:disabled{text-decoration:line-through;opacity:.35;cursor:not-allowed}
.fld{display:grid;gap:10px}
.fld input{width:100%;font:16px var(--sans);padding:14px 15px;border:1.5px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink)}
.fld input:focus{outline:none;border-color:var(--acc);box-shadow:0 0 0 4px color-mix(in srgb,var(--acc) 22%,transparent)}
.tog{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px dashed var(--line);font-size:14px}
.tog:last-of-type{border:0}
.sw{position:relative;width:46px;height:28px;flex:none}
.sw input{opacity:0;width:0;height:0;position:absolute}
.sw i{position:absolute;inset:0;border-radius:99px;background:var(--line);transition:.2s}
.sw i::after{content:"";position:absolute;left:3px;top:3px;width:22px;height:22px;border-radius:50%;background:#fff;transition:.2s;box-shadow:0 2px 6px rgba(0,0,0,.25)}
.sw input:checked+i{background:var(--acc)}
.sw input:checked+i::after{transform:translateX(18px)}
.sw input:focus-visible+i{box-shadow:0 0 0 4px color-mix(in srgb,var(--acc) 30%,transparent)}
.chk{display:flex;gap:10px;align-items:flex-start;font-size:12.5px;color:var(--muted);margin-top:14px}
.chk input{width:18px;height:18px;margin-top:2px;accent-color:var(--acc);flex:none}
.hp{position:absolute;left:-9999px}
.err{display:none;margin-top:14px;padding:11px 14px;border-radius:11px;background:#fdecea;color:#a33a2b;font-size:13.5px}
.err.on{display:block}
.nav2{display:flex;gap:10px;margin-top:22px}
.nav2 .btn{flex:1}
.nav2 .back{flex:0 0 auto;padding:0 18px}
.sum{background:var(--bg);border:1px solid var(--line);border-radius:14px;padding:14px 16px;font-size:14px;margin-bottom:16px}
.sum div{display:flex;justify-content:space-between;gap:12px;padding:5px 0}
.sum div+div{border-top:1px dashed var(--line)}
.sum span{color:var(--muted)}
.sum .tot{font-weight:700;font-size:15.5px}
.pay{display:grid;gap:8px}
.stripe{display:flex;align-items:center;justify-content:center;gap:8px;font-size:12px;color:var(--muted);margin-top:12px}
.stripe svg{width:14px;height:14px}
.done{text-align:center;padding:30px 22px 30px}
.done .big{width:72px;height:72px;border-radius:50%;margin:0 auto 18px;background:color-mix(in srgb,var(--ok) 16%,transparent);color:var(--ok);display:grid;place-items:center;animation:pop .5s cubic-bezier(.2,1.6,.4,1)}
.done .big svg{width:34px;height:34px}
@keyframes pop{from{transform:scale(.4);opacity:0}}
.done h3{font-family:var(--display);font-weight:var(--dw);letter-spacing:var(--dls);text-transform:var(--dtt);font-size:34px;margin-bottom:6px}
.ref{display:inline-block;font:600 12px/1 ui-monospace,monospace;letter-spacing:.1em;background:var(--bg);border:1px solid var(--line);padding:7px 10px;border-radius:8px;margin:4px 0 16px}
.tl{list-style:none;text-align:left;display:grid;gap:0;margin:18px 0;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.tl li{display:flex;gap:12px;align-items:center;padding:12px 14px;font-size:13.5px;background:var(--bg)}
.tl li+li{border-top:1px solid var(--line)}
.tl .ic{width:30px;height:30px;border-radius:9px;background:var(--surface);border:1px solid var(--line);display:grid;place-items:center;color:var(--acc);flex:none}
.tl .ic svg{width:15px;height:15px}
.tl b{display:block;font-size:14px}
.tl small{color:var(--muted)}
.demo-note{font-size:12px;color:var(--muted);margin-top:14px}

/* carte cadeau + fidélité */
.duo{display:grid;gap:16px}
@media(min-width:900px){.duo{grid-template-columns:1.15fr .85fr}}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:calc(var(--r) + 6px);padding:26px}
.gift{position:relative;aspect-ratio:1.6/1;border-radius:20px;overflow:hidden;color:#fff;padding:22px;display:flex;flex-direction:column;justify-content:space-between;margin-bottom:20px;box-shadow:0 30px 60px -30px rgba(0,0,0,.6)}
.gift .bgart{position:absolute;inset:0;z-index:0}
.gift>*:not(.bgart){position:relative;z-index:1}
.gift .d{font-size:30px}
.gift .amt{font-family:var(--display);font-weight:var(--dw);font-size:52px;letter-spacing:var(--dls);line-height:1}
.gift small{opacity:.8;font-size:12px;letter-spacing:.14em;text-transform:uppercase}
.amts{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:12px}
.amts button{border:1.5px solid var(--line);background:transparent;border-radius:999px;padding:10px 18px;font-weight:600}
.amts button[aria-pressed=true]{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.stamps{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin:18px 0}
.stamp{aspect-ratio:1;border-radius:50%;border:1.5px dashed var(--line);display:grid;place-items:center;color:var(--muted);font-size:12px;font-weight:600}
.stamp.on{border:0;background:var(--acc);color:var(--on-acc)}
.stamp.on svg{width:46%;height:46%}
.stamp.gift10{border:1.5px solid var(--acc);color:var(--acc)}

/* galerie */
.gal{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
@media(min-width:760px){.gal{grid-template-columns:repeat(4,1fr)}}
.gal figure{position:relative;border-radius:var(--r);overflow:hidden;aspect-ratio:3/4}
.gal figure:nth-child(1){grid-row:span 2;aspect-ratio:auto}
.gal figure svg{width:100%;height:100%}
.gal figcaption{position:absolute;left:12px;bottom:12px;background:rgba(0,0,0,.5);backdrop-filter:blur(6px);color:#fff;font-size:12px;font-weight:600;padding:6px 10px;border-radius:999px}
.galnote{margin-top:14px;font-size:13px;color:var(--muted)}

/* avis */
.rev{display:grid;gap:14px}
@media(min-width:900px){.rev{grid-template-columns:repeat(3,1fr)}}
.rv{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:24px}
.rv .st{color:var(--acc);letter-spacing:2px}
.rv p{font-family:var(--display);font-weight:var(--dw);letter-spacing:var(--dls);font-size:21px;line-height:1.35;margin:12px 0 16px;text-transform:none}
.rv footer{font-size:13px;color:var(--muted)}

/* infos */
.info{display:grid;gap:16px}
@media(min-width:900px){.info{grid-template-columns:1fr 1fr}}
table.h{width:100%;border-collapse:collapse;font-size:15px}
table.h td{padding:11px 0;border-bottom:1px solid var(--line)}
table.h td:last-child{text-align:right;font-weight:600}
table.h tr.now td{color:var(--acc)}
table.h tr:last-child td{border:0}
.map{height:190px;border-radius:16px;overflow:hidden;margin-bottom:18px;background:var(--bg2)}
.map svg{width:100%;height:100%}
.acts{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
.acts .btn{flex:1;min-width:140px;min-height:48px}

/* faq */
details{border-bottom:1px solid var(--line)}
summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;padding:20px 0;font-weight:600;font-size:16.5px}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-size:24px;line-height:1;color:var(--acc);transition:transform .2s}
details[open] summary::after{transform:rotate(45deg)}
details p{padding:0 0 20px;color:var(--muted);max-width:720px}

/* final */
.final{position:relative;overflow:hidden;background:var(--ink);color:var(--bg);text-align:center}
.final h2{font-size:clamp(44px,10vw,92px);margin:16px auto 20px;max-width:900px}
.final p{opacity:.75;max-width:520px;margin:0 auto 30px}
.final .kick{color:var(--acc2)}
footer.ft{padding:40px 0 30px;font-size:13.5px;color:var(--muted)}
footer.ft .wrap{display:flex;flex-wrap:wrap;gap:14px;justify-content:space-between;align-items:center}

/* barre mobile + toast */
.bar{position:fixed;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom));z-index:65;display:grid;grid-template-columns:1fr 1.6fr;gap:8px;padding:8px;border-radius:22px;background:color-mix(in srgb,var(--surface) 92%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1px solid var(--line);box-shadow:0 20px 40px -20px rgba(0,0,0,.5)}
.bar .btn{min-height:48px}
@media(min-width:900px){.bar{display:none}}
.toast{position:fixed;left:50%;bottom:100px;transform:translate(-50%,20px);opacity:0;pointer-events:none;z-index:90;background:#111;color:#fff;font-size:14px;padding:12px 18px;border-radius:14px;max-width:88vw;text-align:center;transition:.3s}
.toast.on{opacity:1;transform:translate(-50%,0)}
.rv-in{opacity:0;transform:translateY(22px);transition:opacity .7s ease,transform .7s ease}
.rv-in.vu{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){.rv-in{opacity:1;transform:none}}
%%EXTRACSS%%
</style>
</head>
<body>

<div class="promo"><span><b>Site exemple</b> créé par Ilian Web Express · couleurs, textes et fonctions adaptés à <b>votre</b> commerce</span><a href="%%SITE_ILIAN%%#offre">Je veux le même →</a></div>

<nav class="top" aria-label="Navigation">
  <div class="wrap">
    <a href="#top" class="logo">%%LOGOSVG%%<span><span class="d">%%NOM%%</span><small>%%METIER%%</small></span></a>
    <div class="nl"><a href="#prestations">Prestations</a><a href="#equipe">%%EQUIPE_LBL%%</a><a href="#cadeau">Carte cadeau</a><a href="#infos">Infos</a></div>
    <a href="#reserver" class="btn btn-acc">Réserver</a>
  </div>
</nav>

<header class="hero" id="top">
  %%HEROBG%%
  <div class="wrap">
    <div class="rv-in">
      <span class="pill" id="status"><span class="dot"></span><span id="status-t">%%VILLE%%</span></span>
      <h1 class="d">%%H1%%</h1>
      <p class="lead">%%LEAD%%</p>
      <div class="cta">
        <a href="#reserver" class="btn btn-acc"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4.5" width="18" height="16.5" rx="3"/><path d="M3 9.5h18M8 2.5v4M16 2.5v4"/></svg>Réserver en 30 s</a>
        <a href="#cadeau" class="btn btn-ghost">Offrir une carte cadeau</a>
      </div>
      <div class="proofs">%%PROOFS%%</div>
    </div>
    <div class="art rv-in" aria-hidden="true">
      %%HEROART%%
      <div class="float f1"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg></span><span><b>RDV confirmé</b><span class="muted">%%FLOAT1%%</span></span></div>
      <div class="float f2"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 10-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 01-3.4 0"/></svg></span><span><b>Rappel envoyé</b><span class="muted">la veille à 18h</span></span></div>
    </div>
  </div>
</header>

<div class="marq" aria-hidden="true"><div class="marq-in">%%MARQ%%%%MARQ%%</div></div>

<section id="prestations">
  <div class="wrap">
    <div class="head rv-in"><span class="kick">%%SVC_KICK%%</span><h2 class="d">%%SVC_H2%%</h2><p>%%SVC_P%%</p></div>
    <div class="tabs" role="tablist" id="tabs"></div>
    <div class="svc" id="svc"></div>
  </div>
</section>

<section id="equipe" style="padding-top:20px">
  <div class="wrap">
    <div class="head rv-in"><span class="kick">%%EQUIPE_LBL%%</span><h2 class="d">%%TEAM_H2%%</h2></div>
    <div class="team" id="team"></div>
  </div>
</section>

<section class="book" id="reserver">
  <div class="wrap bk">
    <div class="rv-in">
      <div class="head" style="margin-bottom:26px"><span class="kick">Réservation en ligne</span><h2 class="d">%%BOOK_H2%%</h2><p>24h/24, sans appel, sans application et sans commission sur vos rendez-vous.</p></div>
      <ul class="perks">
        <li><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></span><span><b>Créneaux en temps réel</b><span>Seules les heures libres s'affichent.</span></span></li>
        <li><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 10h19M6 15h4"/></svg></span><span><b>Acompte en ligne</b><span>Fini les rendez-vous oubliés et les lapins.</span></span></li>
        <li><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 10-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 01-3.4 0"/></svg></span><span><b>Rappel automatique</b><span>Par SMS ou e-mail la veille du rendez-vous.</span></span></li>
        <li><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1015.5-6.2L21 8M21 3v5h-5"/></svg></span><span><b>Modification en 1 clic</b><span>Jusqu'à 24h avant, directement depuis le SMS.</span></span></li>
      </ul>
    </div>

    <div class="card rv-in" id="bk">
      <div class="steps" id="steps"><span>Prestation</span><span>%%PRO_STEP%%</span><span>Date</span><span>Infos</span><span>Paiement</span></div>
      <div class="pane" data-s="0"><h3>Que souhaitez-vous ?</h3><p class="sub">Durée et prix indiqués à l'avance.</p><div class="opt" id="o-svc"></div></div>
      <div class="pane hide" data-s="1"><h3>%%PRO_Q%%</h3><p class="sub">Choisissez la personne, ou laissez-nous faire.</p><div class="opt" id="o-pro"></div></div>
      <div class="pane hide" data-s="2"><h3>Quand venez-vous ?</h3><p class="sub" id="dsub">Les jours de fermeture sont grisés.</p><div class="days" id="days"></div><div class="slots" id="slots"></div></div>
      <div class="pane hide" data-s="3"><h3>Vos coordonnées</h3><p class="sub">Pour vous envoyer la confirmation et le rappel.</p>
        <div class="fld"><input id="f-nom" placeholder="Prénom et nom" autocomplete="name" maxlength="60"><input id="f-tel" type="tel" inputmode="tel" placeholder="Mobile (06 ou 07)" autocomplete="tel" maxlength="20"><input id="f-mail" type="email" placeholder="E-mail (facultatif)" autocomplete="email" maxlength="80"></div>
        <div style="margin-top:12px">
          <label class="tog">Rappel par SMS la veille<span class="sw"><input type="checkbox" id="r-sms" checked><i></i></span></label>
          <label class="tog">Rappel par e-mail<span class="sw"><input type="checkbox" id="r-mail"><i></i></span></label>
        </div>
        <input class="hp" id="f-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <label class="chk"><input type="checkbox" id="f-ok"> J'accepte que %%NOM%% utilise ces informations uniquement pour gérer mon rendez-vous.</label>
      </div>
      <div class="pane hide" data-s="4"><h3>Paiement</h3><p class="sub">Choisissez comment vous réglez.</p>
        <div class="sum" id="sum"></div>
        <div class="pay opt" id="o-pay"></div>
        <div class="stripe"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 018 0v3"/></svg>Paiement sécurisé · carte, Apple Pay, Google Pay</div>
      </div>
      <div class="pane hide done" data-s="5" aria-live="polite">
        <div class="big"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg></div>
        <h3>C'est réservé !</h3>
        <div class="ref" id="ref"></div>
        <div class="sum" id="sum2" style="text-align:left"></div>
        <ul class="tl">
          <li><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg></span><span><b>Confirmation envoyée</b><small id="tl1"></small></span></li>
          <li><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 8a6 6 0 10-12 0c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.7 21a2 2 0 01-3.4 0"/></svg></span><span><b>Rappel programmé</b><small id="tl2"></small></span></li>
          <li><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 1015.5-6.2L21 8M21 3v5h-5"/></svg></span><span><b>Modifier ou annuler</b><small>Gratuit jusqu'à 24h avant, via le lien du SMS</small></span></li>
        </ul>
        <div style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center"><button class="btn btn-acc" id="ics" type="button">Ajouter à mon agenda</button><button class="btn btn-ghost" id="again" type="button">Nouvelle réservation</button></div>
        <p class="demo-note">Site exemple : aucun paiement ni SMS réel. Sur votre site, tout fonctionne pour de vrai.</p>
      </div>
      <div style="padding:0 20px 22px" id="ctrl">
        <div class="err" id="err" role="alert"></div>
        <div class="nav2"><button class="btn btn-ghost back hide" id="prev" type="button">←</button><button class="btn btn-acc" id="next" type="button">Continuer</button></div>
      </div>
    </div>
  </div>
</section>

<section id="cadeau">
  <div class="wrap">
    <div class="head rv-in"><span class="kick">À offrir</span><h2 class="d">%%GIFT_H2%%</h2><p>Achetée en ligne en 1 minute, envoyée par e-mail avec votre message. Valable 1 an sur toutes les prestations.</p></div>
    <div class="duo">
      <div class="panel rv-in">
        <div class="gift" id="giftcard">%%GIFTART%%<small>Carte cadeau · %%NOM%%</small><div><div class="amt" id="g-amt">50 €</div><div style="font-size:14px;opacity:.85;margin-top:6px" id="g-msg">Joyeux anniversaire !</div></div></div>
        <div class="amts" id="amts"></div>
        <div class="fld"><input id="g-for" placeholder="Message (ex : Joyeux anniversaire Léa !)" maxlength="60"></div>
        <button class="btn btn-acc" id="g-buy" type="button" style="width:100%;margin-top:12px">Offrir cette carte</button>
      </div>
      <div class="panel rv-in">
        <span class="kick">Fidélité</span>
        <h3 class="d" style="font-size:38px;margin:12px 0 8px">%%LOYAL_H%%</h3>
        <p class="muted" style="font-size:14.5px">Carte de fidélité digitale : un tampon à chaque passage, sans carte à perdre.</p>
        <div class="stamps">%%STAMPS%%</div>
        <p class="muted" style="font-size:13px">7 passages sur 10 : plus que 3 avant votre cadeau.</p>
      </div>
    </div>
  </div>
</section>

<section style="padding-top:10px">
  <div class="wrap">
    <div class="head rv-in"><span class="kick">Galerie</span><h2 class="d">%%GAL_H2%%</h2></div>
    <div class="gal">%%GALLERY%%</div>
    <p class="galnote">Sur votre site : vos propres photos, et votre fil Instagram mis à jour automatiquement.</p>
  </div>
</section>

<section style="padding-top:20px">
  <div class="wrap">
    <div class="head rv-in"><span class="kick">Avis clients</span><h2 class="d">%%REV_H2%%</h2><p>Exemples d'avis. Sur votre site : vos vrais avis Google, affichés automatiquement.</p></div>
    <div class="rev">%%REVIEWS%%</div>
  </div>
</section>

<section id="infos" style="padding-top:20px">
  <div class="wrap info">
    <div class="panel rv-in"><h3 class="d" style="font-size:34px;margin-bottom:12px">Horaires</h3><table class="h" id="hrs"></table></div>
    <div class="panel rv-in"><h3 class="d" style="font-size:34px;margin-bottom:12px">Nous trouver</h3>
      <div class="map">%%MAP%%</div>
      <p><b>%%NOM%%</b><br>%%ADRESSE%%</p>
      <div class="acts"><button class="btn btn-acc demo-tel" type="button">Appeler</button><button class="btn btn-ghost demo-tel" type="button" data-t="Sur votre site, ce bouton ouvre l'itinéraire vers votre commerce.">Itinéraire</button></div>
    </div>
  </div>
</section>

<section style="padding-top:10px">
  <div class="wrap">
    <div class="head rv-in"><span class="kick">Questions</span><h2 class="d">Bon à savoir</h2></div>
    %%FAQ%%
  </div>
</section>

<section class="final">
  %%FINALBG%%
  <div class="wrap" style="position:relative">
    <span class="kick">Ce site vous plaît ?</span>
    <h2 class="d">Le même, pour votre commerce.</h2>
    <p>Vos couleurs, vos prestations, vos photos. En ligne en 48 h, 350 € une seule fois, sans abonnement.</p>
    <a href="%%SITE_ILIAN%%#offre" class="btn btn-acc">Découvrir l'offre</a>
  </div>
</section>

<footer class="ft"><div class="wrap"><span>© %%NOM%% · site exemple, marque fictive</span><a href="%%SITE_ILIAN%%">Site réalisé par <b>Ilian Web Express</b></a></div></footer>

<div class="bar"><button class="btn btn-ghost demo-tel" type="button">Appeler</button><a href="#reserver" class="btn btn-acc">Réserver</a></div>
<div class="toast" id="toast" role="status"></div>

<script>
(function(){
var C=%%CFG%%;
var J=["Dim","Lun","Mar","Mer","Jeu","Ven","Sam"],JL=["Dimanche","Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi"],MO=["janv.","févr.","mars","avr.","mai","juin","juil.","août","sept.","oct.","nov.","déc."];
var $=function(s){return document.querySelector(s)},$$=function(s){return Array.prototype.slice.call(document.querySelectorAll(s))};
function el(t,c,h){var n=document.createElement(t);if(c)n.className=c;if(h!=null)n.innerHTML=h;return n}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
function hh(m){var h=Math.floor(m/60),n=m%60;return h+"h"+(n?("0"+n).slice(-2):"")}
function eur(v){return (Math.round(v*100)/100).toFixed(v%1?2:0).replace(".",",")+" €"}
var toastT;function toast(t){var x=$("#toast");x.textContent=t;x.classList.add("on");clearTimeout(toastT);toastT=setTimeout(function(){x.classList.remove("on")},2800)}
$$(".demo-tel").forEach(function(b){b.addEventListener("click",function(){toast(b.dataset.t||"Sur votre site, ce bouton appelle directement votre commerce.")})});

// horaires (index 0 = lundi)
var H=C.horaires;function hIdx(d){return (d.getDay()+6)%7}
var now=new Date(),ti=hIdx(now),mn=now.getHours()*60+now.getMinutes();
var tb=$("#hrs");["Lundi","Mardi","Mercredi","Jeudi","Vendredi","Samedi","Dimanche"].forEach(function(n,i){var tr=el("tr",i===ti?"now":"");tr.innerHTML="<td>"+n+"</td><td>"+(H[i]?hh(H[i][0])+" – "+hh(H[i][1]):"Fermé")+"</td>";tb.appendChild(tr)});
var st=$("#status"),stt=$("#status-t");
if(H[ti]&&mn>=H[ti][0]&&mn<H[ti][1]){st.classList.add("open");stt.textContent="Ouvert · jusqu'à "+hh(H[ti][1])+" · "+C.ville}
else{var k=ti,f=true;for(var t=0;t<8;t++){if(H[k]&&(!f||mn<H[k][0]))break;k=(k+1)%7;f=false}stt.textContent="Fermé · ouvre "+(k===ti?"aujourd'hui":k===(ti+1)%7?"demain":["lundi","mardi","mercredi","jeudi","vendredi","samedi","dimanche"][k])+" à "+hh(H[k][0])}

// prestations
var cats=[];C.services.forEach(function(s){if(cats.indexOf(s.c)<0)cats.push(s.c)});
var tabs=$("#tabs");["Tout"].concat(cats).forEach(function(c,i){var b=el("button","tab",esc(c));b.type="button";b.setAttribute("role","tab");b.setAttribute("aria-selected",i===0);b.onclick=function(){$$(".tab").forEach(function(x){x.setAttribute("aria-selected","false")});b.setAttribute("aria-selected","true");$$(".sv").forEach(function(s){s.classList.toggle("hide",!(c==="Tout"||s.dataset.c===c))})};tabs.appendChild(b)});
var arrow='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
C.services.forEach(function(s,i){var a=el("a","sv rv-in");a.href="#reserver";a.dataset.c=s.c;a.innerHTML='<div class="t"><h3>'+esc(s.n)+'</h3><p>'+esc(s.d)+'</p></div><div class="pr"><b>'+eur(s.p)+'</b><small>'+s.m+' min</small></div><span class="go">'+arrow+'</span>';a.addEventListener("click",function(){S.svc=i;go(1);renderSvc()});$("#svc").appendChild(a)});

// équipe
C.team.forEach(function(m,i){var d=el("article","mem rv-in");d.innerHTML='<div class="ph">'+C.teamArt[i%C.teamArt.length].replace(/%I%/g,esc(m.n.charAt(0)))+'</div><div class="in"><h3>'+esc(m.n)+'</h3><p>'+esc(m.r)+'</p></div>';$("#team").appendChild(d)});

// réservation
var S={step:0,svc:null,pro:null,day:null,slot:null,pay:null};
var panes=$$(".pane"),stepEls=$$("#steps span");
function opt(html,pressed,fn){var b=el("button","o",html);b.type="button";b.setAttribute("aria-pressed",pressed?"true":"false");b.onclick=fn;return b}
function renderSvc(){var w=$("#o-svc");w.innerHTML="";C.services.forEach(function(s,i){w.appendChild(opt('<span class="t"><b>'+esc(s.n)+'</b><small>'+s.m+' min · '+esc(s.c)+'</small></span><span class="p">'+eur(s.p)+'</span>',S.svc===i,function(){S.svc=i;renderSvc();setTimeout(function(){go(1)},180)}))})}
function renderPro(){var w=$("#o-pro");w.innerHTML="";var list=[{n:"Peu importe",r:"Le premier disponible",col:"#8a8a8a"}].concat(C.team);list.forEach(function(m,i){var v=i-1;w.appendChild(opt('<span class="av" style="background:'+(m.col||"var(--acc)")+'">'+(i?esc(m.n.charAt(0)):"★")+'</span><span class="t"><b>'+esc(m.n)+'</b><small>'+esc(m.r)+'</small></span>',S.pro===v,function(){S.pro=v;S.slot=null;renderPro();setTimeout(function(){go(2)},180)}))})}
function seed(a){var x=Math.sin(a)*10000;return x-Math.floor(x)}
function renderDays(){var w=$("#days");w.innerHTML="";var base=new Date();base.setHours(12,0,0,0);var firstOpen=null;
  for(var i=0;i<21;i++){(function(i){var d=new Date(base);d.setDate(base.getDate()+i);var hd=H[hIdx(d)],open=!!hd;if(i===0&&hd){var nm=new Date().getHours()*60+new Date().getMinutes();if(nm+60+C.services[S.svc].m>hd[1])open=false}var b=el("button","day",'<span>'+(i===0?"Auj.":J[d.getDay()])+'</span><b>'+d.getDate()+'</b><span>'+MO[d.getMonth()]+'</span>');b.type="button";b.disabled=!open;if(open&&firstOpen===null)firstOpen=i;b.setAttribute("aria-pressed",S.day===i?"true":"false");b.onclick=function(){S.day=i;S.slot=null;renderDays()};w.appendChild(b)})(i)}
  if(S.day===null){S.day=firstOpen;renderDays();return}renderSlots()}
function renderSlots(){var w=$("#slots");w.innerHTML="";var d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()+S.day);var h=H[hIdx(d)];if(!h)return;var dur=C.services[S.svc].m,nowM=new Date().getHours()*60+new Date().getMinutes(),cnt=0;
  for(var t=h[0];t+dur<=h[1];t+=30){(function(t){var taken=seed(t*7+S.day*31+(S.pro+2)*13)<.33;var past=S.day===0&&t<nowM+60;var b=el("button","slot",hh(t));b.type="button";b.disabled=taken||past;b.setAttribute("aria-pressed",S.slot===t?"true":"false");b.onclick=function(){S.slot=t;renderSlots()};w.appendChild(b);if(!taken&&!past)cnt++})(t)}
  $("#dsub").textContent=cnt?cnt+" créneaux libres ce jour-là. Les heures barrées sont déjà prises.":"Plus de créneau ce jour-là, choisissez un autre jour."}
function dateTxt(){var d=new Date();d.setDate(d.getDate()+S.day);return JL[d.getDay()]+" "+d.getDate()+" "+MO[d.getMonth()]+" à "+hh(S.slot)}
function proTxt(){return S.pro<0?"Premier disponible":C.team[S.pro].n}
function renderPay(){var s=C.services[S.svc],dep=Math.max(5,Math.round(s.p*C.acompte));
  $("#sum").innerHTML='<div><span>Prestation</span><b>'+esc(s.n)+'</b></div><div><span>'+esc(C.proLbl)+'</span><b>'+esc(proTxt())+'</b></div><div><span>Date</span><b>'+dateTxt()+'</b></div><div class="tot"><span>Total</span><b>'+eur(s.p)+'</b></div>';
  var w=$("#o-pay");w.innerHTML="";[["dep","Payer l'acompte maintenant","Le reste sur place · "+eur(s.p-dep)+" à régler",eur(dep)],["all","Payer la totalité","Rien à sortir le jour J",eur(s.p)],["place","Payer sur place","Carte ou espèces au salon",""]].forEach(function(o){w.appendChild(opt('<span class="t"><b>'+o[1]+'</b><small>'+o[2]+'</small></span><span class="p">'+o[3]+'</span>',S.pay===o[0],function(){S.pay=o[0];renderPay();upd()}))})}
function err(t){var x=$("#err");if(!t){x.classList.remove("on");return}x.textContent=t;x.classList.add("on")}
function upd(){var nb=$("#next");if(S.step===4){var s=C.services[S.svc],dep=Math.max(5,Math.round(s.p*C.acompte));nb.textContent=S.pay==="dep"?"Payer "+eur(dep)+" et confirmer":S.pay==="all"?"Payer "+eur(s.p)+" et confirmer":"Confirmer le rendez-vous"}else nb.textContent="Continuer"}
function go(n){err();S.step=n;panes.forEach(function(p){p.classList.toggle("hide",+p.dataset.s!==n)});stepEls.forEach(function(x,i){x.className=i<n?"done":i===n?"on":""});$("#ctrl").classList.toggle("hide",n===5);$("#prev").classList.toggle("hide",n===0||n===5);
  if(n===0)renderSvc();if(n===1)renderPro();if(n===2)renderDays();if(n===4)renderPay();upd();
  var r=$("#bk").getBoundingClientRect();if(r.top<0||r.top>window.innerHeight*.6)$("#bk").scrollIntoView({behavior:"smooth",block:"start"})}
$("#prev").onclick=function(){go(Math.max(0,S.step-1))};
$("#next").onclick=function(){
  if(S.step===0){if(S.svc===null)return err("Choisissez une prestation.");return go(1)}
  if(S.step===1){if(S.pro===null)return err("Choisissez une personne, ou « Peu importe ».");return go(2)}
  if(S.step===2){if(S.slot===null)return err("Choisissez un créneau.");return go(3)}
  if(S.step===3){if($("#f-hp").value)return;var nom=$("#f-nom").value.trim(),tel=$("#f-tel").value.replace(/[\s.\-]/g,""),mail=$("#f-mail").value.trim();
    if(nom.length<2)return err("Indiquez votre prénom et votre nom.");
    if(!/^(?:\+33|0033|0)[67]\d{8}$/.test(tel))return err("Indiquez un numéro de mobile valide (06 ou 07).");
    if($("#r-mail").checked&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail))return err("Indiquez votre e-mail pour recevoir le rappel par e-mail.");
    if(!$("#f-ok").checked)return err("Cochez la case d'accord pour continuer.");return go(4)}
  if(S.step===4){if(!S.pay)return err("Choisissez un mode de paiement.");var nb=$("#next");nb.disabled=true;nb.textContent="Paiement en cours…";setTimeout(function(){nb.disabled=false;finish()},S.pay==="place"?300:1300)}
};
function finish(){var s=C.services[S.svc],dep=Math.max(5,Math.round(s.p*C.acompte));
  $("#ref").textContent="N° "+C.code+"-"+Math.floor(100000+Math.random()*899999);
  var paid=S.pay==="dep"?eur(dep)+" payés · "+eur(s.p-dep)+" sur place":S.pay==="all"?eur(s.p)+" payés":"À régler sur place";
  $("#sum2").innerHTML='<div><span>Prestation</span><b>'+esc(s.n)+'</b></div><div><span>Avec</span><b>'+esc(proTxt())+'</b></div><div><span>Le</span><b>'+dateTxt()+'</b></div><div><span>Paiement</span><b>'+paid+'</b></div>';
  var tel=$("#f-tel").value.trim(),mail=$("#f-mail").value.trim();
  $("#tl1").textContent="Par SMS au "+tel+(mail?" et par e-mail":"");
  var ch=[];if($("#r-sms").checked)ch.push("SMS");if($("#r-mail").checked)ch.push("e-mail");$("#tl2").textContent=(ch.length?ch.join(" + "):"Aucun")+" · la veille à 18h";
  go(5)}
$("#again").onclick=function(){S={step:0,svc:null,pro:null,day:null,slot:null,pay:null};go(0)};
$("#ics").onclick=function(){var s=C.services[S.svc],d=new Date();d.setDate(d.getDate()+S.day);d.setHours(Math.floor(S.slot/60),S.slot%60,0,0);var e2=new Date(d.getTime()+s.m*60000);
  function f(x){return x.getFullYear()+("0"+(x.getMonth()+1)).slice(-2)+("0"+x.getDate()).slice(-2)+"T"+("0"+x.getHours()).slice(-2)+("0"+x.getMinutes()).slice(-2)+"00"}
  var ics=["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//Ilian Web Express//Demo//FR","BEGIN:VEVENT","UID:"+Date.now()+"@demo","DTSTAMP:"+f(new Date()),"DTSTART:"+f(d),"DTEND:"+f(e2),"SUMMARY:"+s.n+" – "+C.nom,"LOCATION:"+C.adresse,"BEGIN:VALARM","TRIGGER:-PT2H","ACTION:DISPLAY","DESCRIPTION:Rappel","END:VALARM","END:VEVENT","END:VCALENDAR"].join("\r\n");
  var a=document.createElement("a");a.href=URL.createObjectURL(new Blob([ics],{type:"text/calendar"}));a.download="rendez-vous.ics";document.body.appendChild(a);a.click();a.remove()};
go(0);if(location.hash!=="#reserver")window.scrollTo(0,0);

// carte cadeau
var GA=[30,50,80,120],ga=50;GA.forEach(function(v){var b=el("button","",v+" €");b.type="button";b.setAttribute("aria-pressed",v===ga?"true":"false");b.onclick=function(){ga=v;$("#g-amt").textContent=v+" €";$$("#amts button").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")})};$("#amts").appendChild(b)});
$("#g-for").addEventListener("input",function(){$("#g-msg").textContent=this.value||"Joyeux anniversaire !"});
$("#g-buy").onclick=function(){toast("Démo : la carte de "+ga+" € serait payée puis envoyée par e-mail.")};

// apparition
var io="IntersectionObserver" in window?new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add("vu");io.unobserve(x.target)}})},{threshold:.1}):null;
$$(".rv-in").forEach(function(r){io?io.observe(r):r.classList.add("vu")});
})();
</script>
</body>
</html>
"""

CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg>'

def stamps():
    s = []
    for i in range(10):
        if i < 7: s.append(f'<span class="stamp on">{CHECK}</span>')
        elif i == 9: s.append('<span class="stamp gift10">Offert</span>')
        else: s.append(f'<span class="stamp">{i+1}</span>')
    return "".join(s)

def build(c):
    t = TEMPLATE
    cfg = dict(nom=c["nom"], ville=c["ville"], adresse=c["adresse"], horaires=c["horaires"], services=c["services"],
               team=c["team"], teamArt=c["team_art"], acompte=c["acompte"], code=c["code"], proLbl=c["pro_lbl"])
    rep = {
        "NOM": e(c["nom"]), "METIER": e(c["metier"]), "DESC": e(c["desc"]), "VILLE": e(c["ville"]),
        "ADRESSE": e(c["adresse"]), "H1": c["h1"], "LEAD": e(c["lead"]),
        "PROOFS": "".join(f"<div><b>{a}</b>{b}</div>" for a, b in c["proofs"]),
        "MARQ": "".join(f"<span>{e(m)}</span>" for m in c["marq"]),
        "SVC_KICK": e(c["svc_kick"]), "SVC_H2": c["svc_h2"], "SVC_P": e(c["svc_p"]),
        "EQUIPE_LBL": e(c["equipe_lbl"]), "TEAM_H2": c["team_h2"], "BOOK_H2": c["book_h2"],
        "PRO_STEP": e(c["pro_step"]), "PRO_Q": e(c["pro_q"]), "GIFT_H2": c["gift_h2"], "LOYAL_H": c["loyal_h"],
        "GAL_H2": c["gal_h2"], "REV_H2": c["rev_h2"],
        "GALLERY": "".join(f"<figure>{svg}<figcaption>{e(cap)}</figcaption></figure>" for svg, cap in c["gallery"]),
        "REVIEWS": "".join(f'<figure class="rv rv-in"><span class="st">★★★★★</span><p>« {e(q)} »</p><footer>{e(w)} · avis d\'exemple</footer></figure>' for q, w in c["reviews"]),
        "FAQ": "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in c["faq"]),
        "STAMPS": stamps(), "FLOAT1": e(c["float1"]),
        "HEROBG": c.get("hero_bg", ""), "HEROART": c["hero_art"], "GIFTART": c["gift_art"], "MAP": c["map"],
        "FINALBG": c.get("final_bg", ""), "LOGOSVG": c["logo_svg"], "FAVICON": c["favicon"],
        "FONTFACES": font_faces(c["fonts"]), "EXTRACSS": c.get("extra_css", ""),
        "BG": c["bg"], "BG2": c["bg2"], "SURFACE": c["surface"], "INK": c["ink"], "MUTED": c["muted"], "LINE": c["line"],
        "ACC": c["acc"], "ACC2": c["acc2"], "ONACC": c["on_acc"], "DISPLAY": c["display"], "SANS": c["sans"],
        "RADIUS": c["radius"], "DW": c["dw"], "DLS": c["dls"], "DTT": c["dtt"],
        "SITE_ILIAN": SITE_ILIAN, "CFG": json.dumps(cfg, ensure_ascii=False),
    }
    for k, v in rep.items():
        t = t.replace("%%" + k + "%%", str(v))
    assert "%%" not in t, [x for x in t.split("%%")[1::2]][:5]
    d = ROOT / c["slug"]; d.mkdir(exist_ok=True)
    (d / "index.html").write_text(t, encoding="utf-8")
    print("✔", c["slug"], len(t)//1024, "Ko")

if __name__ == "__main__":
    import runpy
    for c in runpy.run_path(str(ROOT / "_outils" / "vitrine_data.py"))["SITES"]:
        build(c)
