---
name: proposition-campagne
description: "Préparer la direction de campagne soumise à la première revue, avec décisions sourcées, formulaire et présentation locale."
---

# La première décision du client

L’objectif est qu’une personne puisse dire ce qu’on va essayer, ce que l’on comptera et ce qu’on fera de chaque demande. La proposition fixe la direction. La rédaction finale des annonces commence après acceptation de la version exacte.

## Conditions d’entrée

Ouvre `00-collecte/`, les trois rapports de `01-marche/`, le registre et l’analyse de `02-veille/`, et `03-offre/offre.md` sous `travail/<dossier>/`. Si le formulaire, une étude ou l’offre manque, donne son chemin attendu et l’effet de l’absence. Ne fabrique pas de proposition comme si le dossier était complet. Une veille qui a réellement été tentée et documentée peut rester sans annonce : signale sa portée sur l’écran du marché. Si une pièce de périmètre indispensable manque, reste en préparation.

## Construire la direction

1. Crée `04-proposition/vN/`. Dans `interne.md`, consigne zone, titre de métier, prix réellement communiqué, échéance, formats autorisés, budget sur sa période et critères d’une demande retenue. Pour chaque point : source et passage, auteur, date ou version, autorisation de diffusion. Ne convertis jamais une capacité en objectif chiffré. Traite les contradictions dans la collecte avant de réutiliser la phrase ailleurs.
2. Pour chaque angle retenu, documente le doute repéré dans l’étude, le fait client diffusable qui lui répond, le profil, le support autorisé et l’hypothèse testée. Choisis les variantes en fonction des actifs et d’une enveloppe confirmée. Pour tester le nombre d’angles finançables, ouvre [la feuille de dimensionnement](references/dimensionner-le-test.md). Sans budget, prépare une direction et laisse la répartition en attente. Conserve simulations et repères financiers dans la note interne.
3. Écris les décisions qu’un client peut réellement prendre : offre, cible, enseignements de marché, angles, direction créative, ce qui sera lancé, parcours et rôles. Explique un cas précis de tri. Reprends les critères du formulaire du client, y compris ses précisions libres. Toute réponse qui écarte doit correspondre à un motif explicite. Teste aussi un cas limite qui doit continuer.
4. Montre un exemple visuel par angle si le dossier fournit la matière et l’autorisation. Étiquette clairement photo autorisée, illustration de principe ou image de synthèse. Une maquette reste un exemple. Ajoute les questions ouvertes, qui les tranche et leur effet sur le calendrier. Écris `trame-video.md` : ouverture sur le problème, écran à montrer, choix expliqué, prochaine décision. Cette trame accompagne l’enregistrement éventuel, elle ne constitue pas une vidéo enregistrée.
5. Pour une présentation locale responsive, utilise `modeles/proposition.html` et la structure illustrée dans `modeles/direction-exemple.json`. Remplace les données de démonstration par les choix du dossier dans un nouveau `direction.json`. Depuis la racine, lance :

```sh
python3 .claude/skills/proposition-campagne/scripts/rendre.py travail/atelier-demo/04-proposition/v1/direction.json travail/atelier-demo/04-proposition/v1/proposition.html
```

Adapte le dossier et la version de la commande. L’utilitaire construit une page HTML autonome. Les repères de sources servent au contrôle, leurs contenus privés restent dans le dossier. Pour essayer le rendu sans préparation, utilise `modeles/direction-exemple.json` en entrée et un nouveau fichier dans `travail/atelier-demo/` en sortie. Pour joindre un visuel, ajoute à sa section un objet `illustration` avec `fichier` (PNG ou JPEG dans le dossier de la direction), `description` et `legende`. L’image sera embarquée. Vérifie les droits et retire les métadonnées des images avant une diffusion externe. La direction d’exemple résume la v2 de l’exercice fictif, sans remplacer son brief.

## Contrôle et retour

Ouvre la page sur écran de bureau puis sur une largeur de téléphone. Lis-la sans la trame. Retrouve la source de chaque angle et question, ouvre chaque image réellement jointe et vérifie la suite annoncée. Compare le texte public à la liste des faits privés et retirés. Note version, chemin, empreinte, relecteur et décision dans une copie de `modeles/revue.md`. L’acceptation porte sur le fichier effectivement ouvert. Une mise à jour crée une autre version. Répercute les décisions dans la vidéo, les annonces, le formulaire et la prise de rendez-vous. L’envoi et la collecte des décisions restent sous le contrôle du responsable de livraison.
