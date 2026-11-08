# -*- coding: utf-8 -*-
"""
SAE - Mener une etude (kebabs a Paris)
Carte interactive des carreaux Insee de 200 m a Paris

Entree  : ../donnee/donnee/insee/donnee traiter/carreaux_paris_200m.csv
Sortie  : carte_insee_paris.html (dans ce dossier ; s'ouvre par double-clic
          dans un navigateur, connexion Internet necessaire pour le fond de
          carte et la bibliotheque Leaflet)

Chaque carreau est redessine comme un carre de 200 m : ses 4 coins
(centre +/- 100 m en EPSG:3035) sont convertis en longitude/latitude.
La couleur depend de la variable choisie dans le menu, en 5 classes de meme
effectif (quintiles). Aucune donnee n'est modifiee.

N'utilise que des modules fournis avec Python.
"""

import csv
import json
import math
import os
import statistics
from datetime import date

DOSSIER = os.path.dirname(os.path.abspath(__file__))
ENTREE = os.path.join(DOSSIER, "..", "donnee", "donnee", "insee", "donnee traiter", "carreaux_paris_200m.csv")
SORTIE = os.path.join(DOSSIER, "carte_insee_paris.html")

DEMI_COTE = 100            # metres
POP_MIN_TAUX = 20          # en dessous, les taux sont affiches en gris (trop instables)
VARIABLES = {              # colonne : (libelle, unite)
    "ind": ("Population (habitants)", ""),
    "niveau_vie_moyen": ("Niveau de vie moyen (euros par an)", " €"),
    "taux_pauvrete": ("Taux de pauvreté des ménages", "%"),
    "part_moins_25": ("Part des moins de 25 ans", "%"),
    "part_log_soc": ("Logements sociaux par ménage", "%"),
}
# Palette sequentielle "viridis" (lisible par les daltoniens), du plus faible au plus fort
COULEURS = ["#fde725", "#5ec962", "#21918c", "#3b528b", "#440154"]

# ---------------------------------------------------------------- projection LAEA inverse
# EPSG:3035, ellipsoide GRS80 (memes formules que script_nettoyage_insee.py)
A, F = 6378137.0, 1 / 298.257222101
E2 = 2 * F - F * F
E = math.sqrt(E2)
PHI0, LAM0 = math.radians(52), math.radians(10)
FE, FN = 4321000.0, 3210000.0


def _q(phi):
    s = math.sin(phi)
    return (1 - E2) * (s / (1 - E2 * s * s) - (1 / (2 * E)) * math.log((1 - E * s) / (1 + E * s)))


QP = _q(math.pi / 2)
BETA0 = math.asin(_q(PHI0) / QP)
RQ = A * math.sqrt(QP / 2)
D = A * (math.cos(PHI0) / math.sqrt(1 - E2 * math.sin(PHI0) ** 2)) / (RQ * math.cos(BETA0))


def depuis_3035(x, y):
    dx, dy = x - FE, y - FN
    rho = math.sqrt((dx / D) ** 2 + (D * dy) ** 2)
    c = 2 * math.asin(rho / (2 * RQ))
    beta = math.asin(math.cos(c) * math.sin(BETA0) + (D * dy * math.sin(c) * math.cos(BETA0)) / rho)
    lam = LAM0 + math.atan2(dx * math.sin(c),
                            D * rho * math.cos(BETA0) * math.cos(c) - D * D * dy * math.sin(BETA0) * math.sin(c))
    e4, e6 = E2 * E2, E2 ** 3
    phi = (beta + (E2 / 3 + 31 * e4 / 180 + 517 * e6 / 5040) * math.sin(2 * beta)
           + (23 * e4 / 360 + 251 * e6 / 3780) * math.sin(4 * beta)
           + (761 * e6 / 45360) * math.sin(6 * beta))
    return math.degrees(lam), math.degrees(phi)


# ---------------------------------------------------------------- lecture
with open(ENTREE, encoding="utf-8-sig", newline="") as f:
    carreaux = list(csv.DictReader(f, delimiter=";"))


def valeur(c, var):
    """Valeur affichee, ou None (gris) si vide ou population trop faible pour un taux."""
    if c[var] == "":
        return None
    if var != "ind" and float(c["ind"]) < POP_MIN_TAUX:
        return None
    return float(c[var])


elements = []
for c in carreaux:
    x, y = float(c["x_3035"]), float(c["y_3035"])
    coins = [depuis_3035(x + dx, y + dy) for dx, dy in
             [(-DEMI_COTE, -DEMI_COTE), (DEMI_COTE, -DEMI_COTE), (DEMI_COTE, DEMI_COTE), (-DEMI_COTE, DEMI_COTE)]]
    elements.append({
        "id": c["idcar_200m"],
        "coins": [[round(lat, 6), round(lon, 6)] for lon, lat in coins],
        "communes": c["lcog_geo"],
        "a_cheval": c["a_cheval"] == "1",
        "estime": c["valeurs_estimees"] == "1",
        "ind": float(c["ind"]), "men": float(c["men"]),
        "v": {var: valeur(c, var) for var in VARIABLES},
    })

# ---------------------------------------------------------------- classes (quintiles)
classes, resume = {}, {}
for var in VARIABLES:
    vals = sorted(e["v"][var] for e in elements if e["v"][var] is not None)
    classes[var] = statistics.quantiles(vals, n=5)          # 4 seuils
    resume[var] = (len(vals), vals[0], statistics.median(vals), vals[-1])

# ---------------------------------------------------------------- controle
lats = [p[0] for e in elements for p in e["coins"]]
lons = [p[1] for e in elements for p in e["coins"]]
hors = sum(1 for e in elements
           if not all(48.80 <= p[0] <= 48.91 and 2.22 <= p[1] <= 2.48 for p in e["coins"]))

# ---------------------------------------------------------------- page HTML
PAGE = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Carreaux Insee de 200 m à Paris</title>
<link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">
<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<style>
  html, body { margin: 0; height: 100%; font-family: Arial, sans-serif; }
  #carte { position: absolute; top: 0; bottom: 0; left: 0; right: 0; }
  .panneau { background: #fff; padding: 10px 12px; border-radius: 6px;
             box-shadow: 0 1px 5px rgba(0,0,0,.3); font-size: 13px; max-width: 300px; }
  .panneau h1 { font-size: 15px; margin: 0 0 6px; }
  .panneau select { width: 100%; margin: 4px 0 8px; font-size: 13px; }
  .ligne { display: flex; align-items: center; margin: 2px 0; }
  .case { width: 18px; height: 12px; margin-right: 6px; border: 1px solid #888; }
  .source { color: #555; font-size: 11px; margin-top: 6px; }
</style>
</head>
<body>
<div id="carte"></div>
<script>
const CARREAUX = __DONNEES__;
const VARIABLES = __VARIABLES__;
const CLASSES = __CLASSES__;
const COULEURS = __COULEURS__;
const POP_MIN_TAUX = __POP_MIN__;
const GRIS = "#bdbdbd";

const carte = L.map("carte").setView([48.857, 2.347], 12);
// Fond "Plan IGN" de la Geoplateforme (service public, sans cle, Licence Ouverte) :
// il accepte une page ouverte en fichier local (double-clic)
L.tileLayer("https://data.geopf.fr/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=GEOGRAPHICALGRIDSYSTEMS.PLANIGNV2&STYLE=normal&TILEMATRIXSET=PM&FORMAT=image/png&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}", {
  maxZoom: 19, opacity: 0.6,
  attribution: "Fond : Plan IGN, © IGN Géoplateforme | Données : Insee, Filosofi 2021, carreaux de 200 m, Licence Ouverte"
}).addTo(carte);

let variable = "ind";
function couleur(v) {
  if (v === null) return GRIS;
  const s = CLASSES[variable];
  let i = 0; while (i < s.length && v > s[i]) i++;
  return COULEURS[i];
}
function texte(var_, v) {
  if (v === null || v === undefined) return "–";
  const u = VARIABLES[var_][1];
  if (u === "%") return (v * 100).toFixed(1) + " %";
  return Math.round(v).toLocaleString("fr-FR") + u;
}

const couche = L.layerGroup().addTo(carte);
const polygones = CARREAUX.map(c => {
  const p = L.polygon(c.coins, { weight: 0.3, color: "#666", fillOpacity: 0.7 });
  let html = "<b>" + c.id + "</b><br>Communes : " + c.communes +
             (c.a_cheval ? " (à cheval sur une commune voisine)" : "") +
             (c.estime ? "<br><i>Valeurs estimées par l'Insee (secret statistique)</i>" : "") +
             "<br>Habitants : " + texte("ind", c.ind) + "<br>Ménages : " + texte("ind", c.men) + "<hr style='margin:4px 0'>";
  for (const k in VARIABLES) html += VARIABLES[k][0] + " : " + texte(k, c.v[k]) + "<br>";
  p.bindPopup(html);
  p.addTo(couche);
  return p;
});

function dessiner() {
  const cheval = document.getElementById("cheval").checked;
  const estime = document.getElementById("estime").checked;
  CARREAUX.forEach((c, i) => {
    let style = { fillColor: couleur(c.v[variable]), weight: 0.3, color: "#666", dashArray: null };
    if (cheval && c.a_cheval) { style.color = "#d95f02"; style.weight = 2; }
    if (estime && c.estime) { style.color = "#000"; style.weight = 1.5; style.dashArray = "3 3"; }
    polygones[i].setStyle(style);
  });
  const s = CLASSES[variable];
  const bornes = [null, ...s, null];
  let l = "";
  for (let i = 0; i < COULEURS.length; i++) {
    const a = bornes[i] === null ? "moins de " + texte(variable, s[0]) :
              (bornes[i + 1] === null ? "plus de " + texte(variable, s[s.length - 1]) :
               texte(variable, bornes[i]) + " à " + texte(variable, bornes[i + 1]));
    l += "<div class='ligne'><span class='case' style='background:" + COULEURS[i] + "'></span>" + a + "</div>";
  }
  l += "<div class='ligne'><span class='case' style='background:" + GRIS + "'></span>" +
       (variable === "ind" ? "valeur absente" : "moins de " + POP_MIN_TAUX + " habitants ou valeur absente") + "</div>";
  document.getElementById("legende").innerHTML = l;
}

const panneau = L.control({ position: "topright" });
panneau.onAdd = function () {
  const d = L.DomUtil.create("div", "panneau");
  let options = "";
  for (const k in VARIABLES) options += "<option value='" + k + "'>" + VARIABLES[k][0] + "</option>";
  d.innerHTML = "<h1>Carreaux Insee de 200 m à Paris</h1>" +
    "<select id='variable'>" + options + "</select>" +
    "<div id='legende'></div>" +
    "<label><input type='checkbox' id='cheval'> Contour orange : carreaux à cheval sur une commune voisine</label><br>" +
    "<label><input type='checkbox' id='estime'> Contour pointillé : valeurs estimées (secret statistique)</label>" +
    "<div class='source'>Classes : 5 groupes de même effectif (quintiles).<br>" +
    "Source : Insee, Filosofi 2021, données au carreau de 200 m, Licence Ouverte. " +
    "2 170 carreaux habités touchant Paris. Carte produite le __DATE__.</div>";
  L.DomEvent.disableClickPropagation(d);
  return d;
};
panneau.addTo(carte);
document.getElementById("variable").addEventListener("change", e => { variable = e.target.value; dessiner(); });
document.getElementById("cheval").addEventListener("change", dessiner);
document.getElementById("estime").addEventListener("change", dessiner);
dessiner();
</script>
</body>
</html>
"""

page = (PAGE.replace("__DONNEES__", json.dumps(elements, ensure_ascii=False, separators=(",", ":")))
            .replace("__VARIABLES__", json.dumps(VARIABLES, ensure_ascii=False))
            .replace("__CLASSES__", json.dumps(classes))
            .replace("__COULEURS__", json.dumps(COULEURS))
            .replace("__POP_MIN__", str(POP_MIN_TAUX))
            .replace("__DATE__", date.today().strftime("%d/%m/%Y")))
with open(SORTIE, "w", encoding="utf-8") as f:
    f.write(page)

# ---------------------------------------------------------------- bilan
print("carte_insee_paris.html :", len(elements), "carreaux,", os.path.getsize(SORTIE), "octets")
print("Carreaux dont un coin sort du rectangle de Paris :", hors)
for var, (n, mini, med, maxi) in resume.items():
    print(f"  {var} : {n} carreaux colores | min {mini:.4g} | mediane {med:.4g} | max {maxi:.4g}")
