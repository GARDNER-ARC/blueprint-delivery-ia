# Relier le parcours à son agence

Le simulateur fonctionne seul. Pour relier votre CRM, votre messagerie, votre espace client et votre outil de production, commencez par le passage « formulaire reçu → proposition en brouillon ». Vous pourrez comparer les deux résultats avant d'autoriser une action visible par le client.

| Fonction | Votre système doit lire | Votre système doit écrire | Preuve à vérifier |
|---|---|---|---|
| Vente et paiement | Mission gagnée et encaissement confirmé pour la même fiche | État d'entrée et une seule attribution d'espace | Rejouer le même événement conserve un accès |
| Collecte | Version du formulaire, pièces, périmètre vendu | Sources reçues, absences et questions ciblées | Une pièce illisible garde sa trace et son motif |
| Fabrication | Révision demandée et sources de cette mission | Fichiers du brouillon, version, index, erreurs | Le responsable ouvre la version désignée dans l'index |
| Revue | Version affichée, vidéo explicative et décision | Rôle, date, version, commentaire si correction | La validation d'une version ancienne est refusée |
| Notification | Action explicitement autorisée et destinataire rattaché | Demande d'envoi puis accusé de réception | Après une interruption, consulter l'accusé avant de relancer |
| Lancement | Deuxième revue, accès techniques, date, responsable | Autorisation de lancement et trace d'exécution | Une campagne validée reste en brouillon si le lancement attend |

### Contrat minimal d'un passage

Dans le stockage privé de votre agence, gardez un identifiant de mission stable, le type d'action, la version attendue et un identifiant d'événement. Par exemple, le passage « accord proposition, mission démo, version 2 » donne l'autorisation de préparer le lot de cette mission. Si la version 3 a remplacé la version 2, refusez l'ancien accord et affichez la version courante. Réappliquer un ancien accord ne doit ni ouvrir une tâche ni produire un second envoi.

À l'arrivée d'un événement, votre adaptateur retrouve la fiche et vérifie la version. Il inscrit dans la même transaction la décision et la prochaine action à effectuer. Un processus de fond prend cette action avec un délai de réservation, la traite et inscrit son résultat. Après une coupure, il reprend le travail expiré. Pour une notification, transmettez un identifiant de dédoublonnage si le fournisseur le permet. Si la réponse d'envoi est incertaine, rapprochez-la du journal fournisseur avant toute nouvelle tentative. L'état « envoyé » exige une preuve de remise au fournisseur. La lecture par le destinataire est une autre preuve.

**Exemple de réception.** Un formulaire arrive deux fois. Au premier passage, vous créez une tâche « préparer le brouillon de cette révision ». Au second, vous retrouvez cette même tâche par mission, action et révision. Deux opérateurs qui cliquent ensemble doivent obtenir le même résultat. Utilisez une contrainte d'unicité dans votre base. Le petit simulateur local sert à comprendre le parcours ; la concurrence, les connexions et les permissions se testent dans votre environnement.

### Recette avant d'activer un vrai passage

| Essai en environnement privé | Ce que l'opérateur doit constater |
|---|---|
| Vente gagnée sans paiement, puis règlement rapproché | La fiche existe. L'accès n'est préparé qu'une fois après confirmation |
| Deux dossiers de démonstration ouverts côte à côte | Chaque décision, lien et pièce reste dans son dossier |
| Pièce trop volumineuse ou inaccessible | Motif lisible, responsable désigné, reprise après remplacement ; aucune source manquante présentée comme lue |
| Absence de vidéo explicative | Le brouillon reste visible en interne ; le partage attend |
| Refus v1 puis approbation d'une ancienne version | La révision est conservée, seule la version attendue peut faire avancer le dossier |
| Coupure après fabrication ou envoi | L'index pointe vers un fichier ouvrable ; le journal empêche l'action de repartir à l'aveugle |
| Accord sur le lot sans décision de lancement | Le lot reste en attente. Une date confirmée et un responsable débloquent l'étape |

**Mesurer sur les premiers dossiers.** Relevez le temps entre formulaire complet et première version effectivement ouverte, le nombre de reprises avant accord, les attentes sans responsable et les envois en double. Lisez les dossiers qui dévient avant de modifier le process.
