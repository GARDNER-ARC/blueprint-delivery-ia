# Rejouer un onboarding du paiement à la deuxième revue

Depuis la racine du dépôt, avec Python 3.10 ou supérieur :

```sh
python3 workflow/demo.py
```

Ouvrez `travail/atelier-demo/parcours.html` dans votre navigateur. Le rapport embarque les pièces de l’exercice et fonctionne hors ligne. `etat.json` au même endroit conserve les versions acceptées, les retours, les capsules simulées et la tâche encore en attente. Chaque relance reproduit le scénario et remplace uniquement ses deux vues générées. Le dossier `exemples/` contient les documents à projeter même si Python est indisponible.

### Jouer l’appel en trois temps

1. **Demandez ce qui suffit à ouvrir le dossier.** Lancez `python3 workflow/demo.py --chapitre collecte`. Ouvrez `travail/atelier-demo/chapitres/collecte/parcours.html`. On voit la vente, l’encaissement, un doublon et la fiche de périmètre demandée.
2. **Faites corriger la mauvaise proposition.** Ouvrez la [v1](../exemples/atelier-demo/proposition-v1.md). Faites passer une autre machine dans son formulaire. Recueillez une correction, puis comparez-la au [retour de l’atelier](../exemples/atelier-demo/retour-client.md) et à la [v2](../exemples/atelier-demo/proposition-v2.md). Le chapitre `retour` montre le refus d’un accord périmé.
3. **Demandez qui peut lancer.** Dans le parcours complet, ouvrez la [campagne préparée](../exemples/atelier-demo/campagne.md) et jouez les quatre réponses du formulaire. Une fois le matériel accepté, la tâche « convenir du créneau » reste ouverte.

Le chapitre `proposition` s’arrête après la première présentation. Les trois arrêts intermédiaires disposent chacun de leur sous-dossier. L’exemple simule les décisions, avec des documents et des capsules écrits d’avance. Il est entièrement indépendant de Claude Code. Les skills servent à produire le contenu lorsque vous adaptez l’exercice à votre activité.

### Ce que l’on peut reprendre dans un autre outil

| Signal observé | Condition pour avancer | Preuve conservée |
| --- | --- | --- |
| La vente ou le paiement change | Les deux faits sont confirmés, dans n’importe quel ordre. | Un seul dossier ouvert. |
| Le formulaire est rendu | La pièce obligatoire est disponible. | Le dossier passe en collecte complète. |
| Une version est prête | Le responsable ouvre la version à présenter et y rattache sa capsule. | Numéro, empreinte du document et référence de la capsule. |
| Le client répond | Le document présenté correspond à la version en cours. | Retour à traiter ou accord sur cette version. |
| Le matériel est prêt | Il reprend la proposition acceptée et passe en deuxième revue. | Deuxième accord sur le matériel précis. |
| Le lancement est demandé | Un responsable confirme le calendrier et le feu vert. | Tâche conservée en attente dans ce scénario. |

Un même événement rejoué garde sa clé et son contenu. Un doublon technique est ignoré. Une clé réutilisée avec un autre contenu est refusée. Une action bloquée avant application peut être représentée avec la pièce manquante. L’empreinte du fichier permet de détecter une modification à numéro de version inchangé.

### Brancher votre propre système

Choisissez un seul dossier test. Reliez son statut commercial et sa preuve d’encaissement aux opérations `vente_gagnee` et `paiement_encaisse` dans [le moteur](parcours.py). À la collecte, définissez quelle pièce est réellement indispensable chez vous. Quand le producteur dépose une nouvelle version, calculez son empreinte et présentez-la au responsable. Dans la réponse du client, enregistrez distinctement l’objet approuvé, son numéro et son empreinte.

Le moteur fourni gère un seul dossier en mémoire. Dans un CRM, persistez la décision, la nouvelle étape et l’intention de notification dans la même transaction. Posez une contrainte d’unicité sur la paire dossier + clé d’événement. Un worker distinct lit les intentions après validation et garde le reçu du destinataire pour que le même envoi ne parte qu’une fois. Si l’heure de lancement manque, conservez l’intention en attente. Cette adaptation exige vos propres connecteurs, identités, permissions et tests de remise réelle sur un dossier autorisé.

Pour une prestation de conception, utilisez la [transposition à un studio](../exemples/studio-maquette/brief.md). Le périmètre, les pièces et le feu vert final changent avec l’offre.

### Contrôler son adaptation

```sh
python3 -m unittest discover -s workflow -p 'test_*.py'
```

La suite vérifie l’ordre du paiement et de la vente, la pièce manquante, le rejeu fidèle, une clé contradictoire, les accords périmés, les deux revues, la reprise après interruption et la tâche de lancement conservée. Pour tester vos connecteurs, ajoutez un essai où l’application s’arrête après l’inscription de l’intention mais avant la réception du message, puis redémarre. Comptez les notifications effectivement reçues.
