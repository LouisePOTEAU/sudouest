# sudouest

Package Python qui indique si un mot, une expression ou une phrase
contient du vocabulaire du Sud-Ouest (chocolatine, poche, gavé, il me tarde...).

La comparaison ignore les majuscules, les accents, la ponctuation et le pluriel.

> ⚠️ Ce package a été fait par une Toulousaine : le vocabulaire peut être un peu biaisé ! ⚠️

## Structure

```
.
├── pyproject.toml
├── README.md
├── src/sudouest/
│   ├── __init__.py
│   ├── cli.py        # commande `sudouest`
│   ├── detect.py     # fonctions de détection
│   └── vocab.txt     # vocabulaire du Sud-Ouest
├── scripts/analyse.py
└── tests/test_detect.py
```

## Installation

Depuis la racine du projet :

```bash
python -m venv .venv
source .venv/bin/activate       
pip install -e .
```

Pour les outils de développement (tests et documentation) :

```bash
pip install -e ".[dev]"
```

## Utilisation

### En ligne de commande

```bash
sudouest chocolatine
# « chocolatine » est du Sud-Ouest !

sudouest "il me tarde de manger une chocolatine"
# Ça sent le Sud-Ouest : il me tarde, chocolatine
```

### En Python

```python
from sudouest.detect import est_du_sud_ouest, trouver_dans_phrase

est_du_sud_ouest("Gavé")                      # True
trouver_dans_phrase("Il fait soleil, pitchou") # ['il fait soleil', 'pitchou']
```

### Script interactif

```bash
python scripts/analyse.py
```

## Ajouter des mots

Le vocabulaire se trouve dans `src/sudouest/vocab.txt`, avec un mot ou une
expression par ligne. Il est inutile d'ajouter les pluriels, ils sont gérés
automatiquement.

## Tests

```bash
python -m pytest
python -m pytest --doctest-modules src/sudouest
```

## Documentation

```bash
pip install -e ".[dev]"
cd doc
sphinx-build -b html source _build/html
open _build/html/index.html
```

## Pistes d'amélioration

- Tolérer les fautes de frappe : accepter un mot avec une lettre erronée
  *(ex : « chocolatone » reconnu comme « chocolatine »)*.
- Enrichir le vocabulaire et les expressions.
- Reconnaître les lieux emblématiques du Sud-Ouest *(ex : le Capitole, la Garonne)*.