import os, json, requests, pandas as pd

try:
    import truststore; truststore.inject_into_ssl()
except ImportError:
    pass

os.chdir(r"E:\KEBAB_ORGANISER\Etape 1")


URL = "https://overpass-api.de/api/interpreter"
ENTETES = {"User-Agent": "SAE-IUT-Perpignan (projet etudiant)"}
requete = """
[out:json][timeout:90];
area["ref:INSEE"="75056"]["boundary"="administrative"]->.paris;
nwr["railway"="station"](area.paris);
out center tags;
"""
rep = requests.post(URL, data={"data": requete}, headers=ENTETES, timeout=120)
rep.raise_for_status()
json.dump(rep.json(), open("gares_brut.json", "w", encoding="utf-8"), ensure_ascii=False)   # on garde le brut

lignes = []
for e in rep.json()["elements"]:
    lat = e.get("lat") or e["center"]["lat"]
    lon = e.get("lon") or e["center"]["lon"]
    t = e.get("tags", {})
    lignes.append({"nom": t.get("name"), "type": t.get("station") or t.get("train") or "",
                   "reseau": t.get("network"), "lat": lat, "lon": lon})
df = pd.DataFrame(lignes)
df.to_csv("gares_brut.csv", index=False, sep=";", encoding="utf-8-sig")
print(len(df), "stations")
print(df["type"].value_counts())
print(df[df["nom"].fillna("").str.contains("Gare|Nord|Est|Lyon|Austerlitz|Montparnasse|Lazare|Bercy", case=False)]
      [["nom", "type", "lat", "lon"]].to_string())