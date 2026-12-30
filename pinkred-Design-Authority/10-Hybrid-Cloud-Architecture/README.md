# Azure landing zone & architecture hybride

**pinkred Design Authority — Redha Ferdi**  
*Cloud hybride · Gouvernance · FinOps*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

## Cible de référence, non déployée
- Organisation : groupe de management, souscriptions plateforme (connectivité, management) et workloads (production/non-production), découpage selon taille réelle.
- Identité : RBAC et PIM selon licences, identités managées où compatibles.
- Réseau : hub/spoke si pertinent, IPAM sans recouvrement, DNS hybride, firewall/NSG, connectivité redondante selon criticité.
- Sécurité : journalisation centralisée, politiques de conformité, gestion des secrets, chiffrement et contrôle d'exposition.
- Exploitation : budgets, tags propriétaire/coût/environnement, monitoring, sauvegarde adaptée, gestion des incidents.
## Recette
Tester flux autorisés/refusés, résolution DNS, accès d'urgence, journalisation, budgets et restauration. Pas de Terraform appliqué ni tenant Azure utilisé dans ce projet.
Références : [Cloud Adoption Framework – IAM](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access), [Landing zones IAM](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/design-area/identity-access-landing-zones).

---

**Redha Ferdi | pinkred**
