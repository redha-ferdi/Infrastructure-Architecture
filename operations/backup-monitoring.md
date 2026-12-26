# Sauvegarde, supervision et exploitation

## Sauvegarde
- Politique 3-2-1-1-0 comme objectif de conception : copies multiples, supports distincts, copie hors site, copie isolée ou immuable, contrôles sans erreur.
- Définir les rétentions selon criticité, besoins métiers et obligations applicables.
- Séparer identités d'administration et sauvegarde ; accès restreints ; alertes sur suppression et échecs.
- Tester la restauration de fichier, VM, base cohérente et service complet sur un environnement isolé.
- Documenter résultat, durée, point de restauration, intégrité, écarts et responsable.

## Indicateurs proposés
| Indicateur | Définition | Utilité |
|---|---|---|
| Disponibilité | Temps de service disponible / fenêtre mesurée | SLA et tendance |
| MTTR | Durée moyenne de rétablissement des incidents retenus | Efficacité du RUN |
| Capacité N+1 | Charge projetée / capacité survivante | Risques de saturation |
| Sauvegardes réussies | Jobs réussis / jobs prévus | Détection des échecs |
| Restaurations validées | Tests réussis / tests exécutés | Preuve de récupérabilité |
| Retard réplication | Âge du dernier état cohérent au secours | Risque de dépassement RPO |

Les indicateurs et seuils doivent être définis avec leurs fenêtres, exclusions et périmètres. Un taux de sauvegarde réussi ne prouve pas une restauration réussie. Les alertes doivent être actionnables, affectées à un responsable et testées.
