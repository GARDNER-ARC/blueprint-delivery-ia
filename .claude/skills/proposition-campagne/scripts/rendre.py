"""Construire une page locale révisable à partir de décisions sourcées."""
import argparse
import base64
from html import escape
import json
from pathlib import Path
import re
import sys

RACINE = Path(__file__).resolve().parents[4]
MODELE = RACINE / "modeles" / "proposition.html"
CHAMPS = {"version", "titre", "mandat", "sections", "decision"}


def lire_texte(donnees, cle):
    valeur = donnees.get(cle)
    if not isinstance(valeur, str) or not valeur.strip():
        raise ValueError(f"texte requis : {cle}")
    return valeur.strip()


def illustrer(illustration, dossier):
    if not isinstance(illustration, dict):
        raise ValueError("l’illustration doit préciser fichier, description et légende")
    relatif = Path(lire_texte(illustration, "fichier"))
    if relatif.is_absolute() or ".." in relatif.parts:
        raise ValueError("choisir une illustration dans le dossier de la direction")
    fichier = (dossier / relatif).resolve()
    if dossier.resolve() not in fichier.parents or not fichier.is_file():
        raise ValueError("illustration absente du dossier de la direction")
    if fichier.stat().st_size > 8 * 1024 * 1024:
        raise ValueError("réduire l’illustration à moins de 8 Mio")
    donnees = fichier.read_bytes()
    if donnees.startswith(b"\x89PNG\r\n\x1a\n"):
        media = "image/png"
    elif donnees.startswith(b"\xff\xd8\xff"):
        media = "image/jpeg"
    else:
        raise ValueError("utiliser une image PNG ou JPEG")
    alt = escape(lire_texte(illustration, "description"), quote=True)
    legende = escape(lire_texte(illustration, "legende"))
    contenu = base64.b64encode(donnees).decode("ascii")
    return f'<figure><img src="data:{media};base64,{contenu}" alt="{alt}"><figcaption>{legende}</figcaption></figure>'


def construire(donnees, dossier):
    if not isinstance(donnees, dict) or set(donnees) != CHAMPS:
        raise ValueError("champs attendus : " + ", ".join(sorted(CHAMPS)))
    sections = donnees["sections"]
    if not isinstance(sections, list) or not sections:
        raise ValueError("au moins une section est requise")
    fragments = []
    for position, section in enumerate(sections, 1):
        if not isinstance(section, dict):
            raise ValueError(f"section {position} invalide")
        titre = lire_texte(section, "titre")
        texte = lire_texte(section, "texte")
        sources = section.get("sources")
        if not isinstance(sources, list) or not sources or not all(
            isinstance(valeur, str) and valeur.strip() for valeur in sources
        ):
            raise ValueError(f"section {position} sans repères de sources")
        image = illustrer(section["illustration"], dossier) if "illustration" in section else ""
        fragments.append(f"<section><h2>{escape(titre)}</h2><p>{escape(texte)}</p>{image}</section>")
    valeurs = {cle.upper(): escape(lire_texte(donnees, cle)) for cle in CHAMPS - {"sections"}}
    valeurs["SECTIONS"] = "\n".join(fragments)
    return re.sub(r"\{\{([A-Z]+)\}\}", lambda m: valeurs[m[1]], MODELE.read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("direction", type=Path)
    parser.add_argument("sortie", type=Path)
    args = parser.parse_args()
    try:
        if args.sortie.suffix.lower() != ".html":
            raise ValueError("choisir un nouveau fichier de sortie .html")
        page = construire(json.loads(args.direction.read_text(encoding="utf-8")), args.direction.parent)
        args.sortie.parent.mkdir(parents=True, exist_ok=True)
        with args.sortie.open("x", encoding="utf-8") as fichier:
            fichier.write(page)
    except (ValueError, OSError) as error:
        print(f"Rendu interrompu : {error}", file=sys.stderr)
        return 1
    print(f"Page créée : {args.sortie.name}. Ouvrir le fichier pour relire la version.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
