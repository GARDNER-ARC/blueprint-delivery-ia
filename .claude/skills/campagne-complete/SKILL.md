---
name: campagne-complete
description: "Assembler et contrôler le lot de campagne après validation de la direction : textes, créations, formulaire conditionnel, mesure et revue finale."
---

# Préparer un lot que l’équipe peut relire puis poser

Prends la proposition acceptée et les faits diffusables dans `travail/<dossier>/`. Crée une nouvelle version sous `05-production/lot-vN/`. À partir de `modeles/lot-campagne.md`, remplis `lot.md`. Il tient la version de référence du lot ; les documents client et les fiches de pose sont reconstruits à partir de ses décisions. Une correction se fait d’abord ici.

1. **Reprendre la décision.** Pour chaque angle accepté, cite le passage du brief qui porte l’affirmation et l’observation qui explique le doute. Sépare les variantes de départ et de réserve. Consigne les actifs disponibles, les autorisations et les dépendances bloquantes. Si l’accord sur la direction manque, conserve l’état de préparation.
2. **Produire les annonces.** Applique [annonces-meta](../annonces-meta/SKILL.md). Relie chaque version de texte à son angle, son placement, sa création et son action. La première phrase doit pouvoir être dite par l’établissement. Évite d’ajouter un prix, une disponibilité ou une distinction que l’offre ne prouve pas.
3. **Réaliser les créations.** Écris avant production les critères visuels, les mots réellement autorisés et les formats nécessaires. La [fiche de direction visuelle](references/direction-visuelle.md) aide à choisir la démonstration et à relire les images. Si l’offre prévoit fil et story, compose les deux formats selon leur cadre : 1080 × 1350 et 1080 × 1920 sont des formats de travail de ce kit. Vérifie lisibilité sur téléphone, texte exact, sujet visible, zone libre pour l’interface, fidélité au service, droits, identité et action. Une image d’exemple reste labellisée si l’on ne possède aucun actif autorisé. Signale toute création manquante.
4. **Brancher le formulaire sur papier.** Pour chaque question, dessine une destination par réponse. Lie les critères éliminatoires au brief. Nomme les fins, compte seulement les demandes conformes à la définition acceptée et indique où arrivent les détails utiles au rappel. Joue toutes les branches sur des réponses fictives, y compris un cas limite accepté et une demande hors périmètre.
5. **Préparer la mesure.** Définis les événements et leur source : formulaire soumis, demande retenue, rappel effectué, rendez-vous confirmé, vente rapprochée. Calcule chaque taux sur une période et un dénominateur nommés. Sans volumes ou enveloppe confirmés, les seuils et l’arbitrage de budget restent à décider. Un coût de contact faible peut cacher un mauvais taux de qualification.
6. **Présenter la seconde revue.** Construis une page ou un dossier clair avec le rappel du mandat, les étapes effectivement faites, les angles, la direction acceptée, les annonces, le formulaire, la mesure et les décisions ouvertes. Dans `verification.md`, note quel fichier a été ouvert et quel scénario a été joué. Joins `pose.md` avec les valeurs à saisir, les réglages à vérifier dans l’outil choisi et le propriétaire. Une variable encore inconnue est un prérequis visible.

## Vérifier le formulaire de démonstration

Depuis la racine du dépôt :

```sh
python3 .claude/skills/campagne-complete/scripts/verifier_formulaire.py modeles/formulaire-exemple.json
```

Le cas fictif a quatre fins. Le vérificateur suit les réponses et contrôle le comptage de chacune, détecte une boucle, une destination absente et une branche sans essai. Pour l’adapter, copie le JSON dans le lot de travail puis remplace les questions, les sources et les cas. Confirme en revue que la logique est juste pour le métier. Ce test local ne vérifie pas le formulaire saisi ensuite dans un outil en ligne.

Le dépôt, les envois, les branchements et les achats médias relèvent du dispositif de l’agence. Le travail demandé ici se termine au lot local et à la recette de revue. Sur une activité sans publicité, remplace les créations et le formulaire par les pièces de production et le contrôle de réception convenus.
