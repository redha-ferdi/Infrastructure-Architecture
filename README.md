# Infrastructure Architecture | Redha Ferdi

<!-- pinkred:identity:start -->
**pinkred Infrastructure Architecture Lab — Redha Ferdi**

*Architecture IT · BUILD & RUN, haute disponibilité et résilience*
<!-- pinkred:identity:end -->

Architecture des systèmes d'information critiques • BUILD & RUN • Résilience • Sécurité opérationnelle

Portfolio technique destiné à illustrer ma pratique de l'architecture et du pilotage des infrastructures, avec plus de 20 ans d'expérience IT dans des environnements critiques et réglementés, dont cinq ans comme CTO à l'international.

## pinkred Design Authority

Architecture stratégique · Gouvernance SI · Transformation IT

- Schéma directeur SI et roadmap technique
- DAT, HLD, LLD et ADR
- Architecture hybride, IAM et modernisation Legacy
- Gouvernance MSP, BUILD & RUN et Security by Design

**[Explorer le projet Design Authority](pinkred-Design-Authority/)**

## À découvrir

| Dossier | Contenu |
|---|---|
| [Design Authority](pinkred-Design-Authority/) | Gouvernance d'architecture, DAT, HLD, LLD, ADR et transformation du SI |
| [Architectures](architectures/) | Virtualisation VMware, segmentation réseau, hébergement multisite, architecture applicative santé |
| [Opérations](operations/) | PRA/PCA, migration, supervision, sauvegarde et exploitation |
| [Gouvernance](governance/) | Matrice de flux générique, décisions d'architecture et risques |
| [Dimensionnement](tools/) | Calcul de capacité N+1, stockage et marge de croissance |
| [Exemples](examples/) | Jeu de données fictif et résultat reproductible |

## pinkred Design Authority

**IT Architecture • Strategic Transformation • Infrastructure & Operations**

Conception d'architectures techniques, gouvernance du SI, 
modernisation des infrastructures et maîtrise du BUILD & RUN.

| Livrable | Description |
|---|---|
| [Design Authority](pinkred-Design-Authority/) | Explorer les 18 domaines |
| [Dashboard](pinkred-Design-Authority/18-Architecture-Dashboard/index.html) | Simulation interactive |
| [DAT](pinkred-Design-Authority/06-DAT/) | Dossier d'architecture technique |
| [HLD](pinkred-Design-Authority/07-HLD/) | Architecture globale |
| [LLD](pinkred-Design-Authority/08-LLD/) | Architecture détaillée |
| [ADR](pinkred-Design-Authority/09-Architecture-Decision-Records/) | Arbitrages techniques |
| [Roadmap](pinkred-Design-Authority/05-Technical-Roadmap/) | Transformation du SI |

![Architecture hybride](pinkred-Design-Authority/assets/to-be.png)

**Redha Ferdi | pinkred**
## Vue d'ensemble

```mermaid
flowchart LR
  U[Utilisateurs et sites distants] --> FW[Pare-feu / VPN]
  FW --> DMZ[DMZ / passerelle applicative]
  DMZ --> APP[Zone applicative]
  APP --> DB[Zone données]
  OPS[Administration sécurisée] --> APP
  OPS --> DB
  APP --> OBS[Supervision]
  DB --> OBS
  DB --> BK[Sauvegarde isolée]
  BK --> DR[Site de reprise]
```

## Expérience et périmètre

- Architecture et exploitation d'environnements VMware vSphere : clusters, HA, DRS, vMotion, stockage SAN et migrations.
- Systèmes Windows/Linux, Active Directory, Citrix, bases Oracle et SQL Server, interconnexions VPN et segmentation.
- Continuité de service, sauvegarde, supervision et support N3 ; coordination des équipes techniques et des hébergeurs.
- Intégration de systèmes métiers de santé et pilotage de projets de modernisation.

Les documents de ce dépôt sont des **architectures de référence reconstruites à titre pédagogique**, et non des plans de production, des documents d'employeurs ou des preuves de déploiement. Les chiffres, objectifs RTO/RPO et noms de zones sont fictifs. Aucun identifiant, adresse IP réelle, donnée patient ou détail confidentiel n'est publié. Aucun résultat de performance réel n'est revendiqué.

## Exécuter le calcul de capacité

Python 3.10+ ; bibliothèque standard uniquement.

```bash
python tools/capacity.py examples/cluster.json
python -m unittest discover -s tests -v
```

Le calcul est une aide au cadrage, pas un outil de validation constructeur. Voir [hypothèses et limites](tools/README.md).

## Author

Redha Ferdi — Infrastructure & Operations / IT Architecture / Cybersecurity

Les documents sont rédigés en français ; les scripts utilisent des noms de variables anglais.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi — Infrastructure & Operations / IT Architecture / Cybersecurity**

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
