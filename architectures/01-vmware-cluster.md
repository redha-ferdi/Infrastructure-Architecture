# Cluster de virtualisation résilient

## Objectif
Héberger des services métiers sur plusieurs hôtes, tolérer la perte d'un hôte et organiser les interventions sans interruption planifiée lorsque l'application et l'infrastructure le permettent.

```mermaid
flowchart TB
  ADMIN[Zone administration] --> VC[vCenter]
  VC -. gestion .-> A[ESXi 1]
  VC -. gestion .-> B[ESXi 2]
  VC -. gestion .-> C[ESXi 3]
  A <--> F1[Fabric stockage A]
  B <--> F1
  C <--> F1
  A <--> F2[Fabric stockage B]
  B <--> F2
  C <--> F2
  F1 --> SAN[(Baie redondée)]
  F2 --> SAN
  A --> NET[Deux chemins réseau]
  B --> NET
  C --> NET
```

## Choix de conception
| Composant | Principe | Validation |
|---|---|---|
| Compute | Hôtes homogènes, réserve N+1, admission control HA | Perte contrôlée d'un hôte |
| HA | Redémarrage automatique des VM sur hôtes survivants | Temps de reprise mesuré, services vérifiés |
| DRS | Équilibrage de charge selon politiques et licences | Déséquilibre, affinités, contraintes |
| vMotion | Migration à chaud planifiée, réseau adapté | Migration sous charge représentative |
| Stockage | Deux chemins indépendants, multipathing | Test de perte d'un chemin puis restauration |
| Réseau | Uplinks redondés, réseaux management / VM / migration / stockage distincts selon design | Test de bascule et de débit |
| Management | Accès restreint, MFA via solution compatible, comptes séparés | Revue des habilitations et accès de secours |

Une baie seule, même redondée, reste un domaine de panne commun. La HA hyperviseur ne remplace ni la haute disponibilité applicative ni le PRA hors site. La reprise des VM n'assure pas à elle seule la cohérence des bases. Prévoir des tests applicatifs et la restauration des sauvegardes.

## Critères d'acceptation
- Capacité CPU/RAM après perte d'un hôte, réservations incluses.
- Chemins réseau et stockage redondants réellement distincts.
- Compatibilité matériel, versions et firmware validée selon matrices de support.
- Monitoring disponible même lors d'une panne du cluster.
- Sauvegarde/restauration vCenter testée ; procédure de reconstruction documentée.
