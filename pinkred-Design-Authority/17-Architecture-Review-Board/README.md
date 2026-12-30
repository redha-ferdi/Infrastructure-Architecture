# Architecture Review Board

**pinkred Design Authority — Redha Ferdi**  
*Comité d'architecture · Go/No-go*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

## Entrées
Brief métier, DAT/HLD/LLD, ADR et alternatives, risques/flux, budget, roadmap, impacts RUN, preuves de test.
## Critères (tous requis pour la proposition de go)
| ID | Gate | Preuve |
|---|---|---|
| G01 | Exigences/BIA | Compte rendu + RTO/RPO |
| G02 | Architecture/ADR | DAT + décision DSI |
| G03 | Risques/flux | Avis RSSI + matrice |
| G04 | Capacité/résilience | Mesures + test N+1 |
| G05 | Restauration/rollback | PV et procédure éprouvée |
| G06 | IAM/secours | Tests authentification |
| G07 | Recette | PV technique et métier |
| G08 | RUN prêt | As-built, RACI, SLA, transfert |
Sortie : **approuvé / approuvé sous conditions / ajourné / rejeté**, propriétaire, échéance, décision DSI. Une condition bloquante empêche le go. Une simulation dashboard à 8/8 n'est pas une approbation réelle.

---

**Redha Ferdi | pinkred**
