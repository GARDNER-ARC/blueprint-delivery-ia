# Du paiement au lancement

Suivez un seul dossier de gauche à droite. À chaque passage, demandez qui reçoit quoi et quelle trace lui permet de commencer.

```mermaid
flowchart TD
  A["Vente gagnée"] --> B["Ouvrir la fiche"]
  B --> C{"Encaissement confirmé ?"}
  C -->|Non| D["Attendre la confirmation"]
  D --> C
  C -->|Oui| E["Ouvrir les accès et recueillir le brief"]
  E --> F{"Les sources suffisent ?"}
  F -->|Non| G["Question précise au responsable"]
  G --> F
  F -->|Oui| H["Études, offre, proposition en brouillon"]
  H --> I["Revue équipe et vidéo de présentation"]
  I --> J{"Accord client sur cette version ?"}
  J -->|Retour| H
  J -->|Accord| K["Préparer le lot de production"]
  K --> L["Deuxième revue équipe puis client"]
  L -->|Retour| K
  L -->|Accord| M["Lancement en attente de décision"]
```

| Passage | Responsable | Preuve que l'étape suivante peut commencer |
|---|---|---|
| Vente → livraison | Commercial | Périmètre vendu, client rattaché à la bonne fiche, paiement rapproché |
| Accès → collecte | Responsable livraison | Espace attribué au bon dossier, personne invitée, formulaire effectivement reçu |
| Collecte → recherche | Chargé de compte | Offre, cible, exclusions, capacité, pièces et source de chaque réponse |
| Recherche → proposition | Agent puis responsable stratégie | Indices de marché, annonces observables, offre étayée et questions sans réponse consignées |
| Proposition → client | Responsable livraison | Version relue, vidéo associée à cette version et droits d'accès contrôlés |
| Client → production | Client | Accord daté sur le numéro de version, ou refus motivé qui rouvre une révision |
| Production → diffusion | Responsable production puis client | Lot relu, seconde validation, accès et décision de lancement distincte |

### Ce que le dessin ne raconte pas à lui seul

Le commercial sait ce qui a été vendu. La personne qui livre décide si le dossier est présentable. Le client juge la fidélité à son métier et autorise la proposition puis le lot. Le robot peut recevoir un formulaire, préparer un brouillon et traiter une demande de correction. Si l'on confie un arbitrage à un robot, écrire qui tranche une exception et à partir de quelle preuve.

**Exercice.** Prenez la dernière mission qui a attendu dans votre agence. Entourez une flèche sur la carte. Écrivez sous cette flèche le nom d'un rôle, le document attendu et le symptôme visible quand il manque. Faites relire ces trois lignes à la personne qui reçoit le dossier.
