# -*- coding: utf-8 -*-
# Verification des valeurs prises en compte par la macro
# (meme lecture que la macro : normalisation + alias +
#  valeur du CSV = prioritaire, sinon defaut interne).
#
# Utilisation dans la CONSOLE Python de FreeCAD
# (Vue -> Panneaux -> Console Python), UNE SEULE LIGNE :
#
#   exec(open(r"C:\Users\mm\Desktop\ESSAI 3D\verif_params.py", encoding="utf-8").read())
#
# ou en dehors de FreeCAD : python verif_params.py
import os

try:
    DOSSIER = os.path.dirname(os.path.abspath(__file__))
except NameError:
    DOSSIER = r"C:\Users\mm\Desktop\ESSAI 3D"
CHEMIN = os.path.join(DOSSIER, "plateforme.csv")

# Defauts internes de la macro (v43)
DEFAUTS = {
    "Longueur": 4000.0,
    "Largeur": 2000.0,
    "HauteurPoteau": 3000.0,
    "PasSolives": 800.0,
    "Porteuses": 2.0,
    "PasPoteaux": 2000.0,
    "NbPoteaux": 0.0,
    "Module": 50.0,
    "Jeu": 6.0,
    "PoteauLarg": 80.0,
    "SoliveHaut": 300.0,
    "SoliveLarg": 60.0,
    "Epaisseur": 3.0,
    "PlatineEp": 8.0,
    "PlatineSolLarg": 200.0,
    "PlatineHautLg": 450.0,
    "PlatineHautHt": 300.0,
    "EquerreLg": 280.0,
    "VisDiam": 12.0,
    "BacHaut": 42.0,
    "BacLargUtile": 828.0,
    "BacEp": 0.75,
    "BacPasNervure": 207.0,
    "BacLargNervInf": 146.0,
    "BacLargNervSup": 107.0,
    "BacLgMax": 6000.0,
    "BacRecouv": 100.0,
    "BacRecouvCote": 30.0,
    "DalleEp": 22.0,
    "DalleLg": 2042.0,
    "DalleLarg": 951.0,
    "GardeCorps": 0.0,
    "GCEntraxeMax": 1500.0,
    "GCHautLisse": 1000.0,
    "GCSousLisse": 500.0,
    "GCPlintheHaut": 100.0,
    "BarriereEcluse": 0.0,
    "BarriereLarg": 1300.0,
    "BarriereHaut": 1100.0,
    "BarrierePos1": 0.0,
    "BarriereCote1": 0.0,
    "BarrierePos2": 0.0,
    "BarriereCote2": 0.0,
    "BarrierePos3": 0.0,
    "BarriereCote3": 0.0,
    "EscalierType": 0.0,
    "EscalierCote": 3.0,
    "EscalierPos": 0.0,
    "EscalierSens": 0.0,
    "EscalierX": 0.0,
    "EscalierY": 0.0,
    "EscalierLarg": 800.0,
    "EscalierGiron": 250.0,
    "EscalierMarcheHaut": 205.0,
    "TremieEchappee": 2000.0,
    "PalierLg": 2000.0,
    "PalierLarg": 1200.0,
    "Palier": 1.0,
    "NomenclatureGroupee": 1.0,
    "DxfExclure": "VIS",
}

# Alias acceptes par la macro (synonymes)
ALIAS = {
    "equerrehaut": "equerrelg",
    "equerrelong": "equerrelg",
    "poteauxparligne": "nbpoteaux",
    "poteaux": "nbpoteaux",
    "hauteurbac": "bachaut",
    "hauteurbacacier": "bachaut",
    "epaisseurbac": "bacep",
    "largeuruilebac": "baclargutile",
    "largeurutilebac": "baclargutile",
    "pasnervuresbac": "bacpasnervure",
    "recouvrementbac": "bacrecouv",
    "recouvrementcotebac": "bacrecouvcote",
    "recouvrementlateralbac": "bacrecouvcote",
    "jointbac": "bacrecouvcote",
    "longueurmaxbac": "baclgmax",
    "hauteurdalle": "dalleep",
    "epaisseurdalle": "dalleep",
    "longueurdalle": "dallelg",
    "largeurdalle": "dallelarg",
}

def normaliser(cle):
    return (cle.strip().lower()
            .replace(" ", "").replace("_", "")
            .replace("-", ""))

effectif = dict(DEFAUTS)
csv_keys, inconnues = [], []
for num, ligne in enumerate(open(CHEMIN, encoding="utf-8", errors="ignore")):
    ligne = ligne.strip()
    if not ligne or ligne.startswith("#") or ligne.startswith("//"):
        continue
    if len(ligne) > 1 and ligne[0] == '"' and ligne[-1] == '"':
        ligne = ligne[1:-1].strip()
    parts = ligne.split(";")
    if len(parts) < 2:
        print("Ligne %d ignoree : %s" % (num + 1, ligne))
        continue
    cle = normaliser(parts[0])
    cle = ALIAS.get(cle, cle)
    trouve = None
    for k in DEFAUTS:
        if normaliser(k) == cle:
            trouve = k
            break
    if trouve is None:
        inconnues.append(parts[0].strip())
        continue
    brut = parts[1].strip().strip('"')
    try:
        effectif[trouve] = float(brut)
    except ValueError:
        effectif[trouve] = brut
    csv_keys.append(trouve)

print("Fichier : %s" % CHEMIN)
print("%d cles lues dans le CSV, %d cles au total"
       % (len(csv_keys), len(DEFAUTS)))
if inconnues:
    print("CLES INCONNUES (ignorees par la macro aussi) : %s"
           % ", ".join(inconnues))
print("")
print("%-22s %-12s %s" % ("Cle", "Valeur", "Source"))
print("-" * 46)
for k in DEFAUTS:
    v = effectif[k]
    src = "CSV" if k in csv_keys else "defaut"
    print("%-22s %-12s %s" % (k, v, src))
print("")
print("Verifications utiles :")
blond = 2.0 * effectif["EscalierMarcheHaut"] \
    + effectif["EscalierGiron"]
print("  Blondel (2h+g) = %.0f %s"
       % (blond, "OK" if 590 <= blond <= 670 else "HORS PLAGE 590-670"))
n_m = int(-(-int(effectif["HauteurPoteau"]) // int(effectif["EscalierMarcheHaut"])))
print("  Marches = %d (h=%.2f), emprise giron = %d mm"
       % (n_m, effectif["HauteurPoteau"] / float(n_m), (n_m - 1) * int(effectif["EscalierGiron"])))
lar_tr = effectif["EscalierLarg"] + 2.0 * effectif["SoliveLarg"] + 2.0 * 150.0
print("  Largeur de tremie demandee (type C) = %d mm" % lar_tr)
print("  NbPoteaux = %d -> trame a travees egales ; PasPoteaux ignore si >= 2"
       % int(effectif["NbPoteaux"]))
