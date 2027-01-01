# Afterloom · Le marché à l’ombre / A market in the shade

[Français](../README.fr.md) · [English](../README.md) · [C01](../data/contracts/chapter_1_2.json) · [Recette / Recipe](../data/recipes/core_vegetation.json)

> **Planche 01 — La graine.** « Tu vois la place vide près du puits ? Laisse-la vide. Je viens d’y planter notre toit. »
>
> **Board 01 — The seed.** “See that empty space by the well? Keep it clear. I just planted our roof.”

Proposition de mise en scène sur papier. Le puits sert de repère narratif. Les étapes ci-dessous suivent la recette `seed` en plein soleil.
Paper storyboard. The well is a narrative landmark. The sequence follows the sunlit `seed` recipe.

| An / Year | Cadrage et action | Framing and action |
| --- | --- | --- |
| 0 · Aube | Gros plan sur une main qui tasse la terre. Le puits reste à gauche. | Close on a hand pressing the soil. Keep the well on the left. |
| 300 · Bannières | Même axe. Un étal glisse sous les branches. Vérifier l’ombre au marché. | Match the frame. A stall slides under the branches. Check the market objective. |
| 600 · Vapeur | Travelling arrière. Les roues des charrettes contournent le grand arbre. | Pull back. Cart wheels skirt the big tree. |
| 900 · Néon | Le puits est à sec. Sous l’arbre ancien, deux gravures se répondent. | The well is dry. Two carvings on the ancient tree form a conversation. |

« Rendez-vous ici. » / “Meet me here.”

« J’y suis. » / “I’m here.”

[Répliques du musée / Museum lines](../data/phrases/chronicle_fr_en.json) · `CHR_TREE_02`

## Atelier

**Planche 02 · Test à deux / Two-person playtest**

![Plan coté du marché avec deux plantations possibles / Market plan with two planting sites](assets/market-plan.svg)

1. **An 0** — Choisir A ou B sur la grille. Ne communiquer que les coordonnées et le nom du marché. / Pick A or B. Tell your partner only the coordinates and the market name.
2. **An 300** — Placer le pion arbre, mesurer sa distance au marché, puis au chemin et à la statue. / Place the tree and measure from it to the market, path and statue.
3. **Rejouer** — Déplacer la statue en (6, 11). Quel objectif change ? / Move the statue to (6, 11). Which objective changes?

<details>
<summary>Corrigé / Answer key</summary>

A est à 6 du centre, dans le rayon de 8. La statue est à 8 de A (maximum 10), le chemin à 4 (maximum 6). B est à 11 du centre et manque l’objectif principal. Après déplacement, A perd uniquement le bonus de la statue.

A lies 6 units from the center, inside the radius of 8. The statue is 8 from A (limit 10), the path 4 (limit 6). B misses the main objective at 11. Moving the statue costs A only the statue bonus.

La variante à +300 ne change pas le type requis. / All three +300 variants count as a tree.

```mermaid
flowchart TD
  A["Graine au soleil / Sunlit seed"] --> B{"An / Year 300"}
  B -->|"50%"| C["Chêne / Oak"]
  B -->|"30%"| D["Pin / Pine"]
  B -->|"20%"| E["Arbre-canard / Duck tree"]
  C --> F["tree · C01"]
  D --> F
  E --> F
```
</details>

## Workflow de revue / Review workflow

```mermaid
flowchart LR
  A["Contrats + récits / Stories"] --> B["validate_data"]
  B --> C["Relecture / Review"]
  D["React + Vite"] --> E["Playwright · FR + EN"]
  E --> C
  C --> F{"Accord humain / Approval"}
  F -->|Oui / Yes| G["Pages · manuel / manual"]
  F -->|Non / No| H["Révision / Revise"]
```

### Captures de la page / Website screenshots

Depuis la racine du dépôt, avec Node 22 et Python dans un environnement virtuel. / From the repository root with Node 22 and a Python virtual environment.

```sh
(cd marketing/landing-react && npm install && npm run build)
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tools/preview_landing.py
```

Le script vérifie les liens de langue et génère deux captures locales dans `build/preview/`. / The script checks language links and saves two local captures under `build/preview/`.

| Fichier / File | Format | Contrôle / Check |
| --- | --- | --- |
| afterloom-fr.png | 1440 × 900 | Accueil français / French homepage |
| afterloom-en.png | 390 × 844 | Accès direct en anglais / English deep link |

Ces captures montrent le site web. Toute publication de média exige une [validation humaine](../media/APPROVALS.md). / These are website previews. Media publication requires [human approval](../media/APPROVALS.md).

### Aperçus du site / Website previews

Captures Chromium de la page web approuvées pour ce dépôt par le propriétaire dans sa demande. / Website screenshots requested for repository documentation.

[![Site web sur ordinateur, français](assets/site/afterloom-fr.png)](assets/site/afterloom-fr.png)

<img src="assets/site/afterloom-en.png" alt="English mobile website" width="300">

[Ouvrir la galerie des quatre époques](livre/interface.md) · [Lire La pierre qui buvait](livre/README.md)
