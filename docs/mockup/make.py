#!/usr/bin/env python3
"""Makes the pantry mockups: one HTML per screen beside this file, from the base look (tokens.css, kit.css, icons.svg).
Run: python3 -I make.py <path to base/src/Base.Ui/Kit>. Made-up data only."""
import re, sys, pathlib

kit = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(__file__).resolve().parent
rel = __import__("os").path.relpath(kit, out)
icons = (kit / "icons.svg").read_text()

def ic(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#{name}"></use></svg>'

def sprite(used):
    syms = [m.group(0) for m in re.finditer(r'<symbol id="([^"]+)".*?</symbol>', icons, re.S) if m.group(1) in used]
    return '<svg class="sprite" width="0" height="0" aria-hidden="true">' + "".join(syms) + "</svg>"

APP_CSS = """
/* app css of pantry (mockup): only what the kit has no part for */
:root { --accent-color: #2f9e6b; }
.qa { display: flex; gap: var(--s2); align-items: center; }
.qa .search { flex: 1 1 auto; }
.qa .input { width: 100%; }
.sugg { margin-top: var(--s2); }
.amt { color: var(--text-2); font: 600 var(--text-s)/1.3 var(--font); font-variant-numeric: tabular-nums; }
.from { color: var(--accent-ink); }
.cartfold { opacity: .8; }
.got .rn { color: var(--text-2); text-decoration: line-through; }
.count { white-space: nowrap; }
.row-end .amt { min-width: 64px; text-align: right; }
.stack-gap { margin-top: var(--s3); }
.shopbar { display: flex; align-items: center; gap: var(--s3); }
.shopbar .grow { flex: 1 1 auto; }
.count { font: 400 var(--text-xl)/1 var(--font-head); letter-spacing: -0.03em; }
.big .row { min-height: 60px; }
.big .rn { font-size: var(--text-l); }
.shop-wide { display: grid; grid-template-columns: minmax(0, 1fr) 320px; gap: var(--s5); align-items: start; }
.side-panel.mock { position: fixed; }
.kv { display: grid; grid-template-columns: 110px 1fr; gap: var(--s2) var(--s3); font-size: var(--text-s); }
.kv dt { color: var(--text-2); }
.kv dd { margin: 0; }
.state-pick { display: flex; gap: var(--s1); }
"""

NAV = [("Liste", "list", "liste"), ("Einkaufen", "cart", "laden"), ("Vorrat", "house-loan", "vorrat")]

def shell(cur, title, sub, body, actions="", head_actions=""):
    nav = "".join(f'<a class="nav-item" href="#"{" aria-current=\"page\"" if k == cur else ""}>{ic(i)}<span>{n}</span></a>' for n, i, k in NAV)
    tabs = "".join(f'<a class="tab" href="#"{" aria-current=\"page\"" if k == cur else ""}><span class="tab-pill">{ic(i)}</span><span>{n}</span></a>' for n, i, k in NAV)
    tabs += f'<a class="tab" href="#"><span class="tab-pill">{ic("sliders")}</span><span>Einstellungen</span></a>'
    return f"""<div class="shell">
<aside class="side"><a class="brand" href="#"><span class="btile">{ic("cart")}</span><b>Pantry</b></a>
<nav class="nav">{nav}</nav>
<nav class="nav nav-foot"><a class="nav-item" href="#">{ic("sliders")}<span>Einstellungen</span></a><a class="person" href="#"><span class="avatar">A</span><span class="person-name">Alex</span></a></nav></aside>
<div class="shell-body">
<header class="shell-head"><a class="head-brand brand" href="#"><span class="btile">{ic("cart")}</span><b>Pantry</b></a><span class="grow"></span><a class="btn ghost icon-only" href="#" aria-label="Mitteilungen">{ic("bell")}</a><a class="person-button" href="#"><span class="avatar">A</span></a></header>
<main class="shell-main"><div class="page">
<div class="page-head"><div class="page-head-text"><h1 class="page-title">{title}</h1><p class="page-sub">{sub}</p></div><div class="page-actions">{head_actions}</div></div>
{body}
</div></main>
<div class="pill"><nav class="shell-tabs"><div class="tabs-scroll">{tabs}</div></nav>{actions}</div>
</div></div>"""

def row(name, sub, amt, done=False, sub_cls=""):
    t = "tick-button done" if done else "tick-button"
    return (f'<li><div class="row{" got" if done else ""}"><button class="{t}" type="button" aria-label="Abhaken">{ic("check")}</button>'
            f'<div class="g"><span class="rn">{name}</span><span class="rm {sub_cls}">{sub}</span></div><span class="row-end amt">{amt}</span></div></li>')

def group(title, rows):
    return f'<li class="grp"><h3 class="grp-title">{title}</h3><ul class="grp-rows">{"".join(rows)}</ul></li>'

LIST = [
    ("Obst &amp; Gemüse", [("Bananen", "Sam · vor 5 Min.", "6"), ("Zwiebeln", "für Lasagne · aus cook", "2", "from"), ("Tomaten", "für Lasagne · aus cook", "800 g", "from"), ("Zitronen", "Alex · gestern", "2")]),
    ("Kühlregal", [("Milch", "Vorrat: knapp", "2 l"), ("Mozzarella", "für Lasagne · aus cook", "2", "from"), ("Butter", "Sam · heute", "1")]),
    ("Brot &amp; Backwaren", [("Vollkornbrot", "Alex · heute", "1")]),
    ("Drogerie", [("Spülmittel", "Vorrat: leer", "1"), ("Zahnpasta", "Sam · vor 2 Tagen", "1")]),
]

def r(e):
    return row(e[0], e[1], e[2], sub_cls=e[3] if len(e) > 3 else "")

def screen_liste(panel):
    qa = (f'<form class="qa" role="search"><div class="search">{ic("plus")}<input class="input" type="search" placeholder="Was fehlt? (3 Milch)" aria-label="Hinzufügen"></div>'
          f'<button class="btn go" type="submit">Hinzufügen</button></form>'
          f'<div class="chips swipe sugg" role="group" aria-label="Vorschläge"><button class="chip">+ Eier</button><button class="chip">+ Joghurt</button>'
          f'<button class="chip">+ Kaffee</button><button class="chip">+ Äpfel</button><button class="chip">+ Nudeln</button></div>')
    groups = "".join(group(t, [r(e) for e in es]) for t, es in LIST)
    cart = group(f'Im Wagen · 2', [row("Haferflocken", "Sam · abgehakt", "1", True), row("Kaffee", "Sam · abgehakt", "500 g", True)])
    body = (f'<section class="card pad stack">{qa}</section>'
            f'<ul class="list v-group">{groups}</ul><ul class="list v-group cartfold">{cart}</ul>')
    if panel:
        body += f"""<aside class="side-panel mock" aria-label="Milch"><div class="side-panel-head"><span class="side-panel-title">Milch</span><button class="btn ghost icon-only" aria-label="Schließen">{ic("x")}</button></div>
<div class="side-panel-body stack"><dl class="kv"><dt>Menge</dt><dd>2 l</dd><dt>Gang</dt><dd>Kühlregal</dd><dt>Steht im Vorrat</dt><dd><span class="badge warn">{ic("alert")}knapp</span></dd><dt>Dazu gesetzt</dt><dd>vom Vorrat, heute 08:12</dd><dt>Zuletzt gekauft</dt><dd>vor 6 Tagen · 14 Mal</dd></dl>
<div class="field"><label for="n">Notiz</label><input class="input" id="n" value="laktosefrei"></div></div>
<div class="side-panel-foot cluster"><button class="btn go">Speichern</button><button class="btn dgo">{ic("trash")}Löschen</button></div></aside>"""
    acts = f'<div class="pill-act" role="region" aria-label="Liste">{ic("cart")}<span class="action-bar-text">12 offen</span><a class="btn go pill-add" href="#">{ic("cart")}<span>Einkaufen</span></a></div>'
    return shell("liste", "Einkaufsliste", "12 offen · zuletzt geändert von Sam vor 5 Min.", body, acts)

def screen_laden():
    order = [("Obst &amp; Gemüse", [("Tomaten", "800 g"), ("Zitronen", "2")]),
             ("Kühlregal", [("Milch", "2 l · laktosefrei"), ("Mozzarella", "2"), ("Butter", "1")]),
             ("Drogerie", [("Spülmittel", "1"), ("Zahnpasta", "1")])]
    def br(n, a, d=False):
        return (f'<li><div class="row{" got" if d else ""}"><button class="tick-button{" done" if d else ""}" type="button" aria-label="Abhaken">{ic("check")}</button>'
                f'<div class="g"><span class="rn">{n}</span></div><span class="row-end amt">{a}</span></div></li>')
    groups = "".join(group(t, [br(n, a) for n, a in es]) for t, es in order)
    cart = group("Im Wagen · 5", [br("Bananen", "6", True), br("Zwiebeln", "2", True), br("Vollkornbrot", "1", True), br("Haferflocken", "1", True), br("Kaffee", "500 g", True)])
    top = (f'<section class="card pad shopbar stack-gap"><span class="count">5 von 12</span><span class="grow"></span>'
           f'<span class="status-line">{ic("cloud")}Offline · 2 Haken warten</span></section>')
    body = f'{top}<ul class="list v-group big">{groups}</ul><ul class="list v-group big cartfold">{cart}</ul>'
    shopchips = '<div class="chips swipe" role="group" aria-label="Laden"><a class="chip on" href="#">Supermarkt</a><a class="chip" href="#">Discounter</a><a class="chip" href="#">Drogerie</a></div>'
    acts = f'<div class="pill-act" role="region" aria-label="Einkauf">{ic("check")}<span class="action-bar-text">Einkauf läuft</span><a class="btn go pill-add" href="#">{ic("check")}<span>Fertig</span></a></div>'
    return shell("laden", "Einkaufen", "Sortiert nach den Gängen des Ladens", shopchips + body, acts)

def screen_vorrat():
    # decision 3 of 2026-12-12: quantities with a minimum, and best-before dates with a warning
    def srow(n, qty, minq, date, state):
        badges = {"ok": "", "knapp": f'<span class="badge warn">{ic("alert")}knapp</span>', "leer": f'<span class="badge danger">{ic("x-circle")}leer</span>',
                  "ab": f'<span class="badge warn">{ic("clock")}{date}</span>'}
        b = badges[state]
        extra = f'<a class="btn ghost icon-only" href="#" aria-label="Auf die Liste" title="Auf die Liste">{ic("cart")}</a>' if state in ("knapp", "leer") else f'<a class="btn ghost icon-only" href="#" aria-label="Eins verbraucht" title="Eins verbraucht">{ic("minus")}</a>'
        sub = f"mind. {minq}" + (f" · MHD {date}" if date and state != "ab" else "")
        return f'<li><div class="row"><div class="g"><span class="rn">{n}</span><span class="rm">{sub}</span></div><span class="row-end"><span class="amt">{qty}</span>{b}{extra}</span></div></li>'
    groups = [("Kühlschrank", [("Milch", "1 l", "2 l", "", "knapp"), ("Joghurt", "4 Becher", "2", "läuft Fr ab", "ab"), ("Hackfleisch", "500 g", "–", "läuft morgen ab", "ab"), ("Eier", "10 Stück", "6", "22.12.", "ok"), ("Butter", "0", "1", "", "leer")]),
              ("Vorratsschrank", [("Nudeln", "3 Packungen", "2", "03/2027", "ok"), ("Reis", "1 kg", "500 g", "", "ok"), ("Tomaten, Dose", "2 Dosen", "4", "11/2027", "knapp"), ("Olivenöl", "0,2 l", "0,5 l", "", "knapp")]),
              ("Bad &amp; Putzen", [("Spülmittel", "0", "1", "", "leer"), ("Toilettenpapier", "16 Rollen", "8", "", "ok")])]
    soon = f'<div class="notice warn stack-gap" role="note">{ic("clock")}<div class="notice-text">2 Sachen laufen bald ab: Hackfleisch (morgen), Joghurt (Freitag).</div></div>'
    filt = '<div class="chips swipe" role="group" aria-label="Filter"><a class="chip on" href="#">Alles · 42</a><a class="chip" href="#">Knapp und leer · 5</a><a class="chip" href="#">Läuft bald ab · 2</a><a class="chip" href="#">Kühlschrank</a></div>'
    body = filt + soon + '<div class="page columns stack-gap">' + "".join(f'<section class="card pad stack"><h2 class="ct">{t}</h2><ul class="list">{"".join(srow(*e) for e in es)}</ul></section>' for t, es in groups) + "</div>"
    acts = f'<div class="pill-act" role="region" aria-label="Vorrat">{ic("house-loan")}<span class="action-bar-text">Vorrat</span><a class="btn go pill-add" href="#">{ic("plus")}<span>Neu im Vorrat</span></a></div>'
    return shell("vorrat", "Vorrat", "Was zu Hause ist · 5 knapp oder leer · 2 laufen bald ab", body, acts)

def page(name, html):
    used = set(re.findall(r'href="#([a-z0-9-]+)"', html))
    doc = f"""<!doctype html><html lang="de" data-scheme="light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>pantry mockup: {name}</title><link rel="stylesheet" href="{rel}/tokens.css"><link rel="stylesheet" href="{rel}/kit.css"><style>{APP_CSS}</style></head>
<body>{sprite(used)}{html}</body></html>"""
    (out / f"{name}.html").write_text(doc)

page("liste", screen_liste(False))
page("liste-panel", screen_liste(True))
page("laden", screen_laden())
page("vorrat", screen_vorrat())
print("ok")
