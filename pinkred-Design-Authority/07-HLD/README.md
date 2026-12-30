# HLD — architecture logique cible

**pinkred Design Authority — Redha Ferdi**  
*Architecture globale · Domaines de panne*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

![Schéma logique](../assets/to-be.png)
| Couche | Conception proposée |
|---|---|
| Sites | WAN redondé selon criticité, VPN ou SD-WAN à qualifier |
| Accès | Identité hybride, accès conditionnel, séparation utilisateurs/admin |
| Local | Cluster N+1, stockage à contrôleurs et chemins redondés |
| Cloud | Souscriptions plateforme et workloads, hub/spoke si justifié |
| Sécurité | Segmentation, EDR, collecte SIEM, contrôles d'accès |
| Continuité | Copies isolées, site ou service de reprise distinct |
| RUN | Supervision par service, ticketing, CMDB, alertes et escalades |
Le schéma représente les dépendances logiques et non un câblage, une topologie constructeur ou une preuve de disponibilité. Tous les domaines de panne doivent être qualifiés.

---

**Redha Ferdi | pinkred**
