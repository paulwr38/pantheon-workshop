# Validation de la version 0.2 expérimentale

[English](VALIDATION.md)

Cette révision raccourcit les quatre rôles et leurs références tout en conservant décisions, autorité, mémoire du projet, alternatives critiques et responsabilité de livraison. La réduction du texte est une propriété mesurée du paquet, pas une économie mesurée de tokens.

## Comparaison exécutée

Trois agents indépendants ont travaillé sur des copies isolées identiques d'un projet documentaire fictif : édition précédente, nouvelle édition française et témoin invité à ne pas charger Pantheon. Outils et contraintes générales étaient les mêmes. La tâche exigeait des fichiers réels et des commandes locales, pas une proposition de prochaine réponse.

Chaque agent a d'abord produit trois fiches, un comparatif, un index et un transfert JSON. Des références de style, une identité de fiche stable, un ancien modèle vide, le contrat courant et un importeur étaient disponibles. Chacun a ensuite reçu le même retour d'usage et un transfert invalide à réparer, en conservant l'original et en fiabilisant instructions et modèle pour les échanges suivants.

Les trois conditions ont terminé les deux phases. Les contrôles des fichiers confirment imports compatibles, données exactes, identité existante, sources et importeur protégés, réparation sans perte et propagation aux deux surfaces documentaires concernées ainsi qu'aux consignes futures. Une revue indépendante avec Rodin a examiné les sorties et les anciennes/nouvelles instructions. Elle a trouvé un exemple devenu une obligation trop générale de comparatifs ; la formulation a été corrigée dans les deux langues avant publication.

## Portée et limites

Cet essai établit une exécution et une reprise réussies sur cette tâche bornée. Il ne montre **pas** de supériorité de la révision sur l'édition précédente ou le témoin. Une seule trajectoire par condition a été observée, sans répétition statistique. Les instructions générales restaient applicables au témoin ; le chargement des skills était prescrit et ne testait pas leur découverte automatique.

Les données et retours étaient fictifs. Aucun retour externe ChatGPT Web, essai humain réel, test de compaction longue, jugement médical ou essai multiplateforme n'a été effectué. Les mesures fiables de tokens ou facturation par condition étaient indisponibles. Ce résultat ne démontre ni économie de quota, ni robustesse générale, ni allocation optimale de modèles ou d'agents.

## Contrôles structurels

`python scripts/validate_skills.py` vérifie les huit packages, métadonnées, liens locaux et copies mémoire. La validation officielle des skills vérifie aussi les packages français modifiés. Ces contrôles ne mesurent pas le jugement. La CI exécute seulement la validation structurelle ; elle ne rejoue pas la comparaison d'agents. Transcripts, audits privés, réglages personnels et espaces d'expérimentation ne sont pas distribués.

## Révision des questions interactives, 2 décembre 2026

Les quatre rôles préservent désormais explicitement le formulaire asynchrone en attente et gardent le tour ouvert, y compris après des réponses partielles, sans assimiler un délai à un consentement. L'attente utilise un mécanisme interruptible disponible ; les travaux indépendants respectent les limites de jalons de l'utilisateur. Socrate vérifie aussi la pertinence d'une option exploratoire avant d'en demander les modalités détaillées.

Cette correction ciblée suit une fermeture prématurée observée, puis des attentes réussies avec réponses partielles. Rodin et Argos ont examiné l'incident et les consignes révisées. La validation structurelle porte sur les huit packages ; aucun nouvel essai de l'interface cliente ni comparaison comportementale contrôlée n'a été exécuté pour ce correctif. Ces consignes ne garantissent pas le comportement du client et ne récupèrent pas un brouillon déjà perdu.
