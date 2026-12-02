# Données des 3 sites exemples (marques fictives). Illustrations 100 % SVG.

def grain(id_):
    return (f'<filter id="{id_}"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/>'
            f'<feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .09 0"/></filter>')

def avatar(bg1, bg2, skin, hair, shirt, style):
    # portrait stylisé ; %I% = initiale
    hair_svg = {
        "court": f'<path d="M70 92c0-34 22-50 50-50s50 16 50 50c-6-14-20-22-50-22s-44 8-50 22z" fill="{hair}"/>',
        "long": f'<path d="M64 112c-6-50 18-72 56-72s62 22 56 72c-2 40 8 62 14 78H50c6-16 16-38 14-78z" fill="{hair}"/>',
        "chignon": f'<circle cx="120" cy="34" r="20" fill="{hair}"/><path d="M70 96c0-36 22-54 50-54s50 18 50 54c-8-18-24-26-50-26s-42 8-50 26z" fill="{hair}"/>',
        "barbe": f'<path d="M72 88c0-32 20-46 48-46s48 14 48 46c-6-12-20-18-48-18s-42 6-48 18z" fill="{hair}"/><path d="M84 112c4 30 18 42 36 42s32-12 36-42c-8 10-20 14-36 14s-28-4-36-14z" fill="{hair}"/>',
    }[style]
    return (f'<svg viewBox="0 0 240 240" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="a{style}{bg1[1:]}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{bg1}"/><stop offset="1" stop-color="{bg2}"/></linearGradient></defs>'
            f'<rect width="240" height="240" fill="url(#a{style}{bg1[1:]})"/>'
            f'<circle cx="196" cy="44" r="54" fill="#fff" opacity=".08"/>'
            + (hair_svg if style == "long" else "") +
            f'<path d="M40 240c4-48 38-74 80-74s76 26 80 74z" fill="{shirt}"/>'
            f'<rect x="106" y="138" width="28" height="34" rx="12" fill="{skin}"/>'
            f'<ellipse cx="120" cy="104" rx="44" ry="50" fill="{skin}"/>'
            + ("" if style == "long" else hair_svg) +
            f'<text x="120" y="226" text-anchor="middle" font-family="Georgia,serif" font-size="22" font-style="italic" fill="#fff" opacity=".85">%I%</text></svg>')

def mapsvg(bg, road, accent, ink):
    return (f'<svg viewBox="0 0 400 190" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="400" height="190" fill="{bg}"/>'
            f'<g stroke="{road}" stroke-linecap="round"><path d="M-10 132L410 58" stroke-width="20"/><path d="M120 -10L182 200" stroke-width="13"/>'
            f'<path d="M260 -10L300 200" stroke-width="9"/><path d="M-10 40L180 74" stroke-width="7"/><path d="M200 120L410 160" stroke-width="7"/></g>'
            f'<rect x="300" y="96" width="64" height="40" rx="8" fill="{road}" opacity=".7"/>'
            f'<g transform="translate(200 96)"><circle r="26" fill="{accent}" opacity=".18"/><path d="M0 14s-16-14-16-26a16 16 0 0132 0C16 0 0 14 0 14z" fill="{accent}"/><circle cy="-12" r="5.5" fill="{ink}"/></g></svg>')

def art_tiles(pal, kind):
    """Galerie : 5 compositions abstraites assorties à la palette."""
    a, b, c, d = pal
    tiles = []
    tiles.append(f'<svg viewBox="0 0 300 600" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g1{kind}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs><rect width="300" height="600" fill="url(#g1{kind})"/><path d="M40 600V250a110 110 0 01220 0v350" fill="{c}" opacity=".9"/><circle cx="150" cy="250" r="62" fill="{d}" opacity=".85"/><path d="M0 470c60-40 120 40 180 0s90-40 120-20" stroke="{d}" stroke-width="3" fill="none" opacity=".6"/></svg>')
    tiles.append(f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><rect width="300" height="400" fill="{c}"/>' + "".join(f'<circle cx="{60+ (i%3)*90}" cy="{70+(i//3)*90}" r="{26+(i%2)*8}" fill="{[a,b,d][i%3]}" opacity=".9"/>' for i in range(12)) + '</svg>')
    tiles.append(f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><rect width="300" height="400" fill="{b}"/>' + "".join(f'<path d="M-20 {40+i*34}c80-30 160 30 340 0" stroke="{[d,a][i%2]}" stroke-width="10" fill="none" opacity=".75"/>' for i in range(12)) + '</svg>')
    tiles.append(f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><rect width="300" height="400" fill="{a}"/><rect x="60" y="60" width="180" height="280" rx="90" fill="{d}"/><rect x="95" y="100" width="110" height="200" rx="55" fill="{c}"/><circle cx="150" cy="200" r="26" fill="{b}"/></svg>')
    tiles.append(f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><rect width="300" height="400" fill="{d}"/><g transform="rotate(-20 150 200)">' + "".join(f'<rect x="{-100+i*44}" y="-100" width="22" height="600" fill="{[a,c][i%2]}" opacity=".85"/>' for i in range(12)) + f'</g><circle cx="150" cy="200" r="74" fill="{b}"/></svg>')
    return tiles

def gift(id_, c1, c2, c3):
    return (f'<svg class="bgart" viewBox="0 0 320 200" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="{id_}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect width="320" height="200" fill="url(#{id_})"/><circle cx="270" cy="30" r="90" fill="{c3}" opacity=".35"/><circle cx="40" cy="210" r="80" fill="{c3}" opacity=".25"/>'
            f'<path d="M0 150c80-40 160 30 320-20" stroke="#fff" stroke-width="1.2" fill="none" opacity=".35"/></svg>')

# ───────────────────────── 1. BARBIER ─────────────────────────
F_BARBER = [("Anton", "anton-latin-400-normal.woff2", 400, "normal"),
            ("DM Sans", "dm-sans-latin-400-normal.woff2", 400, "normal"),
            ("DM Sans", "dm-sans-latin-500-normal.woff2", 500, "normal"),
            ("DM Sans", "dm-sans-latin-700-normal.woff2", 700, "normal")]
GOLD, INK_B = "#c9a063", "#121212"
BARBER_HERO = f'''<svg viewBox="0 0 400 500" xmlns="http://www.w3.org/2000/svg"><defs>
<linearGradient id="bh1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2622"/><stop offset="1" stop-color="#151413"/></linearGradient>
<linearGradient id="bh2" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e7c88f"/><stop offset=".5" stop-color="#c9a063"/><stop offset="1" stop-color="#8a6a38"/></linearGradient>
<clipPath id="bhc"><path d="M30 500V200a170 170 0 01340 0v300z"/></clipPath>{grain("bgr")}</defs>
<path d="M30 500V200a170 170 0 01340 0v300z" fill="url(#bh1)"/>
<g clip-path="url(#bhc)">
 <circle cx="200" cy="210" r="150" fill="#c9a063" opacity=".10"/>
 <g transform="translate(200 60)"><rect x="-26" y="0" width="52" height="300" rx="26" fill="#f1ece3"/>
  <clipPath id="pole"><rect x="-26" y="0" width="52" height="300" rx="26"/></clipPath>
  <g clip-path="url(#pole)">{"".join(f'<rect x="-60" y="{-60+i*40}" width="120" height="16" fill="{["#9e2b25","#22365c"][i%2]}" transform="rotate(-30 0 {i*40})"/>' for i in range(12))}</g>
  <rect x="-34" y="-14" width="68" height="20" rx="8" fill="url(#bh2)"/><rect x="-34" y="294" width="68" height="20" rx="8" fill="url(#bh2)"/></g>
 <g transform="translate(92 330) rotate(-35)" fill="none" stroke="url(#bh2)" stroke-width="7" stroke-linecap="round"><circle cx="0" cy="0" r="20"/><circle cx="0" cy="56" r="20"/><path d="M14 12L110 40M14 44L110 16"/></g>
 <g transform="translate(300 370) rotate(28)"><rect x="-10" y="-80" width="20" height="90" rx="6" fill="#2d2a27" stroke="url(#bh2)" stroke-width="3"/><path d="M-10 10h40l-6 70h-34z" fill="url(#bh2)"/></g>
 <rect width="400" height="500" filter="url(#bgr)"/>
</g>
<path d="M30 500V200a170 170 0 01340 0v300" fill="none" stroke="#c9a063" stroke-width="1.5" opacity=".6"/>
</svg>'''
BARBER = dict(
    slug="exemple-barbier", nom="Atelier Ferro", metier="Barbier · Coiffeur homme", code="FER",
    desc="Atelier Ferro, barbier : coupes, dégradés, rasage à l'ancienne. Réservation en ligne 24h/24.",
    ville="Votre ville", adresse="12 rue de la République, 95000 Votre Ville",
    h1="La coupe<br>nette.<br><em>Sans attendre.</em>",
    lead="Dégradés précis, barbe taillée au rasoir et serviette chaude. Réservez votre fauteuil en 30 secondes, on s'occupe du reste.",
    proofs=[("4,9★", "312 avis"), ("7j/7", "jusqu'à 20h"), ("0 attente", "sur RDV")],
    marq=["Dégradé américain", "Rasage à l'ancienne", "Taille de barbe", "Serviette chaude", "Coupe enfant", "Soin du visage"],
    svc_kick="La carte", svc_h2="Prestations & tarifs", svc_p="Prix fixes, affichés à l'avance. Pas de surprise au moment de payer.",
    services=[
        dict(c="Coupes", n="Coupe homme", d="Ciseaux ou tondeuse, shampoing et coiffage", p=22, m=30),
        dict(c="Coupes", n="Dégradé américain", d="Dégradé à blanc, contours au rasoir", p=25, m=30),
        dict(c="Coupes", n="Coupe enfant (-12 ans)", d="Patience garantie", p=15, m=30),
        dict(c="Barbe", n="Taille de barbe", d="Traçage, rasoir, huile à barbe", p=15, m=30),
        dict(c="Barbe", n="Rasage à l'ancienne", d="Serviette chaude, coupe-chou, baume", p=25, m=30),
        dict(c="Formules", n="Coupe + barbe", d="La formule complète, serviette chaude incluse", p=35, m=60),
        dict(c="Formules", n="Le Grand Ferro", d="Coupe, barbe, soin visage et massage crânien", p=55, m=90),
    ],
    equipe_lbl="L'équipe", team_h2="Trois fauteuils, trois styles", pro_step="Barbier", pro_q="Avec quel barbier ?", pro_lbl="Barbier",
    team=[dict(n="Karim", r="Dégradés & tracés · 12 ans de métier", col="#8a6a38"),
          dict(n="Lucas", r="Coupes ciseaux & styles classiques", col="#5b4a3a"),
          dict(n="Yanis", r="Barbe & rasage à l'ancienne", col="#3d3a36")],
    team_art=[avatar("#2b2622", "#4a3c2c", "#c99a77", "#1c1714", "#151413", "barbe"),
              avatar("#1d2430", "#3b4a5e", "#e0b896", "#4a3426", "#c9a063", "court"),
              avatar("#2e2420", "#5a3f2c", "#a77455", "#120e0c", "#f1ece3", "barbe")],
    book_h2="Votre fauteuil vous attend", acompte=0.3, float1="Coupe + barbe · 18h30",
    gift_h2="Le cadeau qui fait toujours plaisir", loyal_h="La 10e coupe est offerte",
    gal_h2="Le salon en images", rev_h2="Ils ne vont plus ailleurs",
    gallery=list(zip(art_tiles(("#2a2622", "#121212", "#c9a063", "#f1ece3"), "b"), ["Le salon", "Nos produits", "Dégradés", "Rasage", "Ambiance"])),
    reviews=[("Le dégradé le plus propre que j'aie eu. Réservé en 20 secondes depuis mon téléphone.", "Mehdi"),
             ("Rasage à l'ancienne incroyable, serviette chaude, aucune attente. Je recommande.", "Thomas"),
             ("Mon fils adore y aller. Le rappel SMS la veille, c'est parfait pour moi.", "Sabrina")],
    faq=[("Faut-il prendre rendez-vous ?", "C'est conseillé : en réservant en ligne, vous passez à l'heure, sans attendre. Les créneaux libres s'affichent en temps réel."),
         ("Puis-je annuler ou décaler ?", "Oui, gratuitement jusqu'à 24h avant, en un clic depuis le SMS de confirmation."),
         ("Comment fonctionne l'acompte ?", "Vous pouvez régler une partie en ligne pour bloquer votre créneau. Il est déduit du prix sur place."),
         ("Acceptez-vous la carte ?", "Oui : carte, Apple Pay, Google Pay et espèces.")],
    horaires=[[600, 1200]] * 6 + [[600, 960]],
    bg=INK_B, bg2="#18171a", surface="#1c1b1e", ink="#f1ece3", muted="#a39d93", line="#2e2c2b",
    acc=GOLD, acc2="#e7c88f", on_acc=INK_B, display="'Anton',Impact,sans-serif", sans="'DM Sans',system-ui,sans-serif",
    radius="14px", dw="400", dls=".01em", dtt="uppercase",
    hero_art=BARBER_HERO, gift_art=gift("gb", "#2a2622", "#8a6a38", "#e7c88f"),
    map=mapsvg("#1a191b", "#2c2a29", GOLD, INK_B),
    logo_svg='<svg width="34" height="34" viewBox="0 0 34 34"><rect width="34" height="34" rx="9" fill="#c9a063"/><path d="M11 9h12M11 9v16M11 17h9" stroke="#121212" stroke-width="3.4" stroke-linecap="square"/></svg>',
    favicon="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'%3E%3Crect width='34' height='34' rx='9' fill='%23c9a063'/%3E%3Cpath d='M11 9h12M11 9v16M11 17h9' stroke='%23121212' stroke-width='3.4'/%3E%3C/svg%3E",
    fonts=F_BARBER,
    hero_bg='<div style="position:absolute;inset:0;z-index:-1;background:radial-gradient(60% 50% at 80% 30%,rgba(201,160,99,.16),transparent 70%)"></div>',
    final_bg='<div style="position:absolute;inset:0;background:radial-gradient(50% 60% at 50% 0%,rgba(18,18,18,.12),transparent)"></div>',
    extra_css=".rv p{font:500 17px/1.5 var(--sans);text-transform:none;letter-spacing:0}.final{background:#c9a063;color:#121212}.final .kick{color:#121212;opacity:.7}.final .btn-acc{background:#121212;color:#f1ece3;box-shadow:none}",
)

# ───────────────────────── 2. COIFFURE FEMME ─────────────────────────
F_COIF = [("Cormorant Garamond", "cormorant-garamond-latin-500-normal.woff2", 500, "normal"),
          ("Cormorant Garamond", "cormorant-garamond-latin-600-normal.woff2", 600, "normal"),
          ("Cormorant Garamond", "cormorant-garamond-latin-500-italic.woff2", 500, "italic"),
          ("Manrope", "manrope-latin-400-normal.woff2", 400, "normal"),
          ("Manrope", "manrope-latin-600-normal.woff2", 600, "normal"),
          ("Manrope", "manrope-latin-700-normal.woff2", 700, "normal")]
TERRA = "#b8613f"
COIF_HERO = f'''<svg viewBox="0 0 400 500" xmlns="http://www.w3.org/2000/svg"><defs>
<linearGradient id="ch1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1d9c6"/><stop offset="1" stop-color="#e2b79b"/></linearGradient>
<clipPath id="chc"><path d="M40 490V210a160 160 0 01320 0v280z"/></clipPath>{grain("cgr")}</defs>
<path d="M40 490V210a160 160 0 01320 0v280z" fill="url(#ch1)"/>
<g clip-path="url(#chc)">
 <circle cx="280" cy="150" r="70" fill="#f8ebdd"/>
 <path d="M40 420c60-30 110-10 160 10s130 20 160-10v80H40z" fill="#9fae8f" opacity=".55"/>
 <g transform="translate(205 150)">
  <path d="M-58 70c-30-80 10-140 70-140s96 60 72 140c-10 40 4 90 30 140H-90c24-46 42-96 32-140z" fill="#6b3a2a"/>
  <ellipse cx="6" cy="30" rx="44" ry="54" fill="#e9c2a6"/>
  <path d="M-40 10c10-50 40-66 76-60 30 6 50 34 44 70-14-34-46-50-82-40-14 4-28 14-38 30z" fill="#6b3a2a"/>
  <path d="M-30 150c18 20 50 26 76 0v40h-76z" fill="#e9c2a6"/>
  <path d="M-110 300c10-70 60-110 116-110s110 40 116 110z" fill="#b8613f"/>
  <path d="M60 40c40 40 60 110 40 190" stroke="#8a4a33" stroke-width="3" fill="none" opacity=".6"/>
  <path d="M-64 60c-30 50-30 120-6 170" stroke="#8a4a33" stroke-width="3" fill="none" opacity=".6"/>
 </g>
 <g stroke="#7c8a6c" stroke-width="2.2" fill="none" stroke-linecap="round"><path d="M70 470c10-60 30-100 60-130"/>{"".join(f'<path d="M{78+i*9} {450-i*22}c-14-8-20-20-18-32M{82+i*9} {446-i*22}c14-4 24-14 26-28"/>' for i in range(5))}</g>
 <rect width="400" height="500" filter="url(#cgr)"/>
</g>
<path d="M40 490V210a160 160 0 01320 0v280" fill="none" stroke="#b8613f" stroke-width="1.2" opacity=".5"/>
<path d="M22 490V206a178 178 0 01356 0v284" fill="none" stroke="#2a211c" stroke-width=".8" opacity=".25"/>
</svg>'''
COIF = dict(
    slug="exemple-coiffure", nom="Maison Céleste", metier="Coiffure · Couleur · Mariage", code="CEL",
    desc="Maison Céleste, salon de coiffure : coupes, balayages, soins et chignons de mariée. Réservation en ligne.",
    ville="Votre ville", adresse="8 place du Marché, 95000 Votre Ville",
    h1="Des cheveux<br>qui vous<br><em>ressemblent.</em>",
    lead="Coupe sur-mesure, balayage lumineux, soins profonds. Un salon où l'on prend le temps de vous écouter, et où l'on réserve en un geste.",
    proofs=[("4,9★", "248 avis"), ("Balayage", "notre signature"), ("Mariées", "essai offert")],
    marq=["Balayage", "Coupe femme", "Soin kératine", "Chignon de mariée", "Couleur végétale", "Brushing"],
    svc_kick="La carte", svc_h2="Prestations <em>& tarifs</em>", svc_p="Tarifs pour cheveux mi-longs. Le prix exact est confirmé avant le rendez-vous.",
    services=[
        dict(c="Coupes", n="Coupe + brushing", d="Diagnostic, shampoing soin, coupe et coiffage", p=48, m=60),
        dict(c="Coupes", n="Brushing", d="Lisse, wavy ou volume", p=30, m=45),
        dict(c="Couleur", n="Couleur racines", d="Couleur sans ammoniaque + brushing", p=62, m=90),
        dict(c="Couleur", n="Balayage signature", d="Balayage à main levée, patine, brushing", p=120, m=150),
        dict(c="Soins", n="Soin kératine", d="Lissage et brillance, 3 à 4 mois", p=150, m=150),
        dict(c="Soins", n="Rituel soin profond", d="Bain, masque, massage crânien", p=35, m=30),
        dict(c="Mariage", n="Essai coiffure de mariée", d="Essai + photos, déduit du jour J", p=80, m=90),
    ],
    equipe_lbl="L'équipe", team_h2="Celles qui <em>vous coiffent</em>", pro_step="Coiffeuse", pro_q="Avec qui ?", pro_lbl="Coiffeuse",
    team=[dict(n="Céleste", r="Fondatrice · balayages & couleur", col="#b8613f"),
          dict(n="Inès", r="Coupes & coiffures de mariée", col="#7c8a6c"),
          dict(n="Manon", r="Soins & lissages", col="#a5826b")],
    team_art=[avatar("#f1d9c6", "#e2b79b", "#e9c2a6", "#6b3a2a", "#b8613f", "long"),
              avatar("#dfe3d3", "#a9b597", "#c99a77", "#2a1b14", "#f8ebdd", "chignon"),
              avatar("#efe2d3", "#d6bea6", "#f0cfb5", "#b37a45", "#7c8a6c", "long")],
    book_h2="Prenez soin <em>de vous</em>", acompte=0.2, float1="Balayage · samedi 10h",
    gift_h2="Offrez un <em>moment</em>", loyal_h="Votre 10e brushing <em>offert</em>",
    gal_h2="L'atelier", rev_h2="Elles en <em>parlent</em>",
    gallery=list(zip(art_tiles(("#f1d9c6", "#e2b79b", "#b8613f", "#f8ebdd"), "c"), ["Le salon", "Couleurs", "Balayage", "Mariées", "Soins"])),
    reviews=[("Enfin un balayage naturel, exactement ce que je voulais. Et réserver le soir à 23h, c'est le luxe.", "Camille"),
             ("Mon chignon de mariée a tenu toute la nuit. L'essai m'a complètement rassurée.", "Laura"),
             ("Accueil adorable, conseils sincères. Le rappel la veille m'a sauvé la mise !", "Nadia")],
    faq=[("Puis-je réserver pour une couleur sans diagnostic ?", "Oui : si votre cheveu nécessite un ajustement, nous vous appelons avant le rendez-vous pour confirmer le prix."),
         ("Proposez-vous un forfait mariée ?", "Oui : essai, coiffure du jour J et coiffure des proches. Réservez l'essai en ligne, on construit le reste ensemble."),
         ("Puis-je annuler ?", "Gratuitement jusqu'à 24h avant, en un clic depuis le SMS de confirmation."),
         ("Quels produits utilisez-vous ?", "Des colorations sans ammoniaque et des soins professionnels, que nous pouvons aussi vous conseiller pour la maison.")],
    horaires=[None, [570, 1140], [570, 1140], [570, 1200], [570, 1200], [540, 1080], None],
    bg="#f6f1ea", bg2="#efe6da", surface="#fffdf9", ink="#2a211c", muted="#7c6d61", line="#e4d8c8",
    acc=TERRA, acc2="#e8b49a", on_acc="#fff", display="'Cormorant Garamond',Georgia,serif", sans="'Manrope',system-ui,sans-serif",
    radius="20px", dw="500", dls="-.01em", dtt="none",
    hero_art=COIF_HERO, gift_art=gift("gc", "#b8613f", "#6b3a2a", "#f1d9c6"),
    map=mapsvg("#efe6da", "#fffdf9", TERRA, "#2a211c"),
    logo_svg='<svg width="34" height="34" viewBox="0 0 34 34"><circle cx="17" cy="17" r="16" fill="none" stroke="#b8613f" stroke-width="1.5"/><path d="M17 6a11 11 0 100 22 8 8 0 010-22z" fill="#b8613f"/></svg>',
    favicon="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'%3E%3Cpath d='M17 2a15 15 0 100 30 11 11 0 010-30z' fill='%23b8613f'/%3E%3C/svg%3E",
    fonts=F_COIF,
    hero_bg='<div style="position:absolute;inset:0;z-index:-1;background:radial-gradient(55% 50% at 85% 25%,rgba(232,180,154,.35),transparent 70%)"></div>',
    extra_css=".hero h1 em,.head h2 em,.panel h3 em{font-style:italic;color:var(--acc)}.hero h1{font-size:clamp(56px,13vw,116px)}.final{background:#2a211c;color:#f6f1ea}",
)

# ───────────────────────── 3. ONGLES & REGARD ─────────────────────────
F_NAIL = [("Instrument Serif", "instrument-serif-latin-400-normal.woff2", 400, "normal"),
          ("Instrument Serif", "instrument-serif-latin-400-italic.woff2", 400, "italic"),
          ("DM Sans", "dm-sans-latin-400-normal.woff2", 400, "normal"),
          ("DM Sans", "dm-sans-latin-500-normal.woff2", 500, "normal"),
          ("DM Sans", "dm-sans-latin-700-normal.woff2", 700, "normal")]
ROSE = "#c2557a"
NAIL_HERO = f'''<svg viewBox="0 0 400 500" xmlns="http://www.w3.org/2000/svg"><defs>
<radialGradient id="p1" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="#f6dfe4"/><stop offset="1" stop-color="#d8aab8"/></radialGradient>
<radialGradient id="p2" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff6f8"/><stop offset=".5" stop-color="#e9c9d3"/><stop offset="1" stop-color="#b98597"/></radialGradient>
<linearGradient id="nb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e07b9c"/><stop offset="1" stop-color="#a73d63"/></linearGradient>
<linearGradient id="bg3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7e3e2"/><stop offset="1" stop-color="#ecc8cc"/></linearGradient>{grain("ngr")}</defs>
<rect x="20" y="10" width="360" height="480" rx="180" fill="url(#bg3)"/>
<circle cx="120" cy="140" r="64" fill="url(#p1)"/><circle cx="300" cy="110" r="34" fill="url(#p2)"/><circle cx="320" cy="300" r="22" fill="url(#p1)"/><circle cx="70" cy="300" r="16" fill="url(#p2)"/>
<g transform="translate(205 250)">
 <rect x="-34" y="-14" width="68" height="120" rx="18" fill="url(#nb)"/>
 <rect x="-22" y="-12" width="10" height="110" rx="5" fill="#fff" opacity=".25"/>
 <rect x="-16" y="-96" width="32" height="84" rx="8" fill="#2c1d24"/>
 <rect x="-22" y="-20" width="44" height="12" rx="4" fill="#d9b06c"/>
</g>
<g transform="translate(120 420) rotate(-8)">
 <path d="M-60 40c-4-40 6-70 26-72 16-2 20 18 20 18s2-40 22-40 22 30 22 30 6-26 24-22 18 34 12 56c-6 24-40 40-70 40s-52-6-56-10z" fill="#f2cdb6"/>
 {"".join(f'<rect x="{x}" y="{y}" width="14" height="20" rx="7" fill="#c2557a"/>' for x,y in [(-45,-24),(-14,-44),(14,-30),(40,-10)])}
</g>
<path d="M260 400c20-30 70-30 90 0" stroke="#c2557a" stroke-width="1.5" fill="none" opacity=".5"/>
<rect x="20" y="10" width="360" height="480" rx="180" filter="url(#ngr)"/>
</svg>'''
NAIL = dict(
    slug="exemple-institut", nom="Studio Nacre", metier="Ongles · Cils · Sourcils", code="NAC",
    desc="Studio Nacre : manucure, semi-permanent, gel, rehaussement de cils et sourcils. Réservation en ligne.",
    ville="Votre ville", adresse="27 avenue de la Gare, 95000 Votre Ville",
    h1="Des mains<br>qui <em>brillent.</em><br>Un regard qui ose.",
    lead="Semi-permanent qui tient trois semaines, gel, nail art et rehaussement de cils. Réservez votre pause beauté en quelques secondes.",
    proofs=[("5,0★", "186 avis"), ("3 sem.", "de tenue"), ("100 %", "hygiène stérilisée")],
    marq=["Semi-permanent", "Pose gel", "Nail art", "Rehaussement de cils", "Brow lift", "Beauté des pieds"],
    svc_kick="La carte", svc_h2="Prestations <em>& tarifs</em>", svc_p="Tous nos outils sont stérilisés. Dépose offerte si la pose a été faite chez nous.",
    services=[
        dict(c="Mains", n="Manucure russe", d="Cuticules soignées au millimètre", p=35, m=45),
        dict(c="Mains", n="Semi-permanent mains", d="Préparation + vernis semi-permanent", p=38, m=60),
        dict(c="Mains", n="Pose gel ou capsules", d="Rallongement, forme au choix", p=55, m=90),
        dict(c="Mains", n="Nail art (par ongle)", d="Dessin, strass, french couleur", p=3, m=15),
        dict(c="Pieds", n="Beauté des pieds + semi", d="Soin, gommage, semi-permanent", p=45, m=60),
        dict(c="Regard", n="Rehaussement de cils + teinture", d="Effet mascara 6 à 8 semaines", p=59, m=60),
        dict(c="Regard", n="Brow lift + teinture", d="Sourcils disciplinés et denses", p=49, m=45),
    ],
    equipe_lbl="L'équipe", team_h2="Des mains <em>expertes</em>", pro_step="Experte", pro_q="Avec quelle experte ?", pro_lbl="Experte",
    team=[dict(n="Sarah", r="Fondatrice · manucure russe & gel", col="#c2557a"),
          dict(n="Lina", r="Nail art & semi-permanent", col="#b98597"),
          dict(n="Jade", r="Cils & sourcils", col="#8c5a6b")],
    team_art=[avatar("#f7e3e2", "#ecc8cc", "#f2cdb6", "#2c1d24", "#c2557a", "long"),
              avatar("#f3e6ef", "#d9bfd2", "#c99a77", "#1c1214", "#fff6f8", "chignon"),
              avatar("#fbe9e1", "#e9c3b4", "#e6b996", "#7a4a2a", "#8c5a6b", "long")],
    book_h2="Votre pause <em>beauté</em>", acompte=0.3, float1="Semi-permanent · jeudi 14h",
    gift_h2="Offrez-lui <em>une pause</em>", loyal_h="La 10e pose est <em>offerte</em>",
    gal_h2="Nos <em>réalisations</em>", rev_h2="Elles <em>reviennent</em>",
    gallery=list(zip(art_tiles(("#f7e3e2", "#ecc8cc", "#c2557a", "#fff6f8"), "n"), ["Le studio", "Couleurs", "Nail art", "French", "Gel"])),
    reviews=[("Mon semi-permanent a tenu trois semaines sans un éclat. Réservation en 30 secondes, un bonheur.", "Inès"),
             ("Rehaussement de cils parfait, Jade est d'une douceur incroyable.", "Morgane"),
             ("J'ai offert une carte cadeau à ma sœur en 2 minutes depuis mon téléphone. Elle a adoré.", "Aurélie")],
    faq=[("Combien de temps tient le semi-permanent ?", "En moyenne deux à trois semaines, selon la pousse de vos ongles et vos activités."),
         ("La dépose est-elle comprise ?", "Elle est offerte si la pose a été faite chez nous. Sinon, ajoutez-la lors de la réservation."),
         ("Puis-je venir avec un modèle de nail art ?", "Bien sûr : envoyez-nous la photo par message après votre réservation."),
         ("Comment annuler ?", "Gratuitement jusqu'à 24h avant, depuis le lien du SMS de confirmation.")],
    horaires=[None, [600, 1140], [600, 1140], [600, 1200], [600, 1200], [570, 1080], None],
    bg="#fbf4f2", bg2="#f6e8e5", surface="#ffffff", ink="#34222a", muted="#8a6f78", line="#eed9d4",
    acc=ROSE, acc2="#f2b8c6", on_acc="#fff", display="'Instrument Serif',Georgia,serif", sans="'DM Sans',system-ui,sans-serif",
    radius="22px", dw="400", dls="-.01em", dtt="none",
    hero_art=NAIL_HERO, gift_art=gift("gn", "#c2557a", "#5a2a3e", "#f2b8c6"),
    map=mapsvg("#f6e8e5", "#ffffff", ROSE, "#34222a"),
    logo_svg='<svg width="34" height="34" viewBox="0 0 34 34"><defs><radialGradient id="lg" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#c2557a"/></radialGradient></defs><circle cx="17" cy="17" r="15" fill="url(#lg)"/></svg>',
    favicon="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 34 34'%3E%3Ccircle cx='17' cy='17' r='15' fill='%23c2557a'/%3E%3C/svg%3E",
    fonts=F_NAIL,
    hero_bg='<div style="position:absolute;inset:0;z-index:-1;background:radial-gradient(50% 50% at 15% 20%,rgba(242,184,198,.45),transparent 70%)"></div>',
    extra_css=".hero h1 em,.head h2 em,.panel h3 em{font-style:italic;color:var(--acc)}.hero h1{font-size:clamp(54px,12.5vw,110px)}.final{background:#34222a;color:#fbf4f2}",
)

SITES = [BARBER, COIF, NAIL]
