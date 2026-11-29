#!/usr/bin/env python3
"""Curs «Quan el món et preocupa» (bloc `mon`) · 27 rutes des de miradors de Catalunya Nord (rutes 6001–6028; la 6013 es va descartar).
Llegeix tools/miradors_catalunya_nord.tsv (extret de l'Inventari de miradors i de «Rutes per ciutat i curs»).
Crea la pàgina de territori data/catalunya-nord.json (un grup per mapa de My Maps, una secció per municipi), l'afegeix a data/site.json › territories
i afegeix els municipis a data/comarques.json (província «Catalunya Nord»). Es pot tornar a executar.
Comarques assignades de memòria i ll/z dels mapes aproximats (centre de la comarca): cal revisar-ho."""
import csv, json, re, unicodedata
from collections import OrderedDict, defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader((ROOT / "tools/miradors_catalunya_nord.tsv").open(encoding="utf-8"), delimiter="\t"))
RENAME = {"Oceja": "Osseja"}
COM = {"Cerdanya": ("Dorres; Osseja; Santa Llocaia; Sallagosa; Llo; Sant Pere dels Forcats", (42.45, 2.05)), "Conflent": ("Castell de Vernet", (42.6, 2.3)),
       "Vallespir": ("Prats de Molló i la Presta; la Menera; Serrallonga; Sant Llorenç de Cerdans; Montboló; els Banys d'Arles i Palaldà; Ceret; Morellàs i les Illes", (42.45, 2.8)),
       "Albera i Costa Vermella": ("la Roca d'Albera; Argelers; Portvendres; Banyuls de la Marenda", (42.5, 3.05))}
M2C = {m: (c, xy) for c, (ms, xy) in COM.items() for m in ms.split("; ")}
PROV = "Catalunya Nord"
km = lambda k: f"{float(str(k).replace(',', '.')):.2f}".replace(".", ",")
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()).strip("-")
for r in rows:
    r["mun"] = RENAME.get(r["mun"], r["mun"]); r["n"] = int(r["n"])
    r["com"], r["xy"] = M2C[r["mun"]]
NOTICE = {"title": "Accessibilitat i seguretat", "html": [
    "Els traçats estan reconstruïts sobre OpenStreetMap a partir de la ubicació de cada mirador i no s'han revisat a peu: són orientatius. "
    "Els temps són aproximats, caminant a un ritme tranquil i amb pauses per descansar. Alguns camins tenen escales o pendents i no són adaptats per a cadires de rodes ni cotxets. "
    "Camina amb atenció al trànsit i a l'estat dels camins.",
    "El mirador és només el punt de referència del recorregut. Més informació a <a href=\"https://elarasocial.com/\" target=\"_blank\" rel=\"noopener\">elarasocial.com</a>."]}


def route(r):
    d = {"n": r["n"], "name": r["name"], "start": "Inici i final: " + r["name"],
         "info": f'{km(r["km"])} km · {r["caminar"]} min caminant · {r["pausas"]} min amb pauses · {"circular" if r["tipo"] == "circular" else "anada i tornada"}',
         "wikiloc": "https://www.wikiloc.com/wikiloc/view.do?id=" + r["wikiloc"]}
    notes = []
    if r["sin_nombre"]: notes.append("El mirador no té nom a l'IGN.")
    if r["dist_osm"]: notes.append(f"El mirador és a uns {r['dist_osm']} m del camí més proper a OSM.")
    if notes: d["note"] = " ".join(notes)
    return d


def titol(muns):
    if len(muns) <= 2: return " i ".join(muns)
    rest = len(muns) - 2
    return f"{muns[0]}, {muns[1]} i {rest} {'municipi' if rest == 1 else 'municipis'} més"


by_map = defaultdict(list)
for r in sorted(rows, key=lambda r: r["n"]): by_map[r["mid"]].append(r)


def map_meta(mid):
    rs = by_map[mid]; la = [r["xy"][0] for r in rs]; lo = [r["xy"][1] for r in rs]
    span = max(max(la) - min(la), (max(lo) - min(lo)) * 0.75)
    z = 8
    for lim, zz in ((0.16, 11), (0.32, 10), (0.64, 9)):
        if span < lim: z = zz; break
    muns = list(OrderedDict.fromkeys(r["mun"] for r in rs))
    return {"mid": mid, "ll": f"{(max(la) + min(la)) / 2:.4f},{(max(lo) + min(lo)) / 2:.4f}", "z": z,
            "title": f"{titol(muns)} · miradors", "label": f"Mapa de miradors · {len(rs)} rutes"}


used, groups = set(), []
for mid in sorted(by_map, key=lambda m: by_map[m][0]["n"]):
    secs = OrderedDict()
    for r in by_map[mid]: secs.setdefault(r["mun"], []).append(r)
    sections = []
    for mun, srs in secs.items():
        base = f"{slug(mun)}-miradors"
        sec = {"title": mun, "id": base + ("-" + mid[:6].lower() if base in used else ""), "routes": [route(x) for x in srs]}
        if base in used: sec["route_prefix"] = base; sec["nav"] = f"{mun} (miradors, mapa {mid[:6]})"
        used.add(base); sections.append(sec)
    groups.append({"id": "quan-el-mon-miradors-" + mid[:6].lower(), "title": titol(list(secs)), "maps": [map_meta(mid)], "sections": sections})
n = len(rows); kms = [float(str(r["km"]).replace(",", ".")) for r in rows]
ida = sum(1 for r in rows if r["tipo"] != "circular")
text = (f"{n} rutes curtes (de {km(min(kms))} a {km(max(kms))} km) que surten d'un mirador. Mira el món des d'on ets, escolta l'àudio, camina i torna al mateix lloc, "
        "però des d'un lloc intern diferent, amb una mirada diferent. Els traçats estan reconstruïts sobre OpenStreetMap i encara no s'han revisat a peu: revisa l'estat del camí abans d'anar-hi."
        + (" Algunes són d'anada i tornada, no circulars; la fitxa de cada ruta ho diu." if ida else ""))
nmun = len({r["mun"] for r in rows})
d = {"slug": "catalunya-nord", "name": "Catalunya Nord", "kind": "territory", "title": "Caminar per Catalunya Nord", "region": "Catalunya Nord (Estat francès)",
     "summary": f"{n} rutes des de miradors en {nmun} municipis.", "intro": "Rutes a peu per fer el temps de reflexió de cada passa, des de miradors.",
     "zones": {"by": "section", "label": "Vés directament al teu poble", "placeholder": "Tria un poble", "back": "Canvia de poble"},
     "blocks": [{"course": "mon", "text": text, "summary": f"{n} rutes des de miradors", "notice": NOTICE, "groups": groups}]}
(ROOT / "data/catalunya-nord.json").write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
sp = ROOT / "data/site.json"; st = sp.read_text(encoding="utf-8")
if '"slug": "catalunya-nord"' not in st:
    a = st.index('"territories": ['); a = st.index("\n  ]", a)
    line = ',\n    {"slug": "catalunya-nord", "name": "Catalunya Nord", "region": "Cerdanya, Conflent, Vallespir, Albera i Costa Vermella", "icon": "globe"}'
    st = st[:a] + line + st[a:]; sp.write_text(st, encoding="utf-8")
cp = ROOT / "data/comarques.json"; com = json.loads(cp.read_text(encoding="utf-8"))
for r in rows: com[r["mun"]] = [r["com"], PROV]
cp.write_text("{\n" + ",\n".join(f"  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" for k, v in com.items()) + "\n}\n", encoding="utf-8")
print(n, "rutes;", len(groups), "mapes;", nmun, "municipis")
