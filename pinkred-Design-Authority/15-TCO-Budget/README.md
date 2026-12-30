# Comparaison TCO et budget

**pinkred Design Authority — Redha Ferdi**  
*CAPEX/OPEX · Arbitrages · Sensibilité*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

Hypothèses en k€ sur trois ans, non actualisées, sans TVA ; pas de devis. Les investissements et coûts de transition sont regroupés dans l'enveloppe initiale (ce n'est pas une qualification comptable CAPEX).
| Poste | A local | B hybride | C cloud majoritaire |
|---|---:|---:|---:|
| Enveloppe initiale (socles + intégration + transition) | 180 | 150 | 90 |
| Exploitation récurrente / an (licences, MSP, énergie, cloud, connectivité) | 110 | 100 | 145 |
| TCO 3 ans | 510 | 450 | 525 |
| TCO B si OPEX +20 % | — | 510 | — |
Modèle : TCO = initial + années × OPEX annuel. Seuil B/A à OPEX B = (510−150)/3 = 120 k€/an. La décision n'est donc pas robuste à toute dérive de coûts. Collecter coûts cloud détaillés (egress, stockage, sauvegarde, support), licences existantes, coûts de sortie, double RUN, ressources et décommissionnement. Ne pas compter deux fois une charge ou confondre dépenses initiales et amortissement. Les scores ADR sont des hypothèses séparées du calcul.

---

**Redha Ferdi | pinkred**
