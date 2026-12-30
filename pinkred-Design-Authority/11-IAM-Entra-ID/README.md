# IAM hybride — AD DS / Entra ID

**pinkred Design Authority — Redha Ferdi**  
*Identité · Accès · Gouvernance*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

| Lot | Action | Validation |
|---|---|---|
| Découverte | Domaines, annuaires, applications, attributs, comptes service | Propriétaires et source d'autorité |
| Gouvernance | JML/RBAC, revues des droits, admins séparés | Arrivée, mobilité, départ |
| Authentification | MFA, Conditional Access et SSO selon compatibilité | Pilote et journaux |
| Privilèges | PIM/JIT si licencié et adapté, accès de secours indépendants | Activation et accès d'urgence |
| Migration | Observation, groupe pilote, vagues | Authentification et support |
Ne pas activer les politiques globalement sans tests. Prévoir accès d'urgence surveillés, testés et protégés, sans dépendance au mécanisme susceptible d'être indisponible. En cas de verrouillage, utiliser procédure de secours approuvée ; rétablir les politiques et analyser les journaux. OAuth 2.0 = autorisation ; OIDC = couche d'identité ; SAML = fédération compatible. Aucun tenant n'a été configuré.
Source : [Microsoft – comptes d'accès d'urgence](https://learn.microsoft.com/entra/identity/role-based-access-control/security-emergency-access).

---

**Redha Ferdi | pinkred**
