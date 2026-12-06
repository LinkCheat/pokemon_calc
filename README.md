# Calculatrice Pokémon

Calculatrice et simulateur de combats Pokémon en Python. Le projet comprend les
statistiques des Pokémon, les attaques, les objets, les terrains, les climats,
les altérations de statut et une IA basée sur une recherche minimax.

## Prérequis

Python 3.10 ou plus récent.

## Installation pour le développement

À la racine du dépôt, installez le projet et ses outils de développement :

```bash
python -m pip install -e ".[dev]"
```

Cette installation fournit aussi la commande `pokemon-calc` pour lancer le
simulateur.

## Tests et qualité

```bash
python -m pytest --cov=calculatrice_pokemon --cov-report=term-missing
python -m black --check calculatrice_pokemon
python -m ruff check calculatrice_pokemon
```

La suite de tests doit conserver au moins 90 % de couverture. Les mêmes
vérifications sont exécutées sur plusieurs versions de Python et sur Linux et
Windows dans GitHub Actions.

Pour exécuter les contrôles de formatage et de lint avant chaque commit,
installez [pre-commit](https://pre-commit.com/) puis lancez une fois :

```bash
pre-commit install
```

## API principale

Les principales classes et fonctions sont disponibles dans les modules
`pokemon`, `field`, `moves`, `enums` et `IA`. Par exemple :

```python
from enums import Type
from field import Field
from moves import Tackle
from pokemon import Pokemon
```

## Journal des décisions de l'IA

À chaque décision, l'IA ajoute son analyse minimax au fichier
`calculatrice_pokemon/IA/ai_decisions.log` : les scores des actions adverses
simulées, l'action du joueur prédite comme optimale et le choix finalement
retenu. Il est vidé au début de chaque nouveau combat, puis complété à chaque
décision.

## Construire les distributions

Le paquet wheel et l'archive source peuvent être construits localement avec :

```bash
python -m build
```

Les versions suivent le format de versionnement sémantique `MAJOR.MINOR.PATCH`.
Les tags Git et la publication d'une release restent des opérations manuelles.