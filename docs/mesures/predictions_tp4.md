
# Prédictions et mesures TP4

## Prédictions initiales

| Opération | Structure choisie | Complexité prévue |
|---|---|---|
| Annuler la dernière modification du panier | Pile | O(1) |
| Traiter les commandes dans leur ordre d'arrivée | File (deque) | O(1) |
| Trouver un produit par SKU | Dictionnaire (dict) | O(1) moyen |
| Supprimer le premier élément d'une liste Python | Liste dynamique | O(n) |
| Recherche linéaire : passer de 1 000 à 100 000 produits | Recherche linéaire | Environ 100 fois plus lente |

## Résultats des mesures de performance

### Résultats obtenus

| Nombre d'éléments | Recherche linéaire (ms) | Recherche indexée (ms) | list.pop(0) (ms) | deque.popleft() (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 0.11160 | 0.00017 | 0.23270 | 0.09370 |
| 10 000 | 1.03623 | 0.00023 | 40.91860 | 1.37130 |
| 100 000 | 13.21798 | 0.00018 | 1438.86350 | 7.33670 |

### Analyse des résultats

**1. Recherche linéaire vs recherche indexée**

La recherche linéaire devient plus lente lorsque le nombre de produits augmente. À 100 000 éléments, elle prend 13.21798 ms, tandis que la recherche avec un dictionnaire prend seulement 0.00018 ms.

Cela confirme l'intérêt de l'indexation par dictionnaire, dont la complexité moyenne est O(1), contre O(n) pour la recherche linéaire.

**2. list.pop(0) vs deque.popleft()**

La suppression du premier élément d'une liste devient très coûteuse avec l'augmentation de sa taille. À 100 000 éléments, elle prend 1438.86350 ms, contre seulement 7.33670 ms pour deque.popleft().

Cela s'explique par le décalage des éléments restant dans la liste après chaque suppression.

**3. Conclusion**

Les mesures confirment les choix d'implémentation réalisés dans SoukConnect :

- Le dictionnaire permet une recherche rapide des produits par SKU.
- La deque permet de traiter les commandes dans l'ordre FIFO efficacement.
- La pile basée sur une liste permet des opérations LIFO en O(1).

Ces structures améliorent les performances et la capacité du système à gérer un grand nombre de produits et de commandes.

*Remarque : les temps mesurés peuvent varier selon la machine et les conditions d'exécution.*
