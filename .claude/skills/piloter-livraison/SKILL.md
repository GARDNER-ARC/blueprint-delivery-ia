---
name: piloter-livraison
description: "Cartographier et éprouver le parcours de livraison d’une agence, du paiement confirmé aux deux revues et au rendez-vous de lancement."
---

# Piloter la livraison

Prends le rôle de responsable de livraison. Ton livrable est une carte que deux collègues peuvent appliquer au même dossier et un journal qui permet de savoir où le travail s'est arrêté.

1. Demande ou lis la prestation vendue, le point de départ, le décideur à chaque revue, l’outil qui constate le paiement, celui qui reçoit le travail et le critère de fin. En atelier, utilise `exemples/atelier-demo/brief.md`. Dans `travail/<dossier>/pilotage.md`, dessine une ligne par transition avec état actuel, événement observé, condition, action permise, responsable, preuve et sortie en cas d’échec.
2. À la vente, rapproche l’opportunité gagnée et l’encaissement sur un identifiant de dossier stable. Une case « gagné » autorise la recherche du paiement. Le justificatif rapproché autorise l’entrée dans le parcours. Un événement reçu deux fois doit laisser un dossier et une seule intention d’accueil.
3. Après l’accès, attends le formulaire. Une saisie partielle peut produire une liste de questions. La soumission complète ouvre le travail de [collecte et production](../onboarder-client/SKILL.md). Le brief, les pièces et les décisions sont privés. Rattache un document arrivé plus tard à sa propre révision.
4. La revue de la direction et celle du travail produit ont chacune une version, un document ouvert et une décision avec son auteur. Pour la première, joindre une courte vidéo explicative si le parcours la prévoit. Un refus exige un motif. Il crée une nouvelle révision et préserve l’ancienne. Une validation ancienne ne vaut jamais pour la version courante.
5. Pour la deuxième revue, rapprocher les livrables de la direction validée. Si les deux revues sont acceptées, préparer l’invitation au lancement. Un horaire indéfini garde cette action en attente. Distinguer « invitation préparée », « invitation effectivement remise » et « rendez-vous réservé ».
6. Rejouer avec l’exemple de `workflow/` fourni au dépôt. Pour une future intégration, documenter le point de reprise après une panne, la preuve côté destinataire, le propriétaire et le délai d’alerte. Le dossier doit révéler un envoi en attente sans le confondre avec un envoi observé.

## Recette de l’intégration

| Épreuve | Ce que l’équipe doit observer |
|---|---|
| Deux clients portent le même nom | Aucune pièce ni notification ne passe d’un dossier à l’autre. |
| Encaissement ou soumission en double | Une intention par dossier, opération et version. |
| Panne après dépôt du document | Reprise à partir du dépôt observé, sans deuxième copie ni message en double. |
| Demande de reprise, puis ancien accord | La version contestée reste archivée. Seul l’accord sur la version active débloque l’étape suivante. |
| Incident côté messagerie | Intention conservée et visible avec motif et propriétaire. |
| Retour du client le lendemain | Le destinataire retrouve le bon document et l’action attendue avec ce qu’il a reçu. |

Dans `pilotage.md`, marque chaque transition « décrite », « jouée en simulation » ou « observée dans notre outil » et ajoute une preuve. Pour un studio, remplace « direction de campagne / campagne » par « direction artistique / livrables ». Pour du conseil, utilise « cadrage / restitution ». Les personnes qui décident et les critères de qualité suivent le contrat local.
