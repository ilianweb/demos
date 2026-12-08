import sys; sys.path.insert(0,'_src/insta')
from slides import *
F=(1080,1350); S=(1080,1920); P=(1080,1080)
def pg(i,n): return f'<div class="page">{i}/{n}</div>'
items=[]
G1=gl('data-pos="0,1.6,0,0.85"'); G2=gl('data-pos="0,1.9,0,0.7"'); G3=gl('data-pos="0,1.4,0,0.75"')
Q="'"
# Profil
items.append(('profil',P,f'<div class="s ink" style="align-items:center;justify-content:center;padding:0"><svg viewBox="0 0 32 32" style="width:640px;height:640px;color:#E8EBE1"><circle cx="14.5" cy="16" r="9.5" fill="none" stroke="currentColor" stroke-width="2.6"/><circle cx="24" cy="16" r="3.3" fill="#C8F53A"/></svg></div>'))
# Carrousel A : l'offre
A=[
 f'<div class="s ink">{G1}{top()}<h1>Votre site doit vous ramener <em>des clients.</em></h1><p>Pas juste exister. Voici comment je m{Q}y prends.</p>',
 f'<div class="s chalk">{top()}<p class="k">Le problème</p><h2>Il vous trouve. Il ouvre votre site. Il repart.</h2><p>Numéro introuvable, bouton devis qui ne mène nulle part, page illisible sur téléphone : le client appelle le suivant.</p>',
 f'<div class="s ink">{top()}<p class="k">Refonte</p><p class="price">dès 490 €</p><ul><li>Je pars de votre site : nom, textes et services gardés</li><li>Appel et devis à portée de pouce</li><li>Rapide et clair sur téléphone</li></ul>',
 f'<div class="s ink">{top()}<p class="k">Lancement</p><p class="price">290 €</p><ul><li>Votre site en ligne en 48 h</li><li>Votre fiche Google créée ou complétée</li><li>Un QR code pour vos premiers avis</li></ul>',
 f'<div class="s ink">{top()}<p class="k">Avis Google</p><p class="price">49 €<span style="font-size:40px;letter-spacing:0;font-weight:500"> / mois</span></p><ul><li>Une réponse à chaque avis sous 24 h</li><li>Dans votre ton, avis négatifs validés par vous</li><li>Sans engagement</li></ul>',
 f'<div class="s lime">{top()}<p class="k">La garantie</p><h2>Vous voyez avant. Vous payez après.</h2><ul><li>Avant/après gratuit en 24 h</li><li>En ligne en 48 h</li><li>Payé seulement une fois en ligne</li></ul>',
 f'<div class="s ink">{G2}{top()}<h2>Écrivez <em>AVANT</em> en message.</h2><p>Je vous envoie l{Q}avant/après de votre site, gratuitement.</p>',
]
for i,h in enumerate(A,1): items.append((f'a{i}',F,h+pg(i,len(A))+'</div>'))
# Carrousel B : avant / après (exemple fictif)
Bs=[
 f'<div class="s chalk">{top()}<p class="k">Avant / après</p><h2>Même entreprise. Pas le même effet.</h2><p>Exemple sur une entreprise fictive, Déménagements Altaïr. Glissez →</p>',
 f'<div class="s ink" style="justify-content:flex-start"><span class="tag">Avant</span><div class="ph"><img src="/assets/avant.webp"></div>',
 f'<div class="s ink" style="justify-content:flex-start"><span class="tag l">Après</span><div class="ph"><img src="/assets/apres.webp"></div>',
 f'<div class="s ink">{top()}<p class="k">Ce qui change</p><ul><li>Le numéro en haut, partout</li><li>Un devis en trois champs</li><li>Les avis visibles dès l{Q}ouverture</li><li>Même nom, mêmes services, en plus clair</li></ul><p style="margin-top:30px">Votre avant/après gratuit : écrivez <b style="color:#C8F53A">AVANT</b>.</p>',
]
for i,h in enumerate(Bs,1): items.append((f'b{i}',F,h+pg(i,len(Bs))+'</div>'))
# Carrousel C : chiffres sourcés
st=[("73 %","Des recherches d'entreprises locales commencent sur téléphone.","BrightLocal, Consumer Search Behavior 2026 (États-Unis)"),
    ("93 %","Des Français lisent les avis avant d'acheter, de réserver ou de choisir un prestataire.","Ifop pour Guest Suite, janvier 2026"),
    ("54 %","Des consommateurs vont sur le site d'une entreprise après avoir lu un bon avis.","BrightLocal, Local Consumer Review Survey 2026 (États-Unis)"),
    ("53 %","Des visiteurs sur mobile partent si la page met plus de 3 secondes à s'afficher.","Google, 2016"),
    ("58 %","Des Français privilégient une entreprise qui échange avec ses clients en ligne.","Ifop pour Guest Suite, janvier 2026")]
C=[f'<div class="s ink">{G1}{top()}<h2>Ce qui se passe avant qu{Q}un client vous appelle</h2><p>5 chiffres. Glissez →</p>']
for n,t,s in st: C.append(f'<div class="s ink">{top()}<p class="n">{n}</p><p>{t}</p><p class="src">Source : {s}</p>')
C.append(f'<div class="s lime">{top()}<h2>Votre site et vos avis jouent à chaque étape.</h2><p>Avant/après gratuit en 24 h. Écrivez AVANT en message.</p>')
for i,h in enumerate(C,1): items.append((f'c{i}',F,h+pg(i,len(C))+'</div>'))
# Stories
SS=[
 f'<div class="s ink">{G3}{top()}<p class="k">Nouveau</p><h1>Des sites qui ramènent <em>des clients.</em></h1><p>Je refais votre site à partir de l{Q}existant. Et je réponds à vos avis Google.</p>',
 f'<div class="s chalk">{top()}<p class="k">Avant / après · entreprise fictive</p><div class="ph" style="top:330px;width:400px;height:866px;left:28%"><img src="/assets/avant.webp"></div><div class="ph" style="top:330px;width:400px;height:866px;left:72%"><img src="/assets/apres.webp"></div><h2 style="font-size:80px">Avant. Après.</h2>',
 f'<div class="s ink">{top()}<p class="k">La garantie</p><h1 style="font-size:104px">Vous voyez avant. Vous payez <em>après.</em></h1><ul><li>Avant/après gratuit en 24 h</li><li>En ligne en 48 h</li><li>Payé seulement une fois en ligne</li></ul>',
 f'<div class="s lime">{top()}<h1 style="font-size:110px">Écrivez AVANT en message.</h1><p>Je vous envoie l{Q}avant/après de votre site, gratuitement, sous 24 h.</p><span class="pill">Lien en bio</span>',
]
for i,h in enumerate(SS,1): items.append((f's{i}',S,h+'</div>'))
only=sys.argv[1:]
render([x for x in items if not only or x[0] in only])
