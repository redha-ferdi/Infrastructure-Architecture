# Registre de décisions d'architecture — exemples

| ID | Décision proposée | Alternatives | Conséquence / condition |
|---|---|---|---|
| ADR-01 | Réserve N+1 au niveau compute | N seul ou N+2 | Arbitrage coût / criticité et charge réelle |
| ADR-02 | Segmentation et filtrage inter-zones | Réseau plat | Moindre exposition, effort de gestion des flux |
| ADR-03 | Sauvegarde isolée en plus de la réplication | Réplication seule | Capacité et tests de restauration nécessaires |
| ADR-04 | Migration par vagues | Bascule unique | Dépendances et coexistence à maîtriser |

Pour chaque décision réelle : contexte, date, acteurs, alternatives, hypothèses, risque résiduel, critères d'acceptation et date de revue. Les exemples ci-dessus ne sont pas des décisions client réelles.
