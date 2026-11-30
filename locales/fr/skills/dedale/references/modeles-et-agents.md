# Choisir les moyens au coût complet

Le coût utile comprend contexte, raisonnement, outils, coordination, contrôles et reprises jusqu'à un résultat accepté. Ni le prix par appel, ni le nombre d'agents, ni le compteur de tests ne suffit. Ne pas convertir quotas d'abonnement en tarifs API ou en tokens supposés.

## Modèles et effort

Pour un lancement conséquent, vérifier les réglages réellement exposés et une recommandation officielle actuelle adaptée à cette surface. Réutiliser une vérification récente pertinente ; actualiser après changement de disponibilité ou résultat remettant le choix en cause, sans recherche systématique par sous-tâche.

Sources à consulter pour ce besoin seulement : [modèles de l'app](https://learn.chatgpt.com/docs/models?surface=app), [sélection des modèles](https://developers.openai.com/api/docs/guides/model-selection), [sous-agents](https://learn.chatgpt.com/docs/agent-configuration/subagents). Si inaccessibles, utiliser les capacités vérifiées et signaler la limite.

Choisir modèle et effort selon ambiguïté, dépendances, conséquence d'erreur et facilité de contrôle : outil déterministe pour un calcul ou une transformation fiable ; modèle léger pour travail borné vérifiable ; polyvalent pour travail courant ; plus capable pour diagnostic ou arbitrage difficile ; capacités visuelles adaptées pour l'UI. Un manque de données ou de raccord demande d'abord le bon contexte, pas un modèle plus cher.

Si le choix est incertain avant volume, éprouver un pilote et compter ses corrections. Appliquer les paramètres autorisés de l'outil ; pour une mission indépendante, choisir explicitement modèle et effort lorsque disponibles, avec le mode de contexte compatible. Ne pas modifier une configuration globale sans demande. Tracer brièvement choix, date et paramètres demandés ou hérités ; ne pas prétendre attester un modèle exécuté si l'outil ne l'expose pas.

## Missions et intégration

Le plafond effectif d'agents est une capacité, pas une cible. Déléguer des résultats indépendants ou une contre-expertise justifiée par le risque. Une petite vérification ne demande pas un agent. Un contexte neuf avec brief ciblé convient à une mission autonome ; hériter seulement si l'historique apporte plus que son coût.

Le brief précise résultat, entrées, décisions, exclusions, interfaces, périmètre d'écriture et preuve attendue. Le retour fournit écarts, changements, preuves et limites, avec gros logs référencés. Le coordinateur accepte ou fait reprendre, puis intègre ; aucun rapport individuel ne prouve l'ensemble.

Réutiliser les agents compétents et réunir les missions trop dépendantes. Réduire, regrouper ou arrêter les branches redondantes lorsque leurs échanges coûtent plus que l'information nouvelle. Sérialiser les mutations communes, pas tous les travaux. Ne pas lancer exécutant, critique puis critique du critique par défaut.

Pendant une attente externe, employer l'outil d'attente adapté et son curseur si disponible ; éviter les snapshots répétés sans changement. Ne pas fabriquer des revues pour rester actif. Rapporter les mesures réellement accessibles ; sans mesure comparable, aucune économie chiffrée ni allocation « optimisée » n'est démontrée.
