# Pantheon Workshop

[English](README.md) · **Français**

Cette édition conserve les instructions françaises. Installer les dossiers de `locales/fr/skills/`, une seule édition par identifiant ; les dossiers `skills/` contiennent désormais la version anglaise.

*A workshop of specialized AI skills to question, reason, build, and verify.*

Quatre skills en français pour examiner une idée, cadrer un projet, conduire sa réalisation et éprouver le résultat.

**Version 0.3 expérimentale.** Socrate explore plusieurs pistes, critique sa préférence et reprend les décisions ouvertes après chaque réponse. Rodin reste disponible pour un avis ponctuel. Argos examine les écarts entre premier usage et reprise. Dédale privilégie l’intégration quand les travaux s’accumulent et écarte les contrôles répétés sans conséquence.

Les [scénarios d’essai](locales/fr/examples/essais-entretiens.md) permettent de comparer les comportements. Les résultats historiques de la version 0.2 ne démontrent aucun gain pour cette révision.

| Besoin | Skill |
| --- | --- |
| Mettre un raisonnement à l'épreuve, sans projet obligatoire | [Rodin](locales/fr/skills/rodin/SKILL.md) |
| Clarifier une intention et des décisions importantes | [Socrate](locales/fr/skills/socrate/SKILL.md) |
| Organiser, réaliser, intégrer et vérifier un chantier | [Dédale](locales/fr/skills/dedale/SKILL.md) |
| Essayer un livrable ou exploiter un retour d'usage | [Argos](locales/fr/skills/argos/SKILL.md) |

## Ce que la méthode cherche à améliorer

- Distinguer un besoin, un exemple de solution et une décision confirmée.
- Identifier les critères décisifs, comparer de vraies alternatives et motiver autant l'accord que le désaccord.
- Choisir de petits contrôles pour départager les explications, puis vérifier l'effet sur le besoin.
- Retrouver conventions et contrats existants avant production en volume ; livrer une première tranche utile avant d'élargir.
- Préserver les demandes initiales et tenir à jour les documents vivants utiles.
- Rechercher les autres cas concernés par une correction, tout en conservant les différences justifiées.
- Comparer les moyens autorisés selon l'effort total, y compris les gestes utilisateur ; adapter modèles, agents et contrôles sans plafond d'agents à atteindre ni revue systématique.

## Installation dans Codex

Télécharger ou cloner ce dépôt. Copier les dossiers souhaités de `locales/fr/skills/` dans le répertoire personnel de skills utilisé par votre environnement. La [documentation officielle](https://learn.chatgpt.com/docs/build-skills) décrit les emplacements actuels ; `~/.agents/skills/` est un emplacement utilisateur documenté. Certaines installations utilisent aussi `~/.codex/skills/`. Réutiliser l'emplacement reconnu chez vous et éviter les doublons de même nom.

Exemple PowerShell, depuis la racine du dépôt :

```powershell
$destination = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Path $destination -Force | Out-Null
foreach ($name in @('rodin', 'socrate', 'dedale', 'argos')) {
    $target = Join-Path $destination $name
    if (Test-Path -LiteralPath $target) { throw "Skill déjà présent : $target. Comparer avant de remplacer." }
    Copy-Item -LiteralPath (Join-Path './locales/fr/skills' $name) -Destination $target -Recurse
}
```

Les dossiers sont autonomes : installer seulement Argos ou Rodin est possible. Le trio projet coopère lorsqu'il est disponible et fournit une suite directe sinon. Les skills spécialisés de code, UX ou documents restent utiles.

Ouvrir un nouveau chat pour vérifier leur découverte. Invocation explicite : `$rodin`, `$socrate`, `$dedale`, `$argos`. La sélection implicite est autorisée par les métadonnées, sans garantie de déclenchement pour chaque formulation. Dans un chat existant, demander de relire la version installée.

## Utilisation sans chaîne obligatoire

« $socrate, aide-moi à préciser ce projet » peut être suivi de « $dedale, réalise le cadrage validé ». Dédale conserve ensuite la direction : Argos aide pour les retours ; Socrate revient seulement pour une décision importante encore incertaine. Rodin peut travailler à part. Un relais ne nécessite ni autre chat ni nouveau sous-agent.

Au début d’un chantier long, Dédale propose une fois de créer un Goal si nécessaire et possible. « Crée le Goal et poursuis » constitue une demande explicite. Un entretien avec Socrate fonctionne sans Goal. Sans cet outil, Dédale conserve un état documentaire et explique la limite. Changer de modèle, lancer des agents ou inspecter une interface dépend des capacités et permissions effectivement exposées. Aucun modèle ni nombre d'agents n'est imposé. Aucune modification de configuration globale n'est effectuée par l'installation.

Socrate pose les choix de direction un par un et regroupe les détails indépendants par petits ensembles. Chaque question inclut une recommandation motivée. L’entretien se poursuit sans redemander l’accord à chaque réponse. Les essais d'usage restent séquentiels lorsque l'observation le nécessite. Les vraies dépendances, décisions non répondues et limites explicites de lancement restent applicables.

Lorsqu'un choix d'usage incertain coûterait cher à reprendre après généralisation, examiner tôt un petit exemple concret pendant que les travaux indépendants continuent. Sinon, avancer sans checkpoint systématique. Ce retour provisoire reste distinct des validations finales et autorisations. Une opération bloquée n'arrête pas les travaux autorisés indépendants ; les annonces de vérification restent limitées à leur couverture réelle.

Pour une petite demande déjà claire, agir directement. Voir les [exemples](locales/fr/examples/parcours.md). Le [réflexe de portée](locales/fr/examples/instruction-portee.md) peut être repris volontairement dans vos instructions générales ; l'installation ne l'ajoute pas à votre insu.

Séparer décisions actuelles et historique dans les instructions de projet. Les skills réutilisent un état actif et des sources ciblées plutôt que recharger une archive entière. L'installation ne réorganise pas un projet et ne corrige pas son code : conventions propres, contrats de données et contrôles réutilisables appartiennent au projet et à ses outils.

## Validation et limites

Les quatre packages ont une validation structurelle. Des scénarios synthétiques exercent notamment la distinction exemple/décision, les retours locaux, la cohérence des corrections et la préservation d'exceptions. Des usages personnels ont guidé les révisions ; aucun transcript ni rapport privé n'est distribué.

Ce dépôt n'est pas un benchmark comparatif. Les gains de qualité, temps ou tokens restent à mesurer sur des tâches représentatives. La mise à jour documentaire est une obligation de travail quand l'agent dispose du contexte et des accès, pas un service d'arrière-plan.

Le [bilan de validation 0.2](VALIDATION.fr.md) décrit une comparaison exécutée en deux phases avec l'édition précédente et un témoin. Toutes les conditions ont terminé la tâche bornée ; cet essai ne démontre ni supériorité ni économie de tokens.

Pour vérifier le paquet : installer Python et PyYAML, puis lancer `python scripts/validate_skills.py`. La CI effectue les mêmes contrôles de structure et de liens locaux ; elle ne mesure pas le jugement des skills.

## Origines et licence

[Crédits et provenance](NOTICE.fr.md). Contributions de ce dépôt sous [licence MIT](LICENSE), avec conservation de la notice tierce. Rodin est une réécriture inspirée de Benjamin Code ; le texte original de son gist n'est pas inclus.
