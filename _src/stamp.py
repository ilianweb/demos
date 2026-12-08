#!/usr/bin/env python3
"""Ajoute ?v=<empreinte> aux liens vers /_lib/*.css et *.js dans toutes les pages,
pour que les téléphones ne gardent jamais une ancienne version en cache."""
import hashlib, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
v = {p.name: hashlib.sha1(p.read_bytes()).hexdigest()[:10] for p in (ROOT / "_lib").glob("*.*")}
pat = re.compile(r'(/_lib/([\w.-]+\.(?:css|js)))(\?v=[0-9a-f]+)?')
n = 0
for page in ROOT.rglob("*.html"):
    if "_src" in page.parts or "node_modules" in page.parts: continue
    s = page.read_text(encoding="utf-8")
    t = pat.sub(lambda m: f"{m.group(1)}?v={v.get(m.group(2), '0')}", s)
    if t != s: page.write_text(t, encoding="utf-8"); n += 1
print("pages mises à jour :", n)
