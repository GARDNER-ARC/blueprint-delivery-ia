# Livrer avec l’IA

Une heure pour suivre une vraie question d’agence : après la vente, comment transformer ce qui a été promis en une pièce que le client peut examiner, corriger et approuver ? Ce kit transmet le parcours construit chez Lavenue. Le cas de maintenance d’une ensacheuse est entièrement fictif.

**Pour présenter**, ouvrez [la présentation interactive](presentation/index.html) dans votre navigateur après téléchargement et gardez [le conducteur d’une heure](guides/conducteur.md) sous la main. Le [PDF de projection](presentation/masterclass-delivery.pdf) et le [PowerPoint modifiable](presentation/masterclass-delivery.pptx) sont inclus.

**Pour essayer**, ouvrez le terminal dans ce dossier et lancez la commande avec Python 3.10 ou plus récent. Aucun compte n'est nécessaire pour cette démo.

```sh
python3 workflow/demo.py
```

Ouvrez ensuite `travail/atelier-demo/parcours.html`. Repérez la pièce manquante, le retour sur la première proposition, la version acceptée et le rendez-vous encore en attente. Les décisions du simulateur sont préécrites. Pour faire rédiger un dossier par votre assistant, suivez [le premier essai dans Claude Code](guides/installer.md).

## Les sept ressources du cours

| Dans l’appel | Ce que vous emportez | À quoi cela sert chez vous |
|---|---|---|
| 1. Dessiner les passages | [Carte du parcours](guides/carte.md) | Donner un signal de départ, un responsable et une preuve à chaque passage |
| 2. Ouvrir le bon dossier | [Brief rempli](exemples/atelier-demo/brief.md), [fiche de collecte](modeles/collecte.md), [registre de sources](modeles/registre-sources.md) | Rapprocher vente, paiement et périmètre réellement vendu |
| 3. Distribuer le travail de l’IA | [Dix skills](.claude/skills/) et [mode d’emploi](guides/installer.md) | Faire produire des brouillons traçables à partir de sources autorisées |
| 4. Faire prendre une décision | [V1, retour et v2](exemples/atelier-demo/), [gabarit de proposition](modeles/proposition.html), [fiche de revue](modeles/revue.md) | Relier chaque correction et chaque accord à la bonne version |
| 5. Rejouer les deux revues | [Simulateur local et tests](workflow/README.md) | Expliquer ce qu’un doublon, une correction ou un ancien accord doit provoquer |
| 6. Retrouver une panne | [Cinq incidents](guides/terrain.md) et [contrat de raccordement](guides/brancher.md) | Brancher progressivement le CRM, l’espace client et les notifications de votre agence |
| 7. Transposer à une autre offre | [Atelier en une semaine](guides/transposer.md) et [exemple de studio](exemples/studio-maquette/brief.md) | Appliquer les mêmes décisions à une maquette, une restitution ou un contenu |

## Les dix skills fournis

Chaque dossier contient un `SKILL.md` lisible et modifiable. Ils adaptent les dix procédures de livraison à une agence indépendante. Les connexions au CRM, au canal client et aux plateformes de diffusion se configurent dans votre propre environnement privé.

| Skill | Sortie attendue |
|---|---|
| [Piloter la livraison](.claude/skills/piloter-livraison/SKILL.md) | Une carte de passage avec un responsable et une preuve |
| [Onboarder un client](.claude/skills/onboarder-client/SKILL.md) | Un dossier de collecte, les manques et l’ordre de fabrication |
| [Étudier le marché](.claude/skills/recherche-marche/SKILL.md) | Trois études distinctes et des affirmations sourcées |
| [Faire la veille publicitaire](.claude/skills/veille-publicitaire/SKILL.md) | Un relevé d’observations vérifiables et de pistes à essayer |
| [Analyser l’offre](.claude/skills/analyse-offre/SKILL.md) | Une offre articulée avec preuves, contraintes et points à confirmer |
| [Proposer une campagne](.claude/skills/proposition-campagne/SKILL.md) | Une direction écrite, une page à présenter et la trace des décisions |
| [Écrire un script de vidéo de vente](.claude/skills/script-vsl/SKILL.md) | Un texte prononçable, un déroulé visuel et un appel à l’action |
| [Préparer des annonces Meta](.claude/skills/annonces-meta/SKILL.md) | Des annonces rattachées à une direction approuvée et à des preuves |
| [Assembler une campagne complète](.claude/skills/campagne-complete/SKILL.md) | Un lot et un formulaire dont les branches peuvent être vérifiées |
| [Préparer la prise de rendez-vous](.claude/skills/agent-setting/SKILL.md) | Un script de qualification, un passage à l’humain et des cas de test |

**À garder en privé.** Utilisez une copie distincte pour toute vraie mission. Le dossier de sortie `travail/` est exclu du suivi Git. Pour relier vos comptes et vérifier une remise réelle, commencez avec un dossier de test autorisé et une destination que vous contrôlez.
