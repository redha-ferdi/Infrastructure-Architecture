# Registre de risques — scénario fictif

Échelle qualitative : probabilité et impact de 1 à 3 ; score P × I. Les évaluations et responsables fonctionnels sont des exemples.

| Risque | P | I | Score | Traitement proposé | Responsable proposé |
|---|---:|---:|---:|---|---|
| Perte d'un hôte avec saturation des survivants | 2 | 3 | 6 | Réserve N+1, admission control, test de panne | Infra |
| Corruption répliquée | 2 | 3 | 6 | Copie isolée, restauration et contrôle d'intégrité | Backup |
| Flux excessivement permissif | 2 | 3 | 6 | Revue et validation de la matrice | Sécurité |
| Dépendance identité indisponible | 2 | 3 | 6 | Redondance et test de secours | Systèmes |
| Erreur de migration | 2 | 3 | 6 | Répétition, critères go/no-go, rollback | Chef de projet |

Après mise en œuvre, réévaluer probabilité/impact et faire accepter les risques résiduels par leurs propriétaires. Ne pas déduire une conformité d'un score seul.
