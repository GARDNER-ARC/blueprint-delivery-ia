---
name: agent-setting
description: "Construire et tester hors canal l’assistant de qualification et de prise de rendez-vous propre à l’offre acceptée."
---

# Préparer l’assistant qui traite les demandes

Lis la dernière direction acceptée, le formulaire, l’action promise, les faits diffusables et les limites. Écris dans `travail/<dossier>/06-setting/`. L’assistant parle pour le prestataire identifié dans le brief et se présente honnêtement.

1. Dans `faits.md`, prépare une base courte de faits approuvés avec leur portée et leur source. Les notes internes, les tarifs de l’agence et les informations sur d’autres dossiers sont exclus du contexte utilisé en réponse.
2. Dans `intentions.md`, écris une ligne par demande fréquente : déclencheur observable, faits autorisés, réponse simple, seule question utile, action, motif éventuel de reprise humaine. Inclus prix demandé, créneau, informations pratiques, objection, demande mixte, désaccord et sortie de périmètre.
3. Dans `instructions.md`, demande au modèle de retourner le **brouillon**, l’**action proposée**, les **repères de faits** et l’**état suivant**. Les états couvrent au moins qualification, attente d’une réponse, passage à un humain, réservation observée, arrêt. La réponse couvre d’abord la question posée. Un créneau souhaité ou un clic ne confirme pas un rendez-vous.
4. Sur opposition claire, mémorise l’arrêt des relances. Sur demande d’un humain, mémorise le passage de main et la raison utile. Sur question sensible hors compétence, passe à une personne habilitée selon la procédure du prestataire. Si l’agenda n’est pas relié, propose uniquement l’alternative prévue par le parcours. Vérifie que le rappel revient à la personne désignée.
5. Prends `modeles/recette-setting.md`, joue tous les échanges hors messagerie, puis ajoute le cas spécifique au métier. Pour la démo : arrêt intermittent d’ensacheuse, autre machine et demande de dépannage immédiat doivent conduire à trois suites compréhensibles. Pour chaque tour, compare la réponse et l’état avec l'attendu. Enregistre la preuve de recette et les faits manquants dans `tests.md`.

**Exemple de consigne de test à copier dans Claude Code.** « Lis uniquement les faits publics et le formulaire validé. Joue une question de prix suivie d’une demande de rappel, puis une opposition. Donne l’état après chaque tour et montre ce qui se passerait si le dernier message arrivait deux fois. » Le résultat reste une simulation locale. Un branchement réel nécessite le canal, le responsable de reprise, les permissions et les tests de remise propres à l’agence.
