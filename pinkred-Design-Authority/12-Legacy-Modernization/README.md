# Modernisation IBM — runbook de migration

**pinkred Design Authority — Redha Ferdi**  
*Legacy · Réversibilité · Migration*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

## Préconditions
Identifier la plateforme (x86, Power/IBM i, AIX, stockage/middleware ou autre), versions, licences, contrats, export des données, dépendances, compétences et RTO/RPO. Ne pas présumer que des VM x86 peuvent héberger des workloads Power/IBM i. Si non éligible : maintien temporaire supporté ou projet applicatif distinct. Faire valider les trajectoires par experts et éditeurs.
## Vague type
| Étape | Action et livrable | Gate |
|---|---|---|
| D-30 | Inventaire, mesures, compatibilité, BIA | Périmètre approuvé |
| D-14 | Pilote, sauvegarde et restauration, répétition rollback | PV de tests |
| D-1 | CAB, communication, validation prérequis, surveillance | Go/no-go |
| H0 | Gel métier, point de reprise cohérent, contrôle des données | Autorisation métier |
| H+ | Bascule, tests de flux, santé et transactions | Recette technique/métier |
| Après | Hypercare, incident tracking, documentation | Acceptation RUN |
## Retour arrière
Si test bloquant, dépassement de fenêtre ou perte de cohérence : arrêter la vague, préserver preuves et copies, escalader au responsable de changement. Avant écritures cible, remettre la source selon procédure testée. Après écritures, pas de retour aveugle : réconciliation des transactions et décision métier selon plan validé. Le retrait de source est une décision distincte, après stabilisation et rétention.

---

**Redha Ferdi | pinkred**
