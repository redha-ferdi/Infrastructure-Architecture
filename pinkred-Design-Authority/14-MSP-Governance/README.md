# Gouvernance de l'infogérant

**pinkred Design Authority — Redha Ferdi**  
*RUN · SLA · Contrats*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

**Externaliser l'exécution, pas la maîtrise du SI.** RACI : R réalise, A rend compte/valide, C consulté, I informé. [Matrice](raci.csv). Un A par activité ; A/R admis lorsqu'un même acteur assume les deux.
| KPI | Calcul proposé | Attention |
|---|---|---|
| Disponibilité | (minutes éligibles - indisponibilité) / minutes éligibles | Fenêtres et exclusions contractuelles |
| MTTR | Somme durées de restauration / incidents restaurés | Séparer P1 et autres |
| Changements réussis | Sans rollback/incident / changements réalisés | Définir période et éligibilité |
| Sauvegardes | Jobs réussis / jobs planifiés | Ne remplace pas tests restauration |
| Patching | Actifs conformes / actifs éligibles | Exceptions datées |
| SLA tickets | Tickets clos dans l'objectif / tickets éligibles | Horaires et criticité |
Fréquence de comités : opérationnel hebdomadaire, COPIL mensuel. Contrats, inventaire, secrets et as-built doivent rester sous maîtrise autorisée de la DSI. Prévoir réversibilité et procédure de transfert.

---

**Redha Ferdi | pinkred**
