"""Moteur pédagogique local. Un dossier, une suite de décisions explicites."""

from dataclasses import dataclass, field


class Blocage(ValueError):
    """La condition métier n'autorise pas encore cette action."""


@dataclass(frozen=True)
class Version:
    numero: int
    empreinte: str
    objet: str


@dataclass(frozen=True)
class Action:
    cle: str
    type: str
    version: Version | None = None
    video: str = ""
    motif: str = ""
    piece: bool = False


@dataclass
class Dossier:
    gagne: bool = False
    encaisse: bool = False
    etape: str = "Vente en attente"
    acces_ouverts: int = 0
    proposition: Version | None = None
    campagne: Version | None = None
    accords: dict = field(default_factory=dict)
    videos: dict = field(default_factory=dict)
    retours: list = field(default_factory=list)
    taches_en_attente: list = field(default_factory=list)
    journal: dict = field(default_factory=dict)

    def traiter(self, action):
        """Une répétition fidèle est inoffensive. Un refus peut être représenté."""
        precedente = self.journal.get(action.cle)
        if precedente == action:
            return "Rejeu ignoré", "La décision est déjà inscrite."
        if precedente is not None:
            return "Bloqué", "Cette clé a déjà servi à une autre décision."
        try:
            message = self._appliquer(action)
        except Blocage as erreur:
            return "Bloqué", str(erreur)
        self.journal[action.cle] = action
        return "Appliqué", message

    def _exiger_etape(self, *etapes):
        if self.etape not in etapes:
            raise Blocage("Étape actuelle : " + self.etape + ".")

    def _appliquer(self, action):
        operation = action.type
        if operation in ("vente_gagnee", "paiement_encaisse"):
            if operation == "vente_gagnee":
                self.gagne = True
            else:
                self.encaisse = True
            if self.gagne and self.encaisse and self.acces_ouverts == 0:
                self.acces_ouverts = 1
                self.etape = "Collecte ouverte"
                return "Les deux conditions sont réunies. Un dossier d’accès est ouvert."
            if self.acces_ouverts:
                return "Le dossier d’accès existe déjà."
            return "La seconde condition de démarrage reste en attente."

        if operation == "valider_collecte":
            self._exiger_etape("Collecte ouverte")
            if not action.piece:
                raise Blocage("Le brief est présent. La fiche de périmètre manque.")
            self.etape = "Collecte complète"
            return "Le brief et la fiche de périmètre sont réunis."

        if operation in ("rediger_proposition", "preparer_campagne"):
            objet = "proposition" if operation == "rediger_proposition" else "campagne"
            if objet == "proposition":
                self._exiger_etape("Collecte complète", "Correction de proposition demandée")
            else:
                self._exiger_etape("Proposition acceptée", "Correction de campagne demandée")
            precedente = getattr(self, objet)
            prochain_numero = precedente.numero + 1 if precedente else 1
            if not action.version or action.version.objet != objet:
                raise Blocage("Le type du document diffère du travail attendu.")
            if not action.version.empreinte or action.version.numero != prochain_numero:
                raise Blocage("Le numéro ou l’empreinte de la nouvelle version manque ou diffère.")
            setattr(self, objet, action.version)
            self.etape = "Brouillon de " + objet
            return "La version est enregistrée en brouillon pour la revue de l’agence."

        if operation in ("presenter", "demander_modification", "accepter"):
            return self._revoir(action)

        if operation == "lancer":
            self._exiger_etape("Lancement en attente")
            raise Blocage("Le créneau et le feu vert de lancement restent à convenir.")
        raise Blocage("Action inconnue du parcours.")

    def _revoir(self, action):
        objet = "campagne" if self.campagne is not None else "proposition"
        version = getattr(self, objet)
        if version is None or action.version != version:
            raise Blocage("Ce document diffère de la version courante. Rouvrir la bonne version.")
        if action.type == "presenter":
            self._exiger_etape("Brouillon de " + objet)
            if not action.video.strip():
                raise Blocage("La capsule de présentation de cette version manque.")
            self.videos[objet + "-v" + str(version.numero)] = action.video
            self.etape = "Revue de " + objet
            return "La revue porte sur cette version et sa capsule."
        self._exiger_etape("Revue de " + objet)
        if action.type == "demander_modification":
            if not action.motif.strip():
                raise Blocage("Préciser le retour à traiter.")
            self.retours.append({"objet": objet, "version": version.numero, "motif": action.motif})
            self.etape = "Correction de " + objet + " demandée"
            return "Le retour est conservé avec la version concernée."
        self.accords[objet] = version
        if objet == "proposition":
            self.etape = "Proposition acceptée"
            return "La préparation peut commencer à partir de la proposition acceptée."
        self.etape = "Lancement en attente"
        self.taches_en_attente.append("Convenir du créneau et obtenir le feu vert de lancement")
        return "La deuxième revue est acceptée. La tâche de lancement est conservée."


def reprendre(journal):
    """Reconstruit un dossier depuis la liste JSON des décisions appliquées."""
    dossier = Dossier()
    for ligne in journal:
        donnees = dict(ligne)
        if donnees.get("version") is not None:
            donnees["version"] = Version(**donnees["version"])
        statut, message = dossier.traiter(Action(**donnees))
        if statut != "Appliqué":
            raise ValueError("Journal incompatible : " + message)
    return dossier
