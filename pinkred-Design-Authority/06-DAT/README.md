# DAT-001 — Modernisation hybride d'un SI multisite

**pinkred Design Authority — Redha Ferdi**  
*Architecture technique · Conception · Résilience*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

**Version 1.0 | Statut : proposition de démonstration | Décision : à instruire**

## 1. Contexte et périmètre
Entreprise Démo M3, fictive : 3 sites, 240 utilisateurs, 60 workloads virtuels. Hypothèse de 48 workloads conservés localement et 12 candidats au cloud. Plateforme IBM historique distincte : type, OS, données et interfaces à découvrir. Hors périmètre initial : migration IBM non qualifiée, refonte ERP, réseaux industriels non étudiés. Le dossier sera révisé après collecte.
## 2. Exigences non fonctionnelles
| ID | Service / exigence | Objectif proposé | Critère d'acceptation |
|---|---|---|---|
| E01 | ERP critique et identité/DNS | RTO 4 h, RPO 1 h ; SLA 99,9 % | Exercice chronométré et mesure de perte de données |
| E02 | Portail | RTO 8 h, RPO 4 h, SLA 99,5 % | Restauration et recette métier |
| E03 | Utilitaires / batch | RTO/RPO 24 h, SLA 99 % | Exécution après reprise |
| E04 | Compute local | N+1 avec croissance de 25 % | Test panne hôte et pression mémoire/CPU |
| E05 | Sécurité | MFA, séparation des privilèges, logs, flux autorisés | Tests positifs/négatifs et audit |
| E06 | Migration | Traçabilité, rollback et rapprochement des données | PV go/no-go et validation métier |
| E07 | Coûts | Comparer 3 ans, coûts de transition inclus | Budget approuvé et reforecast |
## 3. Architecture
![Architecture cible](../assets/to-be.png)
Voir [HLD](../07-HLD/README.md) et [LLD](../08-LLD/README.md). Cluster local 3 hôtes, stockage partagé redondé, réseau segmenté, sauvegarde séparée et copie de reprise. Azure héberge les workloads qualifiés avec gouvernance et connectivité définies en amont. L'ERP historique est maintenu tant que la compatibilité n'est pas démontrée.
## 4. Dimensionnement
48 VM locales : demande agrégée fictive 96 vCPU et 300 GiB RAM. Trois hôtes de 32 cœurs / 256 GiB RAM, réserve système 26 GiB par hôte ; perte d'un hôte : 64 cœurs et 460 GiB disponibles. Avec croissance 25 % : 120 vCPU / 64 = 1,875 ; RAM 375 / 460 = 81,5 %. Ratio vCPU/cœur cible ≤ 2 (hypothèse de cadrage, pas garantie de performance). Stockage utile 24 TiB, 12 TiB utilisés, 15 TiB projetés soit 62,5 %, sous le seuil 80 %. Valider IOPS, latence, contention, pics, réplication, licences et marge lors de maintenance. N+1 ne couvre pas une panne de site ou de baie entière.
## 5. Options et décision
A : renouvellement local, B : hybride sélectif, C : cloud majoritaire ([ADR-001](../09-Architecture-Decision-Records/ADR-001.md)). B proposée dans ce jeu d'hypothèses. TCO trois ans 450 k€ (150 + 3 × 100) contre 510 k€ et 525 k€. L'écart n'est pas un devis ni une économie réelle. Voir [budget](../15-TCO-Budget/README.md).
## 6. Sécurité et identité
Zoning, filtrage par flux, bastion, comptes administratifs séparés, accès de secours testés, journalisation et EDR ; règles SIEM et playbooks associés à la criticité. [IAM](../11-IAM-Entra-ID/README.md) · [sécurité](../16-Security-by-Design/README.md).
## 7. Continuité et exploitation
Les RTO/RPO sont des objectifs à faire valider par BIA. Sauvegardes application-cohérentes : points de reprise au plus horaire pour T1, 4 h T2, 24 h T3, copie isolée et tests périodiques ; la fréquence réelle doit intégrer temps de transfert et succès. PRA distinct de HA. RACI et escalades [MSP](../14-MSP-Governance/README.md).
## 8. Migration
Diagnostic IBM et applications, pilotes, bascule par vague, point de restauration propre, gel métier, validation données/transactions et reprise des flux. Si échec avant écritures : retour vers source ; après écritures : décision métier, rapprochement ou stratégie de réplication inverse validée avant toute action. [Runbook](../12-Legacy-Modernization/README.md).
## 9. Acceptation et passage RUN
| Exigence | Preuve attendue | Valideur |
|---|---|---|
| E01–E03 | PV restauration et mesure SLA | Métier + RUN |
| E04 | Mesures p95 et perte d'hôte | Architecte |
| E05 | Tests accès, flux, journal et avis | RSSI |
| E06 | PV migration/rollback/UAT | Métier + DSI |
| E07 | Budget et contrats validés | DSI |
Aucun test d'infrastructure n'a été exécuté dans cette démonstration. La mise en service nécessite les huit critères du [comité](../17-Architecture-Review-Board/README.md).
## 10. Documents et versionnement
DAT, HLD, LLD, ADR, matrice, plan de migration et as-built gérés ensemble ; chaque changement majeur entraîne une revue.

---

**Redha Ferdi | pinkred**
