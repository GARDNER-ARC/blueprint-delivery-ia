"""Vérifier les chemins d’un formulaire et rejouer ses cas métier, sans service externe."""
import argparse
import json
from pathlib import Path
import sys


def exiger(condition, message):
    if not condition:
        raise ValueError(message)


def texte(valeur):
    return isinstance(valeur, str) and bool(valeur.strip())


def verifier(formulaire):
    exiger(isinstance(formulaire, dict), "objet de formulaire attendu")
    debut = formulaire.get("debut")
    questions = formulaire.get("questions")
    fins = formulaire.get("fins")
    exiger(isinstance(questions, dict) and questions, "questions absentes")
    exiger(isinstance(fins, dict) and fins, "fins absentes")
    exiger(texte(debut) and debut in questions, "première question inconnue")
    exiger(not set(questions).intersection(fins), "un même nom désigne une question et une fin")
    for nom, fin in fins.items():
        exiger(isinstance(fin, dict) and isinstance(fin.get("compter"), bool),
               f"{nom} doit préciser si la demande compte")
        exiger(texte(fin.get("suite")), f"prochaine étape absente pour {nom}")

    chemin = set()
    visites = set()

    def visiter(nom):
        if nom in chemin:
            raise ValueError(f"boucle dans le formulaire à {nom}")
        if nom in visites:
            return
        visites.add(nom)
        if nom in fins:
            return
        exiger(nom in questions, f"destination inconnue : {nom}")
        question = questions[nom]
        exiger(isinstance(question, dict) and texte(question.get("source")), f"source absente : {nom}")
        exiger(texte(question.get("libelle")), f"libellé absent : {nom}")
        choix = question.get("reponses")
        exiger(isinstance(choix, dict) and choix, f"réponses absentes : {nom}")
        chemin.add(nom)
        for reponse, destination in choix.items():
            exiger(texte(reponse) and texte(destination), f"transition invalide : {nom}")
            visiter(destination)
        chemin.remove(nom)

    visiter(debut)
    inaccessibles = (set(questions) | set(fins)) - visites
    exiger(not inaccessibles, "états inaccessibles : " + ", ".join(sorted(inaccessibles)))
    tests = formulaire.get("cas")
    exiger(isinstance(tests, list) and tests, "ajouter des cas métier")
    couvertes = set()
    for numero, cas in enumerate(tests, 1):
        exiger(isinstance(cas, dict) and texte(cas.get("nom")), f"cas {numero} sans nom")
        nom = cas["nom"]
        reponses = cas.get("reponses")
        exiger(isinstance(reponses, list), f"{nom} : une liste de réponses est requise")
        courant = debut
        for reponse in reponses:
            exiger(courant in questions, f"{nom} : réponse en trop après une fin")
            options = questions[courant]["reponses"]
            exiger(texte(reponse) and reponse in options, f"{nom} : réponse inconnue à {courant}")
            couvertes.add((courant, reponse))
            courant = options[reponse]
        exiger(courant in fins and courant == cas.get("fin"), f"{nom} : fin inattendue ({courant})")
        exiger(isinstance(cas.get("compter"), bool) and fins[courant]["compter"] == cas["compter"],
               f"{nom} : décision de comptage incorrecte")
    branches = {(q, choix) for q, item in questions.items() for choix in item["reponses"]}
    manquantes = sorted(branches - couvertes)
    exiger(not manquantes, "branches sans cas : " + ", ".join(f"{q}/{c}" for q, c in manquantes))
    return f"{len(tests)} cas rejoués, {len(branches)} branches couvertes, {len(fins)} fins atteintes."


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("formulaire", type=Path)
    args = parser.parse_args()
    try:
        print(verifier(json.loads(args.formulaire.read_text(encoding="utf-8"))))
    except (ValueError, OSError) as erreur:
        print(f"Formulaire à revoir : {erreur}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
