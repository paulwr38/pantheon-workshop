# Choisir les moyens pendant le chantier

Optimiser le coût total d'un résultat accepté : contexte, raisonnement, outils, coordination, vérification et reprises. Le moins de tokens par appel ne garantit ni le coût ni le temps le plus bas. Les quotas d'abonnement ne se déduisent pas automatiquement des tarifs API.

## Modèles actuels

À chaque nouveau lancement conséquent, vérifier les modèles et réglages réellement exposés dans l'environnement, puis consulter une recommandation officielle actuelle pour cette surface. Réutiliser une vérification récente de la même session si elle reste pertinente. Actualiser après un changement de disponibilité, une nouvelle version significative ou un résultat qui remet le choix en cause ; ne pas refaire une recherche web à chaque petite sous-tâche.

Sources de départ, à ouvrir seulement pour ce besoin :

- [Modèles dans ChatGPT Work et Codex](https://learn.chatgpt.com/docs/models?surface=app).
- [Sélection des modèles](https://developers.openai.com/api/docs/guides/model-selection), à adapter à la surface réellement utilisée.
- [Sous-agents dans Codex](https://learn.chatgpt.com/docs/agent-configuration/subagents).

Utiliser le skill de documentation officielle s'il est disponible et pertinent. Ne pas charger un catalogue entier quand quelques options suffisent. Les noms de modèles et recommandations vieillissent : ne pas figer une table de routage dans le goal. Noter date, sources, options disponibles et choix appliqué dans le document du projet. Si les sources sont inaccessibles, déclarer cette limite et utiliser les capacités vérifiées, sans inventer une recommandation à jour.

Choisir modèle **et effort de raisonnement** selon ambiguïté, difficulté, dépendances, contexte nécessaire, conséquence d'erreur et facilité de vérification :

- Extraction bornée, classement ou transformation mécanique : modèle léger si le contrôle est fiable, ou outil déterministe lorsque plus approprié.
- Travail courant bien cadré : modèle polyvalent avec effort proportionné.
- Arbitrages difficiles, diagnostic transversal ou incertitude élevée : modèle plus capable dès le départ si cela évite des reprises coûteuses.
- Lecture visuelle ou interaction avec des applications : privilégier les capacités adaptées et les outils disponibles.

Tester un pilote représentatif avant un gros volume lorsque le choix est incertain. Comparer à qualité suffisante, en comptant corrections et contrôles. Augmenter les moyens pour un échec de capacité ; corriger d'abord un manque de contexte, une source inaccessible ou une mauvaise intégration. Ne pas produire de pourcentage d'économie sans mesure comparable.

Appliquer les réglages via les paramètres exposés et autorisés. Pour les sous-agents, sélectionner explicitement le modèle et l'effort adaptés lorsque l'outil le permet, plutôt que laisser hériter systématiquement le réglage du coordinateur. Respecter les contraintes de contexte associées à ce choix. Si changer le modèle principal nécessite une action dans l'interface, expliquer la recommandation ; ne pas prétendre l'avoir changé ni modifier la configuration générale sans demande.

## Délégation proportionnée

Le plafond d'agents est une capacité, pas un objectif. Vérifier le plafond effectif annoncé par les outils ; ne pas supposer que la valeur configurée ailleurs est active ici. Adapter le nombre de travailleurs aux branches indépendantes et à la capacité d'intégrer leurs résultats. Élargir si le travail le justifie, réduire ou regrouper si la coordination prend le dessus.

Déléguer lorsqu'une mission indépendante, une lecture volumineuse, une compétence spécifique ou une contre-expertise utile justifie son contexte et son contrôle. Garder ensemble une petite tâche ou des étapes fortement dépendantes. Ne pas lancer systématiquement un exécutant, un critique et un critique du critique pour chaque détail.

Chaque mission contient : objectif borné, contexte nécessaire, entrées accessibles, décisions déjà fixées, exclusions, interfaces ou fichiers concernés, résultat attendu et preuve de réussite. Le retour contient conclusions, sources ou changements, preuves et limites ; les gros logs restent dans un artefact référencé.

Conserver une trace brève par mission dans le suivi existant : identifiant ou rôle, résultat attendu, modèle/effort/mode de contexte effectivement demandés à l'outil quand ces paramètres sont exposés, retour d'acceptation accessible et preuve obtenue. Distinguer paramètres demandés, hérités ou non exposés ; ne pas prétendre attester le modèle exécuté quand l'outil ne le montre pas. Pour une reprise ou réaffectation, noter l'écart visé et l'information nouvelle attendue, sans recopier tous les échanges.

Privilégier un contexte neuf avec un brief suffisant pour une mission autonome. Hériter de l'historique seulement si sa valeur justifie sa taille et si le réglage du modèle le permet. Réutiliser un agent déjà compétent sur le sujet plutôt que multiplier les démarrages. Éviter la sous-délégation récursive sans besoin réel et périmètre contrôlé.

Découper par résultat cohérent : par exemple un parcours d'import vérifiable, plutôt qu'un agent pour le bouton, un autre pour sa validation et un autre pour la sauvegarde interdépendante. Attribuer des responsabilités d'écriture distinctes ; coordonner ou séquencer les modifications des mêmes fichiers et données.

Le coordinateur reste propriétaire de la cohérence globale et de la mémoire partagée. Il examine les rapports, vérifie les sorties et teste l'intégration. Des agents isolément satisfaits ne prouvent pas un parcours complet fonctionnel. Réunir des missions lorsque les échanges répétés, les contradictions ou les reprises indiquent une fragmentation excessive.

Évaluer l'efficacité à partir des progrès et preuves produits par rapport à l'effort de coordination, pas du nombre d'agents occupés. Si les reprises n'apportent rien de nouveau, réduire le périmètre du diagnostic, réunir les responsabilités dépendantes ou changer de méthode avant de relancer. Utiliser les mesures de temps ou de consommation par mission si elles sont disponibles ; sinon garder cette limite visible et ne pas annoncer une allocation optimisée sur la seule foi des choix consignés.

## Alléger le contexte

Lire les sources et références à la demande, sans réinjecter tous les skills ni tous les logs. Garder les décisions et preuves utiles dans la mémoire du projet ; transmettre seulement les éléments nécessaires à chaque mission. Utiliser les outils directs pour les vérifications triviales. Rechercher et déléguer sans dupliquer les mêmes investigations.

Réserver les revues indépendantes aux risques, incertitudes et interfaces qui les justifient. Donner une estimation avant une expérience coûteuse lorsque les données le permettent ; respecter un budget explicitement fixé, sans inventer de plafond à la place de l'utilisateur.
