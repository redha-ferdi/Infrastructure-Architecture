# Segmentation réseau et interconnexion multisite

```mermaid
flowchart LR
  S1[Site métier A] --> VPN[VPN intersites]
  S2[Site métier B] --> VPN
  VPN --> FW[Pare-feu central]
  EXT[Partenaires externes] --> WAF[Passerelle / DMZ]
  WAF --> FW
  FW --> APP[Applications]
  FW --> INT[Intégration]
  APP --> DATA[(Données)]
  INT --> APP
  J[Poste administration / bastion] --> MGMT[Management]
  MGMT --> APP
  MGMT --> DATA
  APP --> LOG[Collecte journaux]
  FW --> LOG
```

La séparation logique ne suffit pas : filtrage inter-zones explicite, journalisation, authentification forte, durcissement des postes d'administration, gestion des correctifs et revues des flux. Les flèches représentent des dépendances autorisées par conception, pas des règles de production.

### Interconnexion
- VPN site-à-site avec authentification mutuelle, protection des secrets et cycle de renouvellement.
- Routage et NAT documentés, contrôle des chevauchements d'adressage, MTU/MSS vérifiées.
- DNS et synchronisation temporelle redondés selon besoins ; monitoring des tunnels.
- Tests positifs (flux attendu) et négatifs (flux non autorisé), validation métier et réversibilité.

### Déploiement
Inventaire des flux → cartographie des dépendances → validation métier et sécurité → configuration en recette → tests → mise en production → surveillance et revue des règles.

Voir [matrice fictive](../governance/flow-matrix.csv). Un flux absent doit être refusé par défaut ; toute exception a un propriétaire et une échéance.
