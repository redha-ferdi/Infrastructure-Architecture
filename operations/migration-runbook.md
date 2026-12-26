# Runbook de migration d'infrastructure

| Phase | Travaux | Porte de validation |
|---|---|---|
| Cadrage | Inventaire VM/services, dépendances, RTO/RPO, responsabilités, risques | Périmètre et critères métier approuvés |
| Préparation | Cible, capacité N+1, réseau, stockage, sauvegarde, licences, tests | Environnement et retour arrière prêts |
| Répétition | Migration de recette, tests de charge et restauration | Anomalies critiques corrigées |
| Bascule | Communication, gel coordonné, sauvegarde, synchronisation, migration | Contrôles techniques et métier |
| Hypercare | Suivi alertes, performance, incidents, capacité et interfaces | Acceptation de la production |
| RUN | Documentation, support, supervision, sauvegarde, transfert de connaissances | Responsabilité d'exploitation acceptée |

### Go / no-go
Présence des acteurs, contrôle des sauvegardes restaurables, capacité cible, état de la réplication, durée disponible, validation des dépendances et plan de retour arrière.

### Retour arrière
Fixer le dernier instant sûr avant la bascule. En cas d'échec, arrêter les écritures sur la cible et décider avec les responsables métiers du traitement des nouvelles transactions avant toute inversion. Ne pas redémarrer les deux systèmes en écriture simultanément. Vérifier intégrité et DNS/routage après restauration. Les seuils de décision dépendent du service et sont fixés avant l'intervention.
