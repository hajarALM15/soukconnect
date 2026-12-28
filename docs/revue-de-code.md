# Guide de revue de code — SoukConnect

## 1. Objectif

Vérifier que chaque modification est lisible, correcte, maintenable et suffisamment testée avant son intégration dans la branche main.

## 2. Checklist de revue

### Lisibilité
- [ ] Les noms des variables, fonctions et classes sont explicites.
- [ ] Le code est organisé et facile à comprendre.
- [ ] Les commentaires sont utiles et pertinents.

### Fonctionnement
- [ ] Les critères d'acceptation de la User Story sont respectés.
- [ ] Les cas limites sont pris en compte.
- [ ] Les erreurs sont correctement gérées.

### Sécurité et conception
- [ ] Les entrées utilisateur sont correctement traitées.
- [ ] Aucune donnée sensible n'est exposée.
- [ ] Les responsabilités sont correctement séparées.
- [ ] Les structures et algorithmes sont adaptés au besoin.

### Tests et qualité
- [ ] Les tests couvrent les scénarios importants.
- [ ] `python -m pytest` réussit.
- [ ] `ruff check .` réussit.
- [ ] `ruff format --check .` réussit.
- [ ] La CI et le Quality Gate SonarQube sont vérifiés.

## 3. Revue assistée par IA

Une revue complémentaire peut être effectuée avec le prompt suivant :

> Relis ce diff comme un relecteur exigeant : lisibilité, cas limites, conception, sécurité, tests. Au plus cinq remarques, classées par importance.

## 4. Comparaison des revues

Les remarques de l'IA doivent être vérifiées manuellement. Les faux positifs peuvent être écartés avec justification.

Dans ce travail individuel, aucune approbation humaine indépendante n'est revendiquée. La revue assistée par IA complète l'auto-vérification sans la remplacer.

## 5. Décision

Une modification peut être intégrée lorsque les tests passent, les problèmes importants sont corrigés et les critères d'acceptation sont respectés.