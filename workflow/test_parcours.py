"""Cas de recette de la démo. Aucune donnée externe."""

import hashlib
import json
import tempfile
import unittest
from dataclasses import asdict, replace
from pathlib import Path

from demo import empreinte, exporter, jouer, scenario
from parcours import Action, Dossier, Version, reprendre


class ParcoursTest(unittest.TestCase):
    def test_deux_signaux_dans_les_deux_ordres(self):
        vente = Action("v", "vente_gagnee")
        paiement = Action("p", "paiement_encaisse")
        for premier, second in ((vente, paiement), (paiement, vente)):
            with self.subTest(premier=premier.type):
                dossier = Dossier()
                dossier.traiter(premier)
                self.assertEqual(dossier.acces_ouverts, 0)
                dossier.traiter(second)
                dossier.traiter(replace(paiement, cle="autre-notification"))
                self.assertEqual(dossier.acces_ouverts, 1)
                self.assertEqual(dossier.etape, "Collecte ouverte")

    def test_rejeu_et_cle_contradictoire(self):
        dossier = Dossier()
        vente = Action("v", "vente_gagnee")
        self.assertEqual(dossier.traiter(vente)[0], "Appliqué")
        self.assertEqual(dossier.traiter(vente)[0], "Rejeu ignoré")
        self.assertEqual(dossier.traiter(Action("v", "paiement_encaisse"))[0], "Bloqué")
        self.assertFalse(dossier.encaisse)
        self.assertEqual(len(dossier.journal), 1)

    def test_blocage_collecte_puis_reprise(self):
        dossier = Dossier()
        dossier.traiter(Action("v", "vente_gagnee"))
        dossier.traiter(Action("p", "paiement_encaisse"))
        action = Action("brief", "valider_collecte")
        self.assertEqual(dossier.traiter(action)[0], "Bloqué")
        self.assertNotIn("brief", dossier.journal)
        self.assertEqual(dossier.traiter(replace(action, piece=True))[0], "Appliqué")
        self.assertEqual(dossier.etape, "Collecte complète")

    def test_preparation_attend_accord_et_bonne_version(self):
        dossier, _ = jouer("proposition")
        v1 = dossier.proposition
        campagne = Version(1, empreinte("campagne.md"), "campagne")
        self.assertEqual(dossier.traiter(Action("prep", "preparer_campagne", campagne))[0], "Bloqué")
        self.assertEqual(dossier.traiter(Action("non", "demander_modification", v1))[0], "Bloqué")
        perimee = replace(v1, empreinte=hashlib.sha256(b"autre contenu fictif").hexdigest())
        self.assertEqual(dossier.traiter(Action("accord-essai", "accepter", perimee))[0], "Bloqué")
        self.assertFalse(dossier.accords)
        self.assertEqual(dossier.traiter(Action("accord-essai", "accepter", v1))[0], "Appliqué")

    def test_capsule_obligatoire_pour_chaque_revue(self):
        dossier = Dossier()
        for _, _, action in scenario():
            if action.type == "presenter" and action.video:
                statut, _ = dossier.traiter(replace(action, video=" "))
                self.assertEqual(statut, "Bloqué")
                self.assertNotIn(action.cle, dossier.journal)
            dossier.traiter(action)
        self.assertEqual(len(dossier.videos), 3)

    def test_dossier_reconstitue_a_chaque_interruption(self):
        actions = [action for _, _, action in scenario()]
        final, _ = jouer()
        for n in range(len(actions) + 1):
            with self.subTest(interruption=n):
                dossier = Dossier()
                for action in actions[:n]:
                    dossier.traiter(action)
                journal_json = json.loads(json.dumps([asdict(a) for a in dossier.journal.values()]))
                reprise = reprendre(journal_json)
                for action in actions[n:]:
                    reprise.traiter(action)
                self.assertEqual(reprise, final)

    def test_chemin_et_arret_final(self):
        dossier, trace = jouer()
        statuts = [ligne["statut"] for ligne in trace]
        self.assertEqual(statuts.count("Bloqué"), 4)
        self.assertEqual(statuts.count("Rejeu ignoré"), 2)
        self.assertEqual(len(dossier.retours), 1)
        self.assertEqual(dossier.accords["proposition"].numero, 2)
        self.assertEqual(dossier.accords["campagne"].numero, 1)
        self.assertEqual(dossier.etape, "Lancement en attente")
        self.assertEqual(len(dossier.taches_en_attente), 1)
        self.assertEqual(dossier.traiter(Action("encore", "lancer"))[0], "Bloqué")
        self.assertEqual(len(dossier.taches_en_attente), 1)

    def test_deuxieme_revue_peut_aussi_demander_une_correction(self):
        dossier = Dossier()
        for _, _, action in scenario():
            if action.cle == "accord-campagne":
                break
            dossier.traiter(action)
        v1 = dossier.campagne
        retour = Action("retour-supports", "demander_modification", v1, motif="Agrandir le schéma.")
        self.assertEqual(dossier.traiter(retour)[0], "Appliqué")
        v2 = replace(v1, numero=2, empreinte=hashlib.sha256(b"grand schema fictif").hexdigest())
        self.assertEqual(dossier.traiter(Action("supports-2", "preparer_campagne", v2))[0], "Appliqué")
        self.assertEqual(dossier.traiter(Action("ancien", "accepter", v1))[0], "Bloqué")
        self.assertEqual(dossier.traiter(Action("revue-2e", "presenter", v2, video="Trame corrigée"))[0], "Appliqué")
        self.assertEqual(dossier.traiter(Action("ok-2e", "accepter", v2))[0], "Appliqué")
        self.assertEqual(dossier.accords["campagne"], v2)

    def test_export_reproductible_et_ouvrable(self):
        with tempfile.TemporaryDirectory() as temp:
            sortie = Path(temp)
            exporter("lancement", sortie)
            page = (sortie / "parcours.html").read_bytes()
            etat = (sortie / "etat.json").read_bytes()
            exporter("lancement", sortie)
            self.assertEqual((sortie / "parcours.html").read_bytes(), page)
            self.assertEqual((sortie / "etat.json").read_bytes(), etat)
            self.assertIn('<details id="proposition-v2">', page.decode())
            contenu = json.loads(etat)
            self.assertEqual(reprendre(contenu["decisions_appliquees"]).etape, contenu["etape"])


if __name__ == "__main__":
    unittest.main()
