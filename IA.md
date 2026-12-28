# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-09-15 | TP1 | Assistant de l'établissement | « Explique la différence entre git add et git commit » | L'explication des zones | Rien : confirmée par le chapitre 2 de Pro Git | Lecture de la doc |
| 2026-12-28 | TP7 | ChatGPT | Aide à la préparation des documents du sprint, de la checklist de revue et du bus d'événements Observer | Structure des documents et proposition du code Evenements | Contenu adapté au travail individuel et code vérifié après correction | Tests pytest, Ruff et relecture personnelle |

## Audit d'une hiérarchie générée par l'IA

### 1. Prompt utilisé

« Modélise les produits et les paiements de SoukConnect en Python orienté objet. Propose une architecture avec les classes nécessaires et génère un exemple de code Python. Le système doit permettre de représenter différents types de produits, de gérer les prix et les informations des produits, de représenter plusieurs moyens de paiement et de traiter un paiement et connaître son résultat. Explique les relations entre les classes et les choix de conception. »

### 2. Défauts identifiés

Après analyse du code généré par l'IA, j'ai identifié les défauts suivants :

- **Héritage sur quatre niveaux :** les classes `Produit`, `ProduitPhysique`, `ProduitAlimentaire` et `ProduitPerissable` forment une hiérarchie trop profonde, ce qui rend la conception plus complexe.
- **Getters et setters partout :** plusieurs méthodes servent uniquement à lire ou modifier les attributs. Les propriétés Python peuvent simplifier ce code.
- **Classe fourre-tout :** `GestionnaireBoutique` regroupe plusieurs responsabilités : gestion des produits, calcul du total et traitement des paiements.
- **Utilisation de `isinstance()` :** le traitement des paiements vérifie le type de chaque moyen de paiement au lieu d'utiliser directement le polymorphisme.
- **Noms vagues :** les variables `data` et `manager` ne décrivent pas clairement leur rôle.
- **Prix en `float` :** ce type peut provoquer des imprécisions dans les calculs financiers. Il est préférable d'utiliser `Decimal`.

### 3. Ce que j'aurais fait autrement

J'aurais proposé une architecture plus simple et plus facile à maintenir :

- Limiter les niveaux d'héritage et utiliser la composition lorsque cela est plus adapté.
- Utiliser les propriétés Python au lieu de créer systématiquement des getters et setters.
- Séparer les responsabilités dans plusieurs classes.
- Utiliser le polymorphisme pour traiter les différents moyens de paiement sans multiplier les conditions.
- Choisir des noms explicites pour les classes et les variables.
- Utiliser `Decimal` pour représenter les prix et effectuer les calculs financiers.

### Conclusion

Cet exercice m'a permis de comprendre que le code généré par l'IA doit être analysé, vérifié et amélioré avant d'être intégré dans un projet. L'IA peut aider à proposer une architecture, mais le développeur reste responsable de ses choix de conception.