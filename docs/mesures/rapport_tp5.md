# Rapport de mesures · TP5

Binôme : ……………… · Date : ……………… · Machine : processeur ………, mémoire ……… Go, Python 3.…

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(…) | … unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(…) | … unités |
| Liste triée + bisect | O(…) | … unités |
| Construction de l'arbre avec des prix déjà triés | O(…) | doubler n multiplie le temps par … |

## 2. Mesures

Collez ici le tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | | | | |
| 10 000 | | | | |
| 100 000 | | | | |

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. Prédiction et mesure concordent-elles pour chaque structure ? Citez les rapports de temps mesurés.
2. Quels écarts constatez-vous (constantes, cache, ramasse-miettes, coût des `Decimal`) et comment les expliquez-vous ?
3. Quelle structure recommandez-vous pour l'écran « produits entre 100 et 300 DH » de SoukConnect, et à quelle condition (équilibrage de l'arbre) ?


## 2. Mesures

Les mesures ont été réalisées avec `python -m mesures.bench_tp5`. Chaque valeur correspond à la médiane de 5 séries de mesures, exprimée en millisecondes par requête.

| n | Hauteur de l'arbre | Linéaire (ms) | Arbre (ms) | Bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 23 | 0.2040 | 0.0057 | 0.0013 |
| 10 000 | 30 | 2.5636 | 0.0143 | 0.0025 |
| 100 000 | 39 | 15.3166 | 0.0047 | 0.0017 |

### Arbre dégénéré

| Nombre de produits | Hauteur | Temps de construction (ms) |
|---:|---:|---:|
| 1 000 | 1 000 | 106.1 |
| 2 000 | 2 000 | 418.9 |
| 4 000 | 4 000 | 1 817.4 |

![Courbe des performances TP5](courbe_tp5.png)

## 3. Interprétation

Les mesures confirment globalement les prédictions. Le filtre linéaire devient beaucoup plus lent lorsque le nombre de produits augmente : il passe de 0.2040 ms pour 1 000 produits à 15.3166 ms pour 100 000 produits, soit environ 75 fois plus de temps pour 100 fois plus de données. La recherche par dichotomie reste presque constante, entre 0.0013 et 0.0025 ms par requête. L'arbre binaire aléatoire reste également rapide, avec une hauteur qui augmente seulement de 23 à 39.

Les petites variations observées dans les temps de l'arbre et de bisect peuvent s'expliquer par les constantes d'exécution, le cache du processeur et les variations du système pendant les mesures. Les comparaisons de valeurs `Decimal` ont également un coût supplémentaire par rapport aux comparaisons de nombres simples. Les temps étant très faibles, ces facteurs peuvent influencer les résultats.

Pour l'écran « produits entre 100 et 300 DH », la liste triée avec `bisect` est la solution la plus rapide dans ces mesures. Elle convient particulièrement à un catalogue consulté fréquemment et peu modifié. Un arbre binaire peut aussi être intéressant lorsque les produits sont ajoutés régulièrement, mais il doit être équilibré pour conserver une hauteur proche de O(log n). En effet, avec des prix insérés dans l'ordre croissant, l'arbre devient dégénéré : sa hauteur atteint 4 000 pour 4 000 produits et son temps de construction augmente fortement.