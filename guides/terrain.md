# Cinq incidents pour tester votre chaîne

Ces situations sont tirées de la construction du système. Les exemples de réparation sont reformulés pour être réutilisables. Ouvrez d'abord la trace qui permet de choisir entre deux explications. Une capture d'écran seule permet rarement de savoir si une action est partie.

| Ce que l'équipe voit | Où regarder en premier | Réparation à tester |
|---|---|---|
| Le commercial voit le paiement encaissé. Le client attend son accès. | Ligne d'encaissement puis état « payé » sur la fiche mission. Les deux ont pu diverger. | Rapprocher le paiement de la bonne mission. Rejouer le même événement et compter les accès préparés. |
| Une proposition cite des habitudes de marché que personne ne peut retrouver. | Registre des sources et contenu réellement lu. Une page de recherche bloquée ne prouve aucune observation. | Reprendre l'observation avec un accès autorisé ou consigner l'indisponibilité. Retirer l'affirmation si elle reste sans source. |
| Un dépôt de pièces volumineuses empêche toute la proposition de sortir. | Dernière pièce traitée, taille, statut de lecture et motif d'arrêt. | Limiter la lecture pièce par pièce. Consigner l'omission, déterminer si la pièce est décisive et demander une version lisible au besoin. |
| Un message de bienvenue part deux fois dès qu'on relance. | Journal des demandes et accusés d'envoi pour la même mission, y compris les autres déclencheurs. | Donner la même clé métier aux chemins concurrents. Tester une coupure entre remise au fournisseur et écriture de l'accusé. |
| Le client valide le lot, puis le dossier disparaît du suivi. | Décision client, état de la tâche suivante et règle du rendez-vous de lancement. | Distinguer « en attente d'une décision » et « annulé ». Nommer le responsable du déblocage et vérifier qu'il retrouve la tâche. |

### Ce qui a vraiment été éprouvé

Sur un dossier fictif, l'équipe a suivi la fabrication d'une proposition sur serveur, un retour motivé, la fabrication d'une version corrigée, la validation client puis la préparation et la seconde revue du lot. Les clics de revue ont été simulés, la vidéo était un substitut de test et le robot a été relancé manuellement. La réception de bout en bout dans un véritable canal client et un départ entièrement autonome après le formulaire restaient à confirmer dans cet essai. Le rendez-vous de lancement est resté en attente.

### Quel test mérite demain matin ?

Prenez un dossier et faites formuler à deux collègues ce que « terminé » veut dire. Si l'un dit « le fichier existe » et l'autre « le client a approuvé la version », vous avez trouvé le passage à clarifier. Écrivez un test où la version existe mais où l'accord manque. Le bon résultat est un brouillon consultable et une décision encore attendue.
