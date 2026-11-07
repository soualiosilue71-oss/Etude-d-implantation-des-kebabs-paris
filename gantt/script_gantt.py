# -*- coding: utf-8 -*-
"""
Diagramme de Gantt previsionnel de la SAE, mis a jour le 4 novembre 2026.
30 h = 14 tranches de 2 h de travail + 2 h de soutenance.
Modifier le tableau TACHES ci-dessous, relancer, et gantt_sae.png / .pdf sont refaits.
"""
from datetime import date
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch

DOSSIER = Path(__file__).resolve().parent
DEBUT, FIN = date(2026, 9, 14), date(2026, 12, 13)
SOUTENANCE = date(2026, 12, 12)
AUJOURDHUI = date(2026, 11, 4)

S, E, G = "Silue", "Pampa", "Groupe"
COULEURS = {S: "#2a6fb0", E: "#e08a24", G: "#5a9a6b"}

# S1 = semaine du lundi 14 septembre 2026 ; S13 = semaine du 7 décembre.
# (etape, tache, responsable, debut, fin, tranches de 2 h)
TACHES = [
    ("Étape 1 – Cadrage et collecte", "Cadrage, périmètre, bibliographie", E, date(2026, 9, 15), date(2026, 10, 11), 1),
    ("Étape 1 – Cadrage et collecte", "Collecte OSM + kebab-frites, nettoyage, géocodage", S, date(2026, 10, 12), date(2026, 11, 4), 1),
    ("Étape 1 – Cadrage et collecte", "Fusion, contrôle manuel, mini-rapport", S, date(2026, 11, 2), date(2026, 11, 10), 1),
    ("Étape 2 – Exploration spatiale", "Cartes, grille de 200 m, densité, constats", S, date(2026, 11, 5), date(2026, 11, 16), 2),
    ("Étape 3 – Croisement Insee", "Données Insee (Filosofi) et jointure aux carreaux", E, date(2026, 11, 5), date(2026, 11, 18), 1),
    ("Étape 3 – Croisement Insee", "Corrélations et tests statistiques", S, date(2026, 11, 16), date(2026, 11, 24), 1),
    ("Étape 4 – Modélisation", "Modèle explicatif (régression / forêt aléatoire)", E, date(2026, 11, 18), date(2026, 11, 29), 1),
    ("Étape 4 – Modélisation", "Évaluation et interprétation", S, date(2026, 11, 25), date(2026, 12, 1), 1),
    ("Étape 5 – Restitution", "Rédaction du rapport (Quarto)", S, date(2026, 11, 23), date(2026, 12, 6), 2),
    ("Étape 5 – Restitution", "Cartes thématiques et dashboard", S, date(2026, 11, 25), date(2026, 12, 8), 1),
    ("Étape 5 – Restitution", "Relecture et annexes", E, date(2026, 12, 1), date(2026, 12, 9), 1),
    ("Soutenance", "Préparation de la soutenance (15 min)", G, date(2026, 12, 7), date(2026, 12, 11), 1),
]
assert sum(t[5] for t in TACHES) == 14  # 28 h + 2 h de soutenance = 30 h
heures = {q: sum(t[5] for t in TACHES if t[2] == q) * 2 for q in (S, E, G)}

n = len(TACHES)
fig, ax = plt.subplots(figsize=(14, 7))
x0, x1 = mdates.date2num(DEBUT), mdates.date2num(FIN)

# Bandes alternees par etape
etapes, debut_bloc = [], 0
for i, t in enumerate(TACHES + [("fin", "", "", None, None, 0)]):
    if i == n or t[0] != TACHES[debut_bloc][0]:
        etapes.append((TACHES[debut_bloc][0], debut_bloc, i - 1))
        debut_bloc = i
for k, (nom, a, b) in enumerate(etapes):
    ya, yb = n - 1 - b - 0.5, n - 1 - a + 0.5
    ax.axhspan(ya, yb, color="#f3f5f8" if k % 2 == 0 else "white", zorder=0)

for i, (etape, nom, qui, d1, d2, tr) in enumerate(TACHES):
    y = n - 1 - i
    gauche, largeur = mdates.date2num(d1), (d2 - d1).days + 1
    ax.add_patch(FancyBboxPatch((gauche, y - 0.28), largeur, 0.56,
                                boxstyle="round,pad=0,rounding_size=0.25",
                                mutation_aspect=1 / 3.2, fc=COULEURS[qui], ec="none", zorder=3))
    ax.text(gauche + largeur / 2, y, f"{tr * 2} h", color="white", ha="center", va="center",
            fontsize=8.5, fontweight="bold", zorder=4)

ax.set_yticks(range(n))
ax.set_yticklabels([f"{t[1]}" for t in TACHES][::-1], fontsize=9)

# Noms d'etape a gauche (coordonnees : x en figure, y en donnees)
import matplotlib.transforms as mtransforms
tr_etape = mtransforms.blended_transform_factory(fig.transFigure, ax.transData)
for nom, a, b in etapes:
    ax.text(0.008, n - 1 - (a + b) / 2, nom.replace(" – ", "\n"), transform=tr_etape, ha="left",
            va="center", fontsize=9.5, fontweight="bold", color="#222")

ax.axvline(mdates.date2num(AUJOURDHUI), color="#555", lw=1.2, ls="--", zorder=5)
ax.text(mdates.date2num(AUJOURDHUI) + 0.8, n - 0.45, "4 nov. (S8)", fontsize=8.5, color="#555", va="top")
ax.plot(mdates.date2num(SOUTENANCE), -0.75, marker="D", ms=10, color="#b02a2a", clip_on=False, zorder=6)
ax.text(mdates.date2num(SOUTENANCE) - 1.5, -0.75, "Soutenance sam. 12 déc. (S13), 2 h", ha="right",
        va="center", fontsize=9, color="#b02a2a", fontweight="bold")

ax.set_xlim(x0, x1)
ax.set_ylim(-1.1, n - 0.4)
ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=mdates.MO))
ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"S{int((v - x0) // 7) + 1}"))
ax.xaxis.tick_top()
plt.setp(ax.get_xticklabels(), fontsize=8)
ax.grid(axis="x", color="#dde1e6", zorder=1)
ax.tick_params(axis="y", length=0)
for s in ax.spines.values():
    s.set_visible(False)

leg = [Patch(color=COULEURS[q], label=f"{q} : {heures[q]} h") for q in (S, E, G)]
ax.legend(handles=leg, loc="lower left", bbox_to_anchor=(0.0, -0.085), ncol=3, frameon=False, fontsize=9)
fig.suptitle("SAE – Implantation des kebabs à Paris : diagramme de Gantt (mis à jour le 4 novembre 2026)",
             x=0.01, ha="left", fontsize=12)
fig.subplots_adjust(left=0.40, right=0.99, top=0.88, bottom=0.08)
fig.savefig(DOSSIER / "gantt_sae.png", dpi=200)
fig.savefig(DOSSIER / "gantt_sae.pdf")
print("Heures :", heures, "| total", sum(heures.values()) + 2, "h avec la soutenance")

# ---------------------------------------------------------------- Version Excel
try:
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
except ImportError:
    print("openpyxl absent : le fichier Excel n'est pas créé (pip install openpyxl).")
else:
    wb = Workbook()
    ws = wb.active
    ws.title = "Gantt"
    nb_semaines = (FIN - DEBUT).days // 7 + 1
    entetes = ["Étape", "Tâche", "Responsable", "Heures", "Début", "Fin"] + [f"S{k + 1}" for k in range(nb_semaines)]
    ws.append(entetes)
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="333F50")
        c.alignment = Alignment(horizontal="center", vertical="center")
    ws.append(["", "Semaine du lundi →", "", "", "", ""] +
              [(DEBUT.fromordinal(DEBUT.toordinal() + 7 * k)).strftime("%d/%m") for k in range(nb_semaines)])
    for c in ws[2]:
        c.font = Font(italic=True, size=9, color="555555")
        c.alignment = Alignment(horizontal="center")
    for etape, nom, qui, d1, d2, tr in TACHES:
        ligne = [etape, nom, qui, tr * 2, d1.strftime("%d/%m/%Y"), d2.strftime("%d/%m/%Y")] + [""] * nb_semaines
        ws.append(ligne)
        r = ws.max_row
        k1, k2 = (d1 - DEBUT).days // 7, (d2 - DEBUT).days // 7
        for k in range(k1, k2 + 1):
            cell = ws.cell(row=r, column=7 + k)
            cell.fill = PatternFill("solid", fgColor=COULEURS[qui].lstrip("#"))
        ws.cell(row=r, column=7 + k1).value = f"{tr * 2} h"
        ws.cell(row=r, column=7 + k1).font = Font(bold=True, color="FFFFFF", size=9)
    # Soutenance
    ligne = ["Soutenance", "Soutenance orale (15 min + questions)", "Groupe", 2, "12/12/2026", "12/12/2026"] + [""] * nb_semaines
    ws.append(ligne)
    r = ws.max_row
    k = (SOUTENANCE - DEBUT).days // 7
    ws.cell(row=r, column=7 + k).fill = PatternFill("solid", fgColor="B02A2A")
    ws.cell(row=r, column=7 + k).value = "2 h"
    ws.cell(row=r, column=7 + k).font = Font(bold=True, color="FFFFFF", size=9)
    # Totaux et legende
    ws.append([])
    ws.append(["Total", "", "", sum(t[5] for t in TACHES) * 2 + 2])
    for q in (S, E, G):
        ws.append(["", f"Heures {q}", "", heures[q]])
        ws.cell(row=ws.max_row, column=3).fill = PatternFill("solid", fgColor=COULEURS[q].lstrip("#"))
    ws.append(["", "S8 = semaine du 4 novembre 2026 (date de mise à jour). Soutenance : samedi 12 décembre (S13)."])
    for col, largeur in zip("ABCDEF", (30, 52, 13, 8, 12, 12)):
        ws.column_dimensions[col].width = largeur
    for k in range(nb_semaines):
        ws.column_dimensions[get_column_letter(7 + k)].width = 6.5
    ws.freeze_panes = "G3"
    wb.save(DOSSIER / "gantt_sae.xlsx")
    print("Excel écrit : gantt_sae.xlsx")
