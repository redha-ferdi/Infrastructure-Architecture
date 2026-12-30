# Security by Design

**pinkred Design Authority — Redha Ferdi**  
*RSSI · NIST CSF · Contrôles*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

| CSF 2.0 | Application proposée | Preuve |
|---|---|---|
| Govern | Mandat, risques, fournisseurs | Registre + décisions |
| Identify | Inventaire, BIA, dépendances | Cartographie approuvée |
| Protect | Segmentation, MFA, EDR, sauvegarde | Tests des contrôles |
| Detect | Logs, SIEM, supervision | Alertes testées |
| Respond | SOC, playbooks, escalade | Exercice documenté |
| Recover | Restauration, PRA, RETEX | PV RTO/RPO |
| Risque | Score brut P×I (1–5) | Traitement |
|---|---:|---|
| R01 IBM inconnu | 20 | Découverte et pilote |
| R02 Perte données | 15 | Restauration + rapprochement |
| R03 IAM verrouillage | 15 | Pilote + accès urgence |
| R04 Saturation N+1 | 12 | Mesures et tests |
| R05 Dépendance MSP | 12 | Réversibilité |
| R06 Coûts | 9 | FinOps |
Les scores sont illustratifs, pas une analyse de risques client ou une conformité NIST. Risque résiduel à estimer après preuves. Voir [Cybersecurity](https://github.com/redha-ferdi/Cybersecurity) et [Cybersecurity-Lab](https://github.com/redha-ferdi/Cybersecurity-Lab).
Source : [NIST SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), profil CSF 2.0 pour la réponse aux incidents.

---

**Redha Ferdi | pinkred**
