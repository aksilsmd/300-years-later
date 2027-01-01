# Audit technique indépendant — Afterloom

**Date :** 2027-01-01  
**Dépôt :** `aksilsmd/300-years-later`  
**Branche examinée :** `main`  
**Commit de référence :** `47db66a52c4f5b1f27d8195a1548146bd3617c07`  
**Périmètre :** gouvernance du studio IA, suivi d'état, outillage Python, CI et documentation de pilotage.

## Synthèse exécutive

Le dépôt constitue un kit de production remarquablement documenté : contrat d'agent, huit skills, architecture, spécifications, données, garde-fous de confidentialité et workflows CI. Il faut toutefois distinguer la maturité du kit de celle du jeu : le dépôt décrit lui-même le jeu comme non commencé, sans projet Unreal ni build jouable.

Le défaut le plus important trouvé concerne la preuve d'avancement. Avant cette mise à jour, le validateur acceptait n'importe quel chemin existant comme preuve d'un statut `tested`. Ainsi, un fichier source de tests ou une définition de workflow suffisait à justifier « testé », sans démontrer qu'une exécution avait eu lieu. Deux systèmes étaient effectivement déclarés `tested` avec ces types de fichiers. Le validateur a été renforcé et ces deux statuts ont été ramenés à `implemented`.

**Avis : favorable avec réserves sur le kit ; le jeu lui-même n'est pas audité comme logiciel exécutable puisqu'il n'est pas encore présent dans le dépôt.** Aucun résultat de CI n'est revendiqué dans ce rapport.

## Méthode et limites

- Lecture du contrat `AGENTS.md`, de `ARCHITECTURE.md`, de `STUDIO_STATE.md`, de `studio.config.yaml`, des skills `game-studio` et `game-build`.
- Examen de `tools/validate_state.py`, `tools/repo_audit.py`, `tools/doctor.py`, des workflows CI et Security, du backlog et des journaux de décisions/questions.
- Vérification des métadonnées GitHub et du commit de référence.
- Revue contradictoire séquentielle : aucun sous-agent indépendant n'a été lancé.
- **Limite majeure :** je n'ai pas exécuté les scripts dans un clone local ni lancé les workflows GitHub. Les tests ajoutés doivent être exécutés par la CI de la pull request avant fusion.

## Constats

### A-01 — Majeur : preuve d'exécution trop faible

**Fait confirmé.** L'ancien `validate_state.py` vérifiait seulement que le chemin `evidence` existait. Il ne contrôlait pas la nature de la preuve.

**Cas observés dans l'état initial :**
- `landing_page` était au statut `tested`, avec `tests/web/test_landing.py` comme preuve : c'est du code de test, pas un rapport d'exécution.
- `kit_tooling` était au statut `tested`, avec `.github/workflows/ci.yml` comme preuve : c'est une définition de pipeline, pas un résultat CI.

**Correction proposée sur cette branche :**
- `built` exige un rapport sous `docs/runs/` ou `docs/qa/`.
- `tested` exige un rapport d'exécution sous ces mêmes répertoires, et refuse explicitement le code source et les définitions de workflow.
- `validated` exige un rapport Markdown sous `docs/qa/`.
- `released` exige des notes sous `docs/releases/`.
- Ajout de tests unitaires standard-library et branchement dans le job `kit` de la CI.
- Rétrogradation des deux statuts non démontrés de `tested` à `implemented`.

**État :** correction écrite sur la branche ; contre-test automatisé en attente de CI.

### A-02 — Modéré : état de pilotage périmé

**Fait confirmé.** `STUDIO_STATE.md` indiquait une mise à jour au 2026-10-07 et conservait un contexte humain obsolète : le titre public était présenté comme non décidé alors que `QUESTIONS.md` clôturait cette question au 2026-10-08 et que la configuration utilise Afterloom.

**Correction proposée :** date de mise à jour portée au 2027-01-01, titre présenté comme titre de travail choisi avec recherche d'antériorité encore à faire, et liste des actions humaines actualisée. Les statuts fonctionnels du jeu n'ont pas été artificiellement augmentés.

### A-03 — Observation : ne pas confondre kit livré et jeu construit

Le contrat d'architecture et l'état du projet indiquent que le répertoire du jeu Unreal n'est pas encore créé, que la phase courante est A, que le build est `not_started` et que le jeu n'est pas jouable. Cette transparence est saine et doit être conservée. La prochaine vraie preuve de progression du jeu devra venir de P0 : projet Unreal, compilation reproductible, tests Automation et rapport de build.

### A-04 — Modéré : dette historique à revalider

Le backlog contient des points techniques datés d'octobre 2026 (notamment tests réseau/audio, scripts de test référencés, contrôle des valeurs gameplay et cohérence des contrats). Le présent audit n'a pas vérifié chacun de ces points dans les fichiers courants : ils restent donc **à requalifier**, pas à déclarer ouverts ou corrigés sur la seule foi de l'ancienne note.

## Modifications de cette branche

| Fichier | Modification |
|---|---|
| `tools/validate_state.py` | Politique de preuve dépendante du statut |
| `tests/tools/test_validate_state.py` | Cinq tests unitaires de la politique de preuve |
| `.github/workflows/ci.yml` | Exécution des tests unitaires dans le job kit |
| `STUDIO_STATE.md` | Statuts corrigés et contexte rafraîchi |
| `docs/backlog.md` | Constats et suivi ajoutés |

## Plan d'amélioration priorisé

1. **P0 — preuve et CI :** obtenir un passage vert de la nouvelle suite de tests et de tous les contrôles du dépôt avant fusion.
2. **P1 — audit de cohérence :** reprendre les éléments techniques historiques du backlog, vérifier chacun dans le code courant et associer REQ → implémentation → test → rapport.
3. **P1 — première tranche jouable :** réaliser P0 puis une démonstration déterministe « graine → arbre » avant d'investir dans les systèmes multijoueurs ou le contenu artistique.
4. **P2 — performance :** établir des budgets mesurés (CPU, GPU, mémoire, chargements, réseau) et des profils reproductibles avant d'optimiser ; aucune promesse de FPS ne doit être publiée sans capture Unreal Insights/Gauntlet.
5. **P2 — sécurité et conformité :** conserver les scans existants, puis ajouter des preuves datées et une revue de configuration à chaque jalon de publication.

## Risques résiduels et décision

- Le kit reste dépendant de l'exécution réelle de la CI : les modifications de cette branche ne sont pas encore validées par un run.
- Les règles de preuve imposent désormais de créer des rapports dans les répertoires dédiés avant de promouvoir un système à `built`, `tested`, `validated` ou `released`.
- Les anomalies historiques du backlog n'ont pas toutes été re-testées.
- Le jeu n'a pas encore de build jouable ; aucune performance réelle du jeu ne peut donc être mesurée.

**Avis final : favorable avec réserves pour la structure du kit et la correction de traçabilité proposée.** Fusionner uniquement après passage des contrôles CI et revue du diff. Le go/no-go de fusion appartient au propriétaire du dépôt.
