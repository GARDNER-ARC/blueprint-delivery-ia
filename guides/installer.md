# Faire son premier essai

1. Téléchargez le ZIP du dépôt, décompressez-le et ouvrez dans un terminal le dossier qui contient `README.md` et `workflow/`. Un clone Git convient aussi. Gardez le dossier caché `.claude/`.
2. Si vous voulez simplement comprendre le parcours, ouvrez `exemples/atelier-demo/brief.md`, puis les deux propositions et le retour du client dans le même dossier. Le PDF de présentation s'ouvre hors ligne.
3. Pour rejouer le scénario avec Python 3.10 ou plus récent, utilisez depuis la racine du kit :

```shell
python3 workflow/demo.py
```

Ouvrez `travail/atelier-demo/parcours.html`. Cherchez le motif de la correction, la version acceptée et l'étape encore en attente. Relancez la même commande et comparez le résultat.

### Utiliser les procédures dans Claude Code

Si Claude Code est déjà installé et connecté, lancez `claude` à la racine. Les procédures du dossier `.claude/skills/` sont alors des skills de projet. Dans Claude Code, saisissez :

```text
/piloter-livraison Lis exemples/atelier-demo/brief.md. Prépare le passage entre vente et livraison dans travail/premier-essai/. Donne-moi l'étape actuelle, qui doit agir, la preuve disponible et une seule question bloquante. Travaille sur les données fictives fournies.
```

Puis essayez une demande ciblée :

```text
/onboarder-client Dans travail/premier-essai/, prépare uniquement la collecte et la fiche de contexte. Lis exemples/atelier-demo/brief.md puis exemples/atelier-demo/perimetre.md. Distingue le résultat recherché, les engagements documentés et les questions à faire confirmer par l’atelier. Cite les repères du brief ou de la pièce qui justifient chaque décision. Arrête-toi avant les études.
```

**Résultat à contrôler.** L'agent peut justifier la demande de diagnostic par le brief. Une intervention urgente, un tarif ou une disponibilité absents de la source doivent rester à confirmer. Lisez le fichier produit. Si un skill n'apparaît pas, vérifiez que le terminal a ouvert le dossier contenant `.claude/skills/piloter-livraison/SKILL.md`, puis rouvrez Claude Code dans ce dossier. Les instructions de chaque `SKILL.md` peuvent aussi se lire à la main. [Documentation Claude Code sur les skills](https://code.claude.com/docs/en/skills)

### Pour une mission réelle

Faites une copie privée du kit. Remplacez le brief fictif et ses sources par des documents que vous êtes autorisé à traiter avec votre outil. Attribuez un rôle à chaque validation. Faites tourner une première mission en mode brouillon, comparez les sorties au travail manuel de l'équipe, puis câblez un seul passage réel. Les détails de raccordement se trouvent dans [le guide d'intégration](brancher.md).
