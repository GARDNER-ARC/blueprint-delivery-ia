"""Joue la démonstration et enregistre un parcours consultable hors ligne."""

import argparse
import hashlib
import json
import os
import re
import tempfile
from dataclasses import asdict
from html import escape
from pathlib import Path

from parcours import Action, Dossier, Version


RACINE = Path(__file__).resolve().parent.parent
EXEMPLE = RACINE / "exemples" / "atelier-demo"
SORTIE = RACINE / "travail" / "atelier-demo"
CHAPITRES = ("collecte", "proposition", "retour", "lancement")
RESSOURCES = (
    ("brief.md", "Brief et sources F1 à F7"),
    ("perimetre.md", "Pièce manquante puis reçue"),
    ("proposition-v1.md", "Première proposition"),
    ("retour-client.md", "Retour de l’atelier"),
    ("proposition-v2.md", "Proposition corrigée"),
    ("campagne.md", "Matériel de deuxième revue"),
    ("revues.md", "Capsules simulées"),
)


def empreinte(nom):
    return hashlib.sha256((EXEMPLE / nom).read_bytes()).hexdigest()


def scenario():
    v1 = Version(1, empreinte("proposition-v1.md"), "proposition")
    v2 = Version(2, empreinte("proposition-v2.md"), "proposition")
    campagne = Version(1, empreinte("campagne.md"), "campagne")
    encaisser = Action("encaissement", "paiement_encaisse")
    collecte = Action("brief", "valider_collecte", piece=True)
    preparation = Action("supports", "preparer_campagne", campagne)
    return [
        ("collecte", "La vente est gagnée", Action("vente", "vente_gagnee")),
        ("collecte", "Le paiement est encaissé", encaisser),
        ("collecte", "Le paiement est notifié deux fois", encaisser),
        ("collecte", "Le brief arrive sans fiche de périmètre", Action("brief", "valider_collecte")),
        ("collecte", "La pièce demandée arrive", collecte),
        ("proposition", "La première proposition est rédigée", Action("brouillon-1", "rediger_proposition", v1)),
        ("proposition", "L’agence tente la revue sans capsule", Action("revue-1", "presenter", v1)),
        ("proposition", "La capsule de la v1 est jointe", Action("revue-1", "presenter", v1, video="Trame hors ligne de la proposition v1")),
        ("retour", "L’atelier demande un tri plus précis", Action("retour-1", "demander_modification", v1, motif="Restreindre aux ensacheuses, recueillir le symptôme et orienter les urgences.")),
        ("retour", "La proposition corrigée est déposée", Action("brouillon-2", "rediger_proposition", v2)),
        ("retour", "L’atelier tente d’accepter l’ancienne v1", Action("accord-ancien", "accepter", v1)),
        ("retour", "L’agence présente la v2 avec sa capsule", Action("revue-2", "presenter", v2, video="Trame hors ligne de la proposition v2")),
        ("retour", "L’atelier valide la v2 présentée", Action("accord-2", "accepter", v2)),
        ("lancement", "La campagne est préparée en brouillon", preparation),
        ("lancement", "La préparation est rejouée", preparation),
        ("lancement", "La deuxième revue porte sur le matériel préparé", Action("revue-campagne", "presenter", campagne, video="Trame hors ligne du matériel préparé")),
        ("lancement", "L’atelier accepte la deuxième revue", Action("accord-campagne", "accepter", campagne)),
        ("lancement", "Le lancement attend une date et un feu vert", Action("lancement", "lancer")),
    ]


def jouer(chapitre="lancement"):
    dossier = Dossier()
    trace = []
    for section, titre, action in scenario():
        if CHAPITRES.index(section) > CHAPITRES.index(chapitre):
            break
        statut, message = dossier.traiter(action)
        trace.append({"chapitre": section, "action": titre, "statut": statut, "detail": message, "etape": dossier.etape})
    return dossier, trace


def synthese(dossier, trace):
    return {
        "exercice": "atelier fictif",
        "etape": dossier.etape,
        "acces_ouverts": dossier.acces_ouverts,
        "accords": {objet: asdict(version) for objet, version in dossier.accords.items()},
        "retours": dossier.retours,
        "capsules_simulees": dossier.videos,
        "taches_en_attente": dossier.taches_en_attente,
        "decisions_appliquees": [asdict(action) for action in dossier.journal.values()],
        "parcours": trace,
    }


STYLE = """
*{box-sizing:border-box} html{color-scheme:light} body{font:18px/1.5 system-ui,sans-serif;
background:#f5f1e7;color:#192f2a;margin:0}main{max-width:970px;margin:auto;padding:clamp(16px,4vw,52px)}
header{padding:clamp(20px,5vw,48px);background:#173a32;color:#fcfaf3;border-radius:8px}
h1{font-size:clamp(36px,6vw,64px);line-height:1.04;letter-spacing:-.05em;margin:.15em 0 .3em}
h2{font-size:clamp(24px,3vw,34px);margin:1.45em 0 .45em}p{margin:.3em 0 .8em}
h3{margin:.1em 0 .25em;font-size:1.04rem}ul{padding-left:1.3em}b{font-weight:700}
.signal{display:inline-block;background:#ebe4ce;color:#18372f;border-radius:4px;padding:4px 10px}
ol{list-style:none;padding:0;display:grid;gap:8px}li.step{padding:14px 18px;background:#fffdf6;
border-left:5px solid #2c5849}.step.bloque{border-color:#a34628}.step.rejeu{border-color:#616773}
code{font-size:.87em}.meta{font-size:.88em;color:#445750}
summary{cursor:pointer;font-weight:640;padding:.6em}details{border-bottom:1px solid #d4d4c7}
pre{font:inherit;font-size:.94em;white-space:pre-wrap;overflow-wrap:anywhere;padding:0 .6em}
table{width:100%;border-collapse:collapse;font-size:.91em}td,th{padding:.45em;border:1px solid #d4d4c7;text-align:left;vertical-align:top}.piece{padding:0 .65em 1em;overflow-x:auto}.piece h3{margin:1em 0 .35em}.piece blockquote{border-left:3px solid #b59044;padding-left:.9em;margin:.8em 0}.piece ul{margin:.4em 0}a{color:#15463a} nav{margin:1em 0}nav a{margin-right:1em}
"""


def texte_html(texte):
    texte = escape(texte)
    texte = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", texte)
    return re.sub(r"\[([^]]+)\]\(([a-z0-9-]+)\.md\)", r'<a href="#\2">\1</a>', texte)


def piece_html(contenu):
    """Affiche les blocs utilisés par les fiches fictives du cours."""
    blocs = []
    for bloc in contenu.strip().split("\n\n"):
        lignes = bloc.splitlines()
        if lignes[0].startswith("# "):
            continue
        if lignes[0].startswith("## "):
            blocs.append("<h3>" + texte_html(lignes[0][3:]) + "</h3>")
        elif lignes[0].startswith("| "):
            tableau = []
            for i, ligne in enumerate(lignes):
                if i == 1:
                    continue  # Séparateur du tableau Markdown.
                balise = "th" if i == 0 else "td"
                colonnes = [f"<{balise}>{texte_html(cellule.strip())}</{balise}>" for cellule in ligne.strip("|").split("|")]
                tableau.append("<tr>" + "".join(colonnes) + "</tr>")
            blocs.append("<table>" + "".join(tableau) + "</table>")
        elif lignes[0].startswith("- "):
            blocs.append("<ul>" + "".join("<li>" + texte_html(ligne[2:]) + "</li>" for ligne in lignes) + "</ul>")
        elif lignes[0].startswith("> "):
            blocs.append("<blockquote>" + texte_html(bloc[2:]) + "</blockquote>")
        else:
            blocs.append("<p>" + texte_html(bloc) + "</p>")
    return "".join(blocs)


def page(dossier, trace):
    classes = {"Bloqué": "bloque", "Rejeu ignoré": "rejeu", "Appliqué": "ok"}
    sections = []
    numero = 0
    for chapitre in CHAPITRES:
        lignes = []
        for element in trace:
            if element["chapitre"] != chapitre:
                continue
            numero += 1
            statut = element["statut"]
            lignes.append(
                f'<li class="step {classes[statut]}"><div class="meta">{numero:02d} · {escape(statut)}</div>'
                f'<h3>{escape(element["action"])}</h3><p>{escape(element["detail"])}</p>'
                f'<div class="meta">État obtenu · {escape(element["etape"])}</div></li>'
            )
        if lignes:
            sections.append(f'<section id="{chapitre}"><h2>{chapitre.capitalize()}</h2><ol>{"".join(lignes)}</ol></section>')
    pieces = []
    pieces_disponibles = {"collecte": 2, "proposition": 3, "retour": 5, "lancement": len(RESSOURCES)}
    dernier_chapitre = trace[-1]["chapitre"]
    for nom, titre in RESSOURCES[:pieces_disponibles[dernier_chapitre]]:
        contenu = (EXEMPLE / nom).read_text(encoding="utf-8")
        pieces.append(f'<details id="{Path(nom).stem}"><summary>{escape(titre)}</summary><div class="piece">{piece_html(contenu)}</div></details>')
    etape = escape(dossier.etape)
    return f"""<!doctype html>
<html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Du brief à la revue · atelier de maintenance</title><style>{STYLE}</style>
<main><header><div>ATELIER DE MAINTENANCE · EXERCICE FICTIF</div>
<h1>Du brief à la revue</h1><p>Suivez une demande de diagnostic planifié pour une ensacheuse qui s’arrête à répétition.</p>
<span class="signal">État du dossier · {etape}</span></header>
<nav aria-label="Lecture"><a href="#pieces">Ouvrir les pièces de l’exercice</a><a href="#collecte">Revoir le parcours</a></nav>
<section id="pieces"><h2>Les pièces à mettre côte à côte</h2>
<p>Ouvrez la v1, le retour de l’atelier puis la v2. Quelle demande sort désormais du formulaire avant le rappel ?</p>
{"".join(pieces)}</section>{"".join(sections)}
<p class="meta">Simulation locale. Les capsules sont des trames écrites. Aucun service externe n’intervient.</p>
</main></html>"""


def ecrire_atomiquement(chemin, contenu):
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=chemin.parent, delete=False) as fichier:
        temporaire = Path(fichier.name)
        fichier.write(contenu)
    try:
        os.replace(temporaire, chemin)
    finally:
        temporaire.unlink(missing_ok=True)


def exporter(chapitre, sortie):
    dossier, trace = jouer(chapitre)
    sortie.mkdir(parents=True, exist_ok=True)
    # L’état et la page sont des vues déterministes du même scénario.
    ecrire_atomiquement(sortie / "etat.json", json.dumps(synthese(dossier, trace), ensure_ascii=False, indent=2) + "\n")
    ecrire_atomiquement(sortie / "parcours.html", page(dossier, trace))
    return dossier, trace


def main():
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--chapitre", choices=CHAPITRES, default="lancement",
                         help="Arrête le parcours à la fin du chapitre choisi.")
    chapitre = options.parse_args().chapitre
    sortie = SORTIE if chapitre == "lancement" else SORTIE / "chapitres" / chapitre
    dossier, trace = exporter(chapitre, sortie)
    for ligne in trace:
        print(f'{ligne["statut"]:13} {ligne["action"]}')
    print(f"\nÉtat final : {dossier.etape}\nOuvrir {sortie.relative_to(RACINE)}/parcours.html")


if __name__ == "__main__":
    main()
