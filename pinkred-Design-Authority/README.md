# pinkred Design Authority

## Tableau de bord interactif

[Accéder à pinkred Design Authority](index.html)

**pinkred Design Authority — Redha Ferdi**  
*IT Architecture · Infrastructure & Operations · Strategic Transformation · Cybersecurity*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

Dossier d'architecture de référence : de la vision SI à la passation BUILD → RUN. Étude de cas **Entreprise Démo M3** (3 sites, 240 utilisateurs, 60 workloads virtuels, plateforme historique IBM non qualifiée). Ce module complète le dépôt Infrastructure-Architecture sans remplacer les travaux existants.

![Architecture cible](assets/to-be.png)

## Visite rapide
- [Dashboard interactif](18-Architecture-Dashboard/index.html) : télécharger puis ouvrir localement (ou double-cliquer sur launch-design-authority.bat). Aucun serveur nécessaire.
- [DAT complet de démonstration](06-DAT/README.md) et [ADR d'hébergement](09-Architecture-Decision-Records/ADR-001.md).
- [Synthèse technique imprimable](synthese.html) : ouvrir localement et imprimer / enregistrer en PDF. 
- [Arborescence](TREE.md).

## Explorer les 18 domaines
| Domaine | Livrable |
|---|---|
| [01 Gouvernance](01-Architecture-Governance/README.md) | Mandat, comités, exceptions |
| [02 Principes](02-Architecture-Principles/README.md) | Standards vérifiables |
| [03 Schéma directeur](03-Schema-Directeur-SI/README.md) | Vision 3 ans |
| [04 AS-IS / TO-BE](04-AS-IS-TO-BE/README.md) | Cartographie et inventaire |
| [05 Roadmap](05-Technical-Roadmap/README.md) | Jalons et dépendances |
| [06 DAT](06-DAT/README.md) | Exigences, conception et recette |
| [07 HLD](07-HLD/README.md) | Architecture logique |
| [08 LLD](08-LLD/README.md) | Spécifications à compléter, matrice de flux |
| [09 ADR](09-Architecture-Decision-Records/README.md) | Trois décisions proposées |
| [10 Cloud hybride](10-Hybrid-Cloud-Architecture/README.md) | Landing zone |
| [11 IAM / Entra ID](11-IAM-Entra-ID/README.md) | Pilote et gouvernance |
| [12 Legacy IBM](12-Legacy-Modernization/README.md) | Qualification et runbook |
| [13 BUILD → RUN](13-BUILD-to-RUN/README.md) | Transfert et critères |
| [14 MSP](14-MSP-Governance/README.md) | RACI et KPI |
| [15 Budget](15-TCO-Budget/README.md) | TCO et seuil de sensibilité |
| [16 Security by Design](16-Security-by-Design/README.md) | NIST CSF et risques |
| [17 Comité d'architecture](17-Architecture-Review-Board/README.md) | Go/no-go |
| [18 Dashboard](18-Architecture-Dashboard/README.md) | Simulateurs et revue |

## Exécuter depuis ce dossier
Python 3.10+ standard library uniquement ; Node.js pour la vérification JS facultative.
```bash
python tools/model.py
python -m unittest discover -s tests -v
node tests/test_model.cjs
node tests/test_dashboard.cjs
```
## Installation incrémentale
Copier le dossier entier pinkred-Design-Authority à la racine du dépôt Infrastructure-Architecture. Ne supprimer aucun fichier existant, surtout .git. Ajouter manuellement dans le README racine un lien vers ce module si souhaité. Les codes et les documents de ce dossier sont indépendants du reste du dépôt.

Voir [le bilan de validation](VALIDATION.md).

## Périmètre et confidentialité
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et les calculs et règles de démonstration sont validés par tests locaux. Aucun environnement IBM, VMware, Azure ou Entra ID réel n'a été déployé ni testé ; la validation porte sur les calculs, les données et le fonctionnement du démonstrateur. Les spécifications sont des modèles à compléter avec les données, les décisions et les recettes d'un projet réel.

---

**Redha Ferdi | pinkred**
