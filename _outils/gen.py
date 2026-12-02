#!/usr/bin/env python3
"""Générateur de démos par métier — Ilian Web Express.

Usage : python3 _outils/gen.py _outils/jour2.py
Le fichier de données définit une liste PROSPECTS (un dict par commerce).
Chaque commerce donne <slug>/index.html + <slug>/data.json, même design que les démos existantes.
"""
import json, re, sys, runpy
from html import escape as e
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
CSS = (Path(__file__).parent / "style.css").read_text(encoding="utf-8")

ICONES = {
    "eclair": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/>',
    "goutte": '<path d="M12 2.5S5 10 5 15a7 7 0 0 0 14 0c0-5-7-12.5-7-12.5z"/>',
    "bois": '<path d="M3 17 17 3l4 4L7 21H3z"/><path d="M14 6l4 4M11 9l4 4"/>',
    "cle": '<circle cx="8" cy="15" r="4.5"/><path d="M11.2 11.8 20 3M16.5 6.5l2.5 2.5M14.5 8.5l2 2"/>',
    "ciseaux": '<circle cx="6" cy="6" r="3"/><circle cx="6" cy="18" r="3"/><path d="M20 4 8.12 15.88M14.47 14.48 20 20M8.12 8.12 12 12"/>',
    "couverts": '<path d="M7 2v7a2 2 0 0 0 2 2v11M5 2v5M9 2v5M18 2c-2.2 0-3.5 3-3.5 6.5 0 2.3 1.2 3.5 3.5 3.5v10"/>',
    "pizza": '<path d="M12 21 3.5 5.5a17 17 0 0 1 17 0z"/><path d="M5.3 8.6a14 14 0 0 1 13.4 0"/><circle cx="10" cy="11" r="1"/><circle cx="14" cy="12.5" r="1"/><circle cx="12" cy="16" r="1"/>',
    "tasse": '<path d="M4 9h12v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M16 11h1.5a2.5 2.5 0 0 1 0 5H15M8 2.5v3M12 2.5v3"/>',
    "pain": '<path d="M3.5 15c0-5 3.8-8 8.5-8s8.5 3 8.5 8v3h-17z"/><path d="M8.5 10.5l1 3M12 9.5v3.5M15.5 10.5l-1 3"/>',
    "fleur": '<circle cx="12" cy="8" r="2"/><path d="M12 6a2.5 2.5 0 1 1 2 3.9M12 6a2.5 2.5 0 1 0-2 3.9M10 9.9A2.5 2.5 0 1 0 12 12M14 9.9A2.5 2.5 0 1 1 12 12"/><path d="M12 12v10M12 18c-2.5 0-4-1.5-4-3.5M12 16.5c2.5 0 4-1.5 4-3.5"/>',
    "eclat": '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 15v5M16.5 17.5h5"/>',
    "flocon": '<path d="M12 2v20M4.9 6l14.2 12M19.1 6 4.9 18M9 4l3 2 3-2M9 20l3-2 3 2"/>',
    "flamme": '<path d="M12 22c4 0 7-2.7 7-6.5 0-3.5-2.5-6-4-8.5-.5 2-1.5 3-3 3.5C12 7 11 4 8.5 2 8.5 6 5 9 5 15.5 5 19.3 8 22 12 22z"/>',
    "maison": '<path d="M3 11 12 3l9 8M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "toit": '<path d="M2 12 12 4l10 8M5 10v10h14V10M16 7V4h2v4.5"/>',
    "cloche": '<path d="M3 18h18M5 18a7 7 0 0 1 14 0M12 9V7M10 7h4"/>',
}
PHOTO = '<path d="M4 8h3l2-3h6l2 3h3a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1z"/><circle cx="12" cy="13.5" r="3.5"/>'
AVATAR = '<circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/>'

# Profils par métier : textes par défaut, couleurs, libellés de sections.
PROFILS = {
    "elec": dict(metier="Électricien", icone="eclair", couleur="#e0a526", fonce="#1d2230", role="Électricien",
        accroche="Électricité générale et dépannage",
        services=[("Dépannage", "Panne, disjoncteur qui saute, prise ou éclairage hors service : intervention rapide."),
                  ("Rénovation électrique", "Remise à neuf de l'installation, du tableau aux pièces de vie."),
                  ("Mise aux normes", "Tableau, différentiels, mise à la terre : une installation sûre et conforme.")],
        gal="Nos réalisations", gal_cap=["Réalisation", "Tableau électrique", "Chantier", "Finitions"],
        equipe="Qui intervient chez vous", book=("Contact", "Une panne ? Un projet ?", "Appelez-nous pour un dépannage ou un devis gratuit. Réponse rapide.")),
    "plomb": dict(metier="Plombier", icone="goutte", couleur="#2f8fd6", fonce="#152233", role="Plombier",
        accroche="Plomberie, dépannage et chauffe-eau",
        services=[("Dépannage & fuites", "Recherche et réparation de fuite, intervention rapide."),
                  ("Chauffe-eau", "Diagnostic, réparation et remplacement de chauffe-eau."),
                  ("Canalisations & sanitaires", "Remplacement de tuyauterie, robinetterie, débouchage, salle de bain.")],
        gal="Nos réalisations", gal_cap=["Réalisation", "Salle de bain", "Chantier", "Finitions"],
        equipe="Qui intervient chez vous", book=("Contact", "Une fuite ? Un projet ?", "Appelez-nous pour un dépannage ou un devis gratuit. Prix annoncé avant de commencer.")),
    "menuis": dict(metier="Menuisier", icone="bois", couleur="#c08a4a", fonce="#241c16", role="Menuisier",
        accroche="Menuiserie et agencement sur mesure",
        services=[("Meubles sur mesure", "Placards, dressings, bibliothèques, rangements pensés pour votre espace."),
                  ("Agencement", "Mezzanines, meubles d'entrée, rangements sous escalier."),
                  ("Fabrication & pose", "Fabriqué à l'atelier, posé chez vous proprement.")],
        gal="Nos réalisations", gal_cap=["Réalisation", "Dressing", "Atelier", "Finitions"],
        equipe="L'atelier", book=("Contact", "Un projet sur mesure ?", "Décrivez-nous votre idée : nous venons prendre les mesures et vous faisons un devis.")),
    "serrur": dict(metier="Serrurier", icone="cle", couleur="#d4a23c", fonce="#1b1d22", role="Serrurier",
        accroche="Serrurerie et dépannage, 7 jours sur 7",
        services=[("Ouverture de porte", "Porte claquée ou clés perdues : ouverture rapide, sans casse quand c'est possible."),
                  ("Changement de serrure", "Remplacement de serrure et de cylindre, y compris en urgence."),
                  ("Sécurisation", "Serrures multipoints, blindage, conseils adaptés à votre porte.")],
        gal="Nos réalisations", gal_cap=["Réalisation", "Serrure", "Intervention", "Finitions"],
        equipe="Qui intervient chez vous", book=("Contact", "Bloqué dehors ?", "Appelez-nous : le prix est annoncé avant l'intervention.")),
    "coiffeur": dict(metier="Coiffeur", icone="ciseaux", couleur="#b98a5e", fonce="#1d1916", role="Coiffeur",
        accroche="Votre salon de coiffure",
        services=[("Coupe", "Coupe sur mesure, shampoing et coiffage."),
                  ("Couleur", "Coloration, mèches, conseils adaptés."),
                  ("Enfants", "Coupe enfant, dans la bonne humeur.")],
        gal="Le salon en images", gal_cap=["Le salon", "Coupe", "Couleur", "Coiffage"],
        equipe="L'équipe du salon", book=("Rendez-vous", "Prenez rendez-vous", "Appelez le salon pour réserver votre créneau.")),
    "coiffeur_f": dict(metier="Coiffeur femme", icone="ciseaux", couleur="#c27a8a", fonce="#221719", role="Coiffeuse",
        accroche="Coupe, couleur et soins",
        services=[("Coupe & brushing", "Coupe aux ciseaux, comme vous l'aimez."),
                  ("Couleur & balayage", "Coloration, ombré, éclaircissement, patine."),
                  ("Soins", "Soins profonds pour des cheveux en pleine forme.")],
        gal="Le salon en images", gal_cap=["Le salon", "Couleur", "Coupe", "Avant / après"],
        equipe="L'équipe du salon", book=("Rendez-vous", "Prenez rendez-vous", "Appelez le salon pour réserver votre créneau.")),
    "barbier": dict(metier="Barbier", icone="ciseaux", couleur="#c8a25a", fonce="#141414", role="Barbier",
        accroche="Votre barbier",
        services=[("Coupe homme", "Coupe, dégradé et finitions nettes."),
                  ("Barbe", "Taille, contours et rasage."),
                  ("Coupe + barbe", "Les deux en un seul passage.")],
        gal="Le salon en images", gal_cap=["Le salon", "Dégradé", "Barbe", "Finitions"],
        equipe="L'équipe du salon", book=("Rendez-vous", "Passez nous voir", "Avec ou sans rendez-vous : appelez pour connaître l'attente.")),
    "resto": dict(metier="Restaurant", icone="couverts", couleur="#d27a3a", fonce="#201812", role="Cuisine",
        accroche="Cuisine maison",
        services=[("Le midi", "Une cuisine maison, préparée chaque jour."),
                  ("Plats du jour", "Des produits frais et des portions généreuses."),
                  ("Desserts maison", "Pour finir en douceur.")],
        gal="En images", gal_cap=["La salle", "Plat", "Dessert", "L'équipe"],
        equipe="L'équipe", book=("Réservation", "Réservez votre table", "Appelez-nous pour réserver ou passer commande.")),
    "resto_turc": dict(metier="Restaurant turc", icone="couverts", couleur="#d0583c", fonce="#21140f", role="Cuisine",
        accroche="Cuisine turque, généreuse et maison",
        services=[("Grillades", "Brochettes, adana, grillades mixtes."),
                  ("Spécialités", "Pides, mezzés et plats traditionnels."),
                  ("Sur place ou à emporter", "Pour déjeuner, dîner ou emporter.")],
        gal="En images", gal_cap=["La salle", "Grillades", "Mezzés", "Terrasse"],
        equipe="L'équipe", book=("Réservation", "Réservez votre table", "Appelez-nous pour réserver ou commander à emporter.")),
    "resto_indien": dict(metier="Restaurant & café", icone="couverts", couleur="#d98b2b", fonce="#1f1610", role="Cuisine",
        accroche="Cuisine fusion franco-indienne",
        services=[("Plats & currys", "Recettes franco-indiennes, épicées comme vous les aimez."),
                  ("Options végétariennes", "Un vrai choix végétarien, et des plats adaptables sans gluten ni lactose."),
                  ("Brunch & café", "Pour une pause gourmande dans une ambiance chaleureuse.")],
        gal="En images", gal_cap=["La salle", "Curry", "Brunch", "Dessert"],
        equipe="L'équipe", book=("Réservation", "Réservez votre table", "Appelez-nous pour réserver.")),
    "resto_italien": dict(metier="Trattoria", icone="pizza", couleur="#c9473b", fonce="#1d1513", role="Cuisine",
        accroche="Trattoria familiale",
        services=[("Pizzas", "Pâte fine, sauce maison, produits italiens."),
                  ("Antipasti & pâtes", "Burrata fraîche, pâtes et plats de saison."),
                  ("Desserts maison", "Le tiramisu maison, à ne pas manquer.")],
        gal="En images", gal_cap=["Le jardin", "Pizza", "Burrata", "Tiramisu"],
        equipe="L'équipe", book=("Réservation", "Réservez votre table", "Appelez-nous pour réserver, le midi comme le soir.")),
    "pizzeria": dict(metier="Pizzeria", icone="pizza", couleur="#d9472b", fonce="#1c1412", role="Pizzaïolo",
        accroche="Pizzas fraîches et généreuses",
        services=[("Pizzas", "Pâte fraîche et ingrédients de qualité."),
                  ("Sur place", "Une salle accueillante pour manger chaud."),
                  ("À emporter", "Appelez, on prépare, vous récupérez.")],
        gal="En images", gal_cap=["La salle", "Pizza", "Le four", "L'équipe"],
        equipe="L'équipe", book=("Commande", "Une petite faim ?", "Appelez-nous pour commander ou réserver.")),
    "boulangerie": dict(metier="Boulangerie-pâtisserie", icone="pain", couleur="#c98a3d", fonce="#231a12", role="Boulanger",
        accroche="Boulangerie, pâtisserie et café",
        services=[("Pains", "Baguettes et pains cuits sur place."),
                  ("Viennoiseries & pâtisseries", "Croissants, tartes et gâteaux du jour."),
                  ("Café & sur place", "Une salle pour le petit-déjeuner ou une pause.")],
        gal="En images", gal_cap=["La boutique", "Viennoiseries", "Pâtisseries", "Le café"],
        equipe="L'équipe", book=("Commande", "Une commande spéciale ?", "Gâteaux d'anniversaire, grosses commandes : appelez-nous.")),
    "salon_the": dict(metier="Restaurant & salon de thé", icone="tasse", couleur="#b9774f", fonce="#221a15", role="Cuisine",
        accroche="Restaurant, salon de thé et traiteur",
        services=[("Déjeuner", "Menus du midi frais et créatifs."),
                  ("Salon de thé & brunch", "Boissons de saison, gâteaux et desserts maison."),
                  ("Traiteur & épicerie", "Plats pour vos réceptions et produits locaux.")],
        gal="En images", gal_cap=["La salle", "Brunch", "Desserts", "L'épicerie"],
        equipe="L'équipe", book=("Réservation", "Réservez ou commandez", "Appelez-nous pour réserver une table ou commander pour un événement.")),
    "traiteur": dict(metier="Traiteur", icone="cloche", couleur="#b8913f", fonce="#1d1a14", role="Traiteur",
        accroche="Traiteur pour vos événements",
        services=[("Mariages & réceptions", "Buffets salés et sucrés, cocktails, service."),
                  ("Fêtes familiales", "Anniversaires, fiançailles, henné, brunchs."),
                  ("Plateaux & livraison", "Livrés à l'heure, beaux et généreux.")],
        gal="Nos réceptions", gal_cap=["Buffet", "Cocktail", "Pièce montée", "Réception"],
        equipe="L'équipe", book=("Devis", "Un événement à préparer ?", "Appelez-nous pour un devis adapté à votre nombre d'invités.")),
    "fleuriste": dict(metier="Fleuriste", icone="fleur", couleur="#c96a86", fonce="#1f1619", role="Fleuriste",
        accroche="Bouquets et compositions sur mesure",
        services=[("Bouquets", "Composés devant vous selon vos couleurs et votre budget."),
                  ("Événements", "Mariages, anniversaires, décorations sur mesure."),
                  ("Plantes", "Plantes d'intérieur et idées cadeaux.")],
        gal="Nos créations", gal_cap=["La boutique", "Bouquet", "Mariage", "Plantes"],
        equipe="L'équipe", book=("Commande", "Commandez votre bouquet", "Appelez-nous pour commander, même à la dernière minute.")),
    "onglerie": dict(metier="Onglerie", icone="eclat", couleur="#d77fa1", fonce="#1f1720", role="Prothésiste ongulaire",
        accroche="Manucure, pédicure et nail art",
        services=[("Semi-permanent", "Mains et pieds, large choix de couleurs."),
                  ("Gel & extensions", "Pose gel, résine, capsules, nail art."),
                  ("Beauté des pieds", "Pédicure soignée et relaxante.")],
        gal="Nos créations", gal_cap=["Le salon", "Nail art", "French", "Pédicure"],
        equipe="L'équipe", book=("Rendez-vous", "Prenez rendez-vous", "Appelez-nous pour réserver votre créneau.")),
    "institut": dict(metier="Institut de beauté", icone="eclat", couleur="#c99a7a", fonce="#1f1a18", role="Esthéticienne",
        accroche="Institut de beauté",
        services=[("Soins du visage", "Soins adaptés à votre peau, produits de qualité."),
                  ("Épilation", "Épilation douce, à la cire."),
                  ("Massages & bien-être", "Un vrai moment de détente.")],
        gal="L'institut en images", gal_cap=["L'institut", "Soin visage", "Cabine", "Produits"],
        equipe="L'équipe", book=("Rendez-vous", "Offrez-vous une pause", "Appelez-nous pour réserver votre soin.")),
    "clim": dict(metier="Climatisation", icone="flocon", couleur="#2aa7c9", fonce="#132630", role="Technicien",
        accroche="Climatisation réversible et pompe à chaleur",
        services=[("Climatisation réversible", "Mono-split, multi-split : du frais l'été, du chaud l'hiver."),
                  ("Pompe à chaleur", "Air-air ou air-eau, pour réduire la facture de chauffage."),
                  ("Entretien & dépannage", "Nettoyage, recharge, contrôle de vos installations.")],
        gal="Nos réalisations", gal_cap=["Réalisation", "Unité intérieure", "Groupe extérieur", "Finitions"],
        equipe="Qui intervient chez vous", book=("Devis", "Un projet de clim ?", "Appelez-nous pour une visite technique et un devis gratuit.")),
    "chauffage": dict(metier="Plombier chauffagiste", icone="flamme", couleur="#e0712c", fonce="#22160f", role="Chauffagiste",
        accroche="Chauffage, chaudière et plomberie",
        services=[("Chaudière", "Installation, remplacement et entretien annuel."),
                  ("Dépannage chauffage", "Panne de chauffage ou d'eau chaude : intervention rapide."),
                  ("Plomberie", "Fuites, sanitaires, chauffe-eau, salle de bain.")],
        gal="Nos réalisations", gal_cap=["Réalisation", "Chaudière", "Chantier", "Finitions"],
        equipe="Qui intervient chez vous", book=("Contact", "Plus de chauffage ?", "Appelez-nous pour un dépannage, un entretien ou un devis gratuit.")),
    "renov_energie": dict(metier="Rénovation énergétique", icone="maison", couleur="#3f9a5b", fonce="#14231a", role="Chef de chantier",
        accroche="Rénovation énergétique de votre maison",
        services=[("Isolation", "Murs par l'extérieur, combles, planchers : moins de pertes de chaleur."),
                  ("Pompe à chaleur", "Remplacement de chaudière par une PAC, chauffe-eau thermodynamique."),
                  ("Aides & démarches", "Nous vous accompagnons pour les aides à la rénovation.")],
        gal="Nos chantiers", gal_cap=["Avant / après", "Façade", "Pompe à chaleur", "Combles"],
        equipe="L'équipe", book=("Devis", "Réduisez vos factures", "Appelez-nous pour une visite gratuite et un devis détaillé.")),
    "renov": dict(metier="Rénovation intérieure", icone="maison", couleur="#b0824f", fonce="#1f1914", role="Artisan",
        accroche="Rénovation intérieure, clé en main",
        services=[("Cuisine & salle de bain", "Conception, plomberie, carrelage, finitions."),
                  ("Rénovation complète", "Appartements et maisons, tous corps d'état."),
                  ("Aménagements", "Placards, isolation, portes, menuiseries.")],
        gal="Nos réalisations", gal_cap=["Avant / après", "Cuisine", "Salle de bain", "Finitions"],
        equipe="L'équipe", book=("Devis", "Un projet de rénovation ?", "Appelez-nous : visite et devis gratuits, sans surprise.")),
    "couvreur": dict(metier="Couvreur", icone="toit", couleur="#b5523b", fonce="#1f1513", role="Couvreur",
        accroche="Couverture, toiture et zinguerie",
        services=[("Toiture", "Réparation, remplacement de tuiles, réfection complète."),
                  ("Étanchéité & zinguerie", "Fuites, gouttières, solins, souches de cheminée."),
                  ("Entretien", "Démoussage, contrôle et entretien de votre toit.")],
        gal="Nos chantiers", gal_cap=["Toiture", "Zinguerie", "Cheminée", "Finitions"],
        equipe="L'équipe", book=("Devis", "Une fuite sur votre toit ?", "Appelez-nous pour un diagnostic et un devis gratuit.")),
    "poele": dict(metier="Poêles & cheminées", icone="flamme", couleur="#c8642d", fonce="#1d1410", role="Poseur",
        accroche="Poêles à bois, à granulés et cheminées",
        services=[("Poêles à bois & granulés", "Conseil, vente et pose par nos équipes."),
                  ("Cheminées & inserts", "Création, rénovation, tubage des conduits."),
                  ("Entretien & ramonage", "Pour un chauffage sûr et performant.")],
        gal="Nos réalisations", gal_cap=["Showroom", "Poêle à bois", "Insert", "Installation"],
        equipe="L'équipe", book=("Devis", "Un poêle pour cet hiver ?", "Passez au showroom ou appelez-nous pour une visite technique.")),
    "cordonnerie": dict(metier="Cordonnerie & clés minute", icone="cle", couleur="#b5833f", fonce="#1d1915", role="Cordonnier",
        accroche="Cordonnerie et clés minute",
        services=[("Cordonnerie", "Ressemelage, talons, réparations de chaussures et de maroquinerie."),
                  ("Clés minute", "Reproduction de clés, badges et télécommandes."),
                  ("Conseils", "Le bon soin pour faire durer vos chaussures.")],
        gal="L'atelier en images", gal_cap=["L'atelier", "Réparation", "Clés", "Finitions"],
        equipe="L'atelier", book=("Contact", "Une réparation ?", "Passez à l'atelier ou appelez-nous pour un renseignement.")),
}

JOURS = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]


def h(t):
    hh, _, mm = t.partition(":")
    return f"{int(hh)}h{mm or '00'}"


def plage(s):
    s = s.strip()
    if s in ("F", ""):
        return "Fermé"
    if s == "24":
        return "24h/24"
    return " · ".join(f"{h(a)} – {h(b)}" for a, b in (p.split("-") for p in s.split(",")))


def horaires(semaine):
    """['8-19']*6+['F'] -> [('Lundi – Samedi','8h00 – 19h00'), ('Dimanche','Fermé')]"""
    vals = [plage(x) for x in semaine]
    out, i = [], 0
    while i < 7:
        j = i
        while j + 1 < 7 and vals[j + 1] == vals[i]:
            j += 1
        out.append((JOURS[i] if i == j else f"{JOURS[i]} – {JOURS[j]}", vals[i]))
        i = j + 1
    return out


def intl(tel):
    d = re.sub(r"\D", "", tel)
    return "33" + d.lstrip("0")


def mobile(tel):
    return re.sub(r"\D", "", tel)[:2] in ("06", "07")


def rgba(hexa, a):
    hx = hexa.lstrip("#")
    r, g, b = (int(hx[i:i + 2], 16) for i in (0, 2, 4))
    return f"rgba({r},{g},{b},{a})"


def svg(path):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{path}</svg>'


RDV_CSS = """
.rdv{background:#fff;border:1px solid #ece8e1;border-radius:20px;padding:24px 18px;margin-top:10px}
.rdv h3{font-size:15px;margin:18px 0 10px;color:var(--t)}.rdv h3:first-child{margin-top:0}
.rdv .chips{display:flex;gap:8px;overflow-x:auto;padding-bottom:4px;-webkit-overflow-scrolling:touch}
.rdv .list{display:grid;gap:8px}
.rdv button{font:inherit;cursor:pointer;border:1px solid #ddd6cc;background:var(--bg);color:var(--t);border-radius:12px;transition:background .15s,border-color .15s}
.rdv button[aria-pressed=true]{background:var(--c);border-color:var(--c);color:#111;font-weight:600}
.rdv button:disabled{opacity:.35;cursor:default}
.rdv .pr{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:13px 14px;text-align:left;width:100%}
.rdv .pr small{color:var(--m);white-space:nowrap}.rdv .pr[aria-pressed=true] small{color:#111}
.rdv .day{flex:0 0 auto;min-width:62px;padding:9px 6px;text-align:center;line-height:1.25}
.rdv .day b{display:block;font-size:17px}.rdv .day span{font-size:12px}
.rdv .slots{display:grid;grid-template-columns:repeat(auto-fill,minmax(74px,1fr));gap:8px}
.rdv .slot{padding:10px 4px}
.rdv input[type=text],.rdv input[type=tel]{width:100%;font:inherit;padding:13px 14px;border:1px solid #ddd6cc;border-radius:12px;background:var(--bg);margin-bottom:8px}
.rdv label.ok{display:flex;gap:10px;align-items:flex-start;font-size:13px;color:var(--m);margin:6px 0 14px}
.rdv label.ok input{margin-top:3px;accent-color:var(--c)}
.rdv .hp{position:absolute;left:-9999px}
.rdv .send{width:100%;justify-content:center;border:0;cursor:pointer;font:inherit;font-weight:700}
.rdv .msg{margin-top:12px;font-size:14px;color:#b3261e;min-height:1em}
.rdv .done{text-align:center;padding:10px 0}.rdv .done b{display:block;font-family:var(--h);font-size:22px;margin-bottom:6px}
.rdv .note{font-size:13px;color:var(--m)}
"""


def rdv_section(p, tel, tel_uri):
    import json as _j
    presta = p["rdv"]
    items = "".join(
        f'<button type="button" class="pr" aria-pressed="false" data-i="{i}"><span>{e(n)}</span><small>{d} min'
        + (f" · {e(px)}" if px else "") + "</small></button>"
        for i, (n, d, px) in enumerate(presta))
    data = _j.dumps({"h": p["horaires"], "p": [[n, d] for n, d, _ in presta]}, ensure_ascii=False).replace("</", "<\\/")
    return rf"""<section id="rdv">
  <div class="wrap rv">
    <p class="kick">Réservation en ligne</p>
    <h2>Réservez en 30 secondes</h2>
    <p class="intro">Choisissez votre prestation, le jour et l'heure. Le salon vous confirme le rendez-vous par SMS.</p>
    <form class="rdv" id="rdvf" novalidate>
      <h3>1. La prestation</h3>
      <div class="list" id="rp">{items}</div>
      <h3>2. Le jour</h3>
      <div class="chips" id="rd"></div>
      <h3>3. L'heure</h3>
      <div class="slots" id="rs"><p class="note">Choisissez d'abord un jour.</p></div>
      <h3>4. Vos coordonnées</h3>
      <input type="text" id="rn" placeholder="Prénom et nom" autocomplete="name" maxlength="60">
      <input type="tel" id="rt" placeholder="Téléphone mobile" autocomplete="tel" maxlength="20">
      <input type="text" class="hp" id="rh" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label class="ok"><input type="checkbox" id="rc"> J'accepte que {e(p["nom"])} utilise mon nom et mon numéro uniquement pour gérer ce rendez-vous.</label>
      <button class="btn main send" type="submit">Envoyer ma demande</button>
      <p class="msg" id="rm" role="alert"></p>
      <p class="note">Besoin d'aide ? <a href="tel:{tel_uri}">{e(tel)}</a></p>
    </form>
  </div>
</section>
<script>
(function(){{var D={data},d=document,J=["dim.","lun.","mar.","mer.","jeu.","ven.","sam."],JL=["dimanche","lundi","mardi","mercredi","jeudi","vendredi","samedi"],
MO=["janv.","févr.","mars","avr.","mai","juin","juil.","août","sept.","oct.","nov.","déc."],S={{p:null,d:null,s:null}};
var rp=d.getElementById("rp"),rd=d.getElementById("rd"),rs=d.getElementById("rs"),f=d.getElementById("rdvf"),rm=d.getElementById("rm");
function hn(t){{var q=String(t).split(":");return(+q[0]||0)+(+(q[1]||0))/60}}
function hh(x){{var h=Math.floor(x),m=Math.round((x-h)*60);return h+"h"+(m<10?"0":"")+m}}
function slots(dt){{var spec=D.h[(dt.getDay()+6)%7];if(!spec||spec==="F")return[];var dur=(S.p===null?30:D.p[S.p][1])/60,out=[],now=new Date(),
 today=dt.toDateString()===now.toDateString(),lim=now.getHours()+now.getMinutes()/60+1;
 spec.split(",").forEach(function(r){{var a=r.split("-"),x=hn(a[0]),y=hn(a[1]);for(;x+dur<=y+1e-9;x+=.5){{if(!today||x>=lim)out.push(hh(x))}}}});return out}}
function press(g,b){{g.querySelectorAll("button").forEach(function(z){{z.setAttribute("aria-pressed","false")}});if(b)b.setAttribute("aria-pressed","true")}}
function drawSlots(){{rs.textContent="";if(!S.d){{var n=d.createElement("p");n.className="note";n.textContent="Choisissez d'abord un jour.";rs.appendChild(n);return}}
 var l=slots(S.d);if(!l.length){{var n2=d.createElement("p");n2.className="note";n2.textContent="Plus de créneau ce jour-là.";rs.appendChild(n2);return}}
 l.forEach(function(t){{var b=d.createElement("button");b.type="button";b.className="slot";b.textContent=t;b.setAttribute("aria-pressed",t===S.s?"true":"false");
 b.addEventListener("click",function(){{S.s=t;press(rs,b)}});rs.appendChild(b)}})}}
function drawDays(){{rd.textContent="";var t=new Date();t.setHours(0,0,0,0);for(var i=0;i<21;i++){{var dt=new Date(t);dt.setDate(t.getDate()+i);
 var b=d.createElement("button");b.type="button";b.className="day";b.innerHTML="<span>"+J[dt.getDay()]+"</span><b>"+dt.getDate()+"</b><span>"+MO[dt.getMonth()]+"</span>";
 if(!slots(dt).length)b.disabled=true;b.setAttribute("aria-pressed",S.d&&dt.getTime()===S.d.getTime()?"true":"false");
 (function(x,y){{y.addEventListener("click",function(){{S.d=x;S.s=null;press(rd,y);drawSlots()}})}})(dt,b);rd.appendChild(b)}}}}
rp.querySelectorAll("button").forEach(function(b){{b.addEventListener("click",function(){{S.p=+b.getAttribute("data-i");press(rp,b);S.s=null;drawDays();drawSlots()}})}});
drawDays();
f.addEventListener("submit",function(ev){{ev.preventDefault();var n=d.getElementById("rn").value.trim(),tel=d.getElementById("rt").value.trim(),m="";
 if(d.getElementById("rh").value)return;
 if(S.p===null)m="Choisissez une prestation.";else if(!S.d||!S.s)m="Choisissez un jour et une heure.";else if(n.length<2)m="Indiquez votre nom.";
 else if(!/^(?:\+33\s?|0)[67](?:[\s.-]?\d{{2}}){{4}}$/.test(tel))m="Indiquez un numéro de mobile valide.";else if(!d.getElementById("rc").checked)m="Cochez la case d'accord.";
 if(m){{rm.textContent=m;return}}
 var r=D.p[S.p][0]+" · "+JL[S.d.getDay()]+" "+S.d.getDate()+" "+MO[S.d.getMonth()]+" à "+S.s;
 f.innerHTML='<div class="done"><b>Demande envoyée ✓</b><p></p><p class="note">Le salon vous confirme par SMS.<br>(Démo : aucune donnée n\'est envoyée.)</p></div>';
 f.querySelector(".done p").textContent=r}})}})();
</script>"""


def render(p):
    pr = PROFILS[p["type"]]
    nom, ville, adr, tel = p["nom"], p["commune"], p["adresse"], p["tel"]
    metier = p.get("metier", pr["metier"])
    couleur, fonce = p.get("couleur", pr["couleur"]), p.get("fonce", pr["fonce"])
    accroche = p.get("accroche", pr["accroche"])
    intro = p["intro"]
    services = p.get("services", pr["services"])
    ico = ICONES[p.get("icone", pr["icone"])]
    q = quote(f"{nom}, {adr}")
    tel_uri = "+" + intl(tel)
    wa = f"https://wa.me/{intl(tel)}"
    itin = f"https://www.google.com/maps/dir/?api=1&amp;destination={q}"
    avis_url = (f"https://www.google.com/maps/search/?api=1&query={q}&query_place_id={p['place_id']}"
                if p.get("place_id") else f"https://www.google.com/maps/search/?api=1&query={q}")
    resa = p.get("resa")
    if p.get("rdv"):
        resa = "#rdv"

    if resa:
        ctas = (f'<a class="btn main" href="{e(resa)}">Réserver en ligne</a><a class="btn " href="tel:{tel_uri}">Appeler</a>'
                f'<a class="btn " href="{itin}">Itinéraire</a>')
        book_ctas = f'<a class="btn main" href="{e(resa)}">Réserver en ligne</a><a class="btn " href="tel:{tel_uri}">Appeler le {e(tel)}</a>'
        bar = f'<a class="main" href="{e(resa)}">Réserver</a><a href="tel:{tel_uri}">Appeler</a>'
    else:
        second = f'<a class="btn " href="{wa}">WhatsApp</a>' if mobile(tel) else ""
        ctas = f'<a class="btn main" href="tel:{tel_uri}">Appeler le {e(tel)}</a>{second}<a class="btn " href="{itin}">Itinéraire</a>'
        book_ctas = (f'<a class="btn main" href="tel:{tel_uri}">Appeler le {e(tel)}</a>'
                     + (f'<a class="btn " href="{wa}">Écrire sur WhatsApp</a>' if mobile(tel) else f'<a class="btn " href="{itin}">Itinéraire</a>'))
        bar = (f'<a class="main" href="tel:{tel_uri}">Appeler</a>'
               + (f'<a href="{wa}">WhatsApp</a>' if mobile(tel) else f'<a href="{itin}">Itinéraire</a>'))

    cards = "".join(f'<div class="card"><span class="num">{i:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
                    for i, (t, d) in enumerate(services, 1))
    caps = pr["gal_cap"]
    gal = "".join(f'<figure>{svg(ico if i == 0 else PHOTO)}<figcaption>{e(c)}<small>Photo à venir</small></figcaption></figure>'
                  for i, c in enumerate(caps))
    team = "".join(f'<div class="mb"><div class="av">{svg(AVATAR)}</div><b>Prénom</b><span>{e(pr["role"])}</span></div>' for _ in range(2))
    rows = "".join(f"<tr><td>{e(j)}</td><td>{e(v)}</td></tr>" for j, v in horaires(p["horaires"]))
    bk, bt, bp = pr["book"]
    note, nb = p.get("note"), p.get("avis")
    if note:
        stats12 = f'<div><b><i>★</i> {e(note)}</b><span>Note Google</span></div>\n    <div><b>{nb}</b><span>Avis clients</span></div>'
        avis_bloc = (f'<p class="kick">Avis clients</p>\n    <div class="big">{e(note)}</div>\n    <div class="st">★★★★★</div>\n'
                     f'    <p>Note moyenne sur {nb} avis Google</p>\n    <div class="ctas"><a class="btn dark" href="{e(avis_url)}">Lire les avis sur Google</a></div>')
    else:
        stats12 = '<div><b>Gratuit</b><span>Devis</span></div>\n    <div><b>Rapide</b><span>Intervention</span></div>'
        avis_bloc = ('<p class="kick">Avis clients</p>\n    <h2>Ils nous ont fait confiance</h2>\n'
                     '    <p>Vos avis clients s\'afficheront ici, avec le lien pour en laisser un nouveau.</p>\n'
                     f'    <div class="ctas"><a class="btn dark" href="tel:{tel_uri}">Demander un devis</a></div>')

    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(nom)} · {e(metier)} à {e(ville)}</title>
<meta name="description" content="{e(nom)}, {e(metier)} à {e(ville)}. {e(adr)}. Tél. {e(tel)}.">
<meta name="robots" content="noindex">
<meta name="theme-color" content="{fonce}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--c:{couleur};--ca:{rgba(couleur, .45)};--cb:{rgba(couleur, .22)};--f:{fonce};--bg:#f7f5f1;--t:#1c1c1c;--m:#6b6b6b;--h:Manrope,Inter,sans-serif}}
{CSS}{RDV_CSS if p.get('rdv') else ''}</style>
<script>document.documentElement.className="js"</script>
</head>
<body>
<div class="demo">Aperçu préparé par Ilian Web Express · textes et photos à valider avec vous</div>

<header>
  <div class="emb">{svg(ico)}</div>
  <span class="tag">{e(metier)} · {e(ville)}</span>
  <h1>{e(nom)}</h1>
  <p class="acc">{e(accroche)}</p>
  <div class="ctas">{ctas}</div>
</header>

<div class="wrap">
  <div class="stats rv">
    {stats12}
    <div><b>{e(ville)}</b><span>Ville</span></div>
  </div>
</div>

<section>
  <div class="wrap rv">
    <p class="kick">Bienvenue</p>
    <h2>{e(accroche)}</h2>
    <p class="intro">{e(intro)}</p>
  </div>
</section>

<section class="alt" id="services">
  <div class="wrap rv">
    <p class="kick">{"La carte" if p["type"].startswith(("resto", "pizz", "salon_the", "boul")) else "Prestations"}</p>
    <h2>{"Ce qu'on vous sert" if p["type"].startswith(("resto", "pizz", "salon_the", "boul")) else "Nos services"}</h2>
    <div class="grid">{cards}</div>
  </div>
</section>

<section>
  <div class="wrap rv">
    <p class="kick">Galerie</p>
    <h2>{e(pr["gal"])}</h2>
    <div class="gal">{gal}</div>
  </div>
</section>

<section class="alt">
  <div class="wrap rv">
    <p class="kick">Équipe</p>
    <h2>{e(pr["equipe"])}</h2>
    <div class="team">{team}</div>
  </div>
</section>

{rdv_section(p, tel, tel_uri) if p.get("rdv") else f'''<section>
  <div class="wrap rv">
    <div class="book"><p class="kick">{e(bk)}</p><h2>{e(bt)}</h2><p>{e(bp)}</p><div class="ctas">{book_ctas}</div></div>
  </div>
</section>'''}

<section class="alt">
  <div class="wrap rv two">
    <div>
      <p class="kick">Horaires</p>
      <h2>Quand nous trouver</h2>
      <table>{rows}</table>
    </div>
    <div>
      <p class="kick">Adresse</p>
      <h2>Venir nous voir</h2>
      <p class="addr">{e(adr)}<br><a href="tel:{tel_uri}">{e(tel)}</a></p>
      <iframe loading="lazy" src="https://www.google.com/maps?q={q}&output=embed" title="Carte"></iframe>
    </div>
  </div>
</section>

<section>
  <div class="wrap rv rev">
    {avis_bloc}
  </div>
</section>

<footer>
  <b>{e(nom)}</b>
  {e(adr)} · {e(tel)}<br>
  Mentions légales : à compléter (raison sociale, SIRET, hébergeur).<br>
  Site réalisé par Ilian Web Express
</footer>

<nav class="bar">{bar}</nav>

<script>
(function(){{var els=document.querySelectorAll(".rv");
if(!("IntersectionObserver" in window)){{els.forEach(function(e){{e.classList.add("in")}});return}}
var io=new IntersectionObserver(function(en){{en.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add("in");io.unobserve(x.target)}}}})}},{{threshold:0,rootMargin:"0px 0px -8% 0px"}});
els.forEach(function(e){{io.observe(e)}})}})();
</script>
</body>
</html>
"""


def main():
    data = runpy.run_path(sys.argv[1])["PROSPECTS"]
    for p in data:
        d = ROOT / p["slug"]
        if (d / "index.html").exists() and not p.get("ecraser"):
            print("existe déjà, ignoré :", p["slug"]); continue
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(render(p), encoding="utf-8")
        (d / "data.json").write_text(json.dumps(p, ensure_ascii=False, indent=2), encoding="utf-8")
        print("✔", p["slug"])


if __name__ == "__main__":
    main()
