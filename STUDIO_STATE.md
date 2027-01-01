# Studio state / État du studio

> **EN —** The single source of truth for where the project actually stands. Status claims must be supported by evidence appropriate to that status. A test file is not proof that a test ran.
>
> **FR —** Source de vérité unique de l'état réel du projet. Chaque statut doit être étayé par une preuve adaptée. Un fichier de test ne prouve pas que le test a été exécuté.

## Status vocabulary / Vocabulaire des statuts
`planned` → `specified` → `implemented` → `built` → `tested` → `validated` → `released`

| Status | Means / Signifie | Evidence required / Preuve exigée |
|---|---|---|
| `planned` | decided, not described yet | — |
| `specified` | a design document defines it | the document or data path |
| `implemented` | code exists | the source/project path |
| `built` | it compiles / the project builds | a build report under `docs/runs/` or `docs/qa/` |
| `tested` | its tests ran and passed | an execution report under `docs/runs/` or `docs/qa/` |
| `validated` | it passed its gate | a Markdown report under `docs/qa/` |
| `released` | it is in a published build | release notes under `docs/releases/` |

```yaml state
project:
  phase: A
  gates_passed: [G0]
  playable: false
  build_status: not_started
  updated: 2027-01-01

systems:
  temporal_core:    { status: specified, evidence: docs/design/40_TECHNICAL_DESIGN.md }
  multiplayer:      { status: specified, evidence: docs/design/40_TECHNICAL_DESIGN.md }
  game_loop:        { status: specified, evidence: docs/design/20_GAME_DESIGN_PARAMETERS.md }
  world_content:    { status: specified, evidence: docs/design/21_WORLD_LEVEL_DESIGN.md }
  ageing_recipes:   { status: specified, evidence: data/recipes }
  clip_machine:     { status: specified, evidence: docs/design/12_SCENARIOS.md }
  voice_streamer:   { status: specified, evidence: docs/design/32_UX_UI_SPEC.md }
  compliance:       { status: specified, evidence: legal/README.md }
  media_pipeline:   { status: specified, evidence: data/shotlist.json }
  peoples_and_faith: { status: specified, evidence: docs/design/13_PEUPLES_DIEUX_ET_PHENOMENES.md }
  weather_disasters: { status: specified, evidence: data/tuning.json }
  narrative_novel:  { status: specified, evidence: docs/design/14_ROMAN_LIVRE_DES_TRACES.md }
  design_system:    { status: specified, evidence: design-system/tokens.css }
  requirements:     { status: specified, evidence: docs/specs/10_SPEC_FONCTIONNELLE.md }
  landing_page:     { status: implemented, evidence: marketing/landing-react/src/App.tsx }
  kit_tooling:      { status: implemented, evidence: tools/repo_audit.py }
```

## Human context / Contexte humain
- Public title / Titre public : Afterloom (titre public de travail ; recherche d'antériorité à faire avant annonce).
- Engine / Moteur : Unreal Engine 5.8 (ADR 0012).
- Autonomy / Autonomie : see `studio.config.yaml` · decisions: `DECISIONS.md` · open questions: `QUESTIONS.md`.
- Last session / Dernière session : 2027-01-01 — audit technique indépendant et renforcement des preuves d'état.
- Waiting on the human / En attente de l'humain : validation de la recherche d'antériorité du titre ; compte Epic et installation d'Unreal via le launcher ; dépôt privé pour `game/Content/` ; compte Steamworks avant la phase de lancement.
- Open risks / Risques ouverts : R14 visibility, R19 realism budget, R06/R07 scope and time (`docs/design/52_RISK_REGISTER.md`).
- Measured time and AI usage / Temps et consommation IA mesurés : not yet measured; start recording at P0 (see guide 03).
