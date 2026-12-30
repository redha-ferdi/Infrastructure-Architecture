# LLD — spécifications de cadrage

**pinkred Design Authority — Redha Ferdi**  
*Architecture détaillée · Flux · Exploitabilité*

Cas pédagogique fictif, sans données client ni déploiement réel. Les hypothèses et objectifs sont à confirmer par mesure, recette et arbitrage.

## Zones logiques proposées (adresses fictives, à valider avant déploiement)
| Zone | VLAN indicatif | Sous-réseau à définir |
|---|---|---|
| UTIL | 110 | Adressage à définir |
| APP | 120 | Adressage à définir |
| DATA | 130 | Adressage à définir |
| MGMT | 140 | Adressage à définir |
| BACKUP | 150 | Adressage à définir |
| DMZ | 160 | Adressage à définir |
| STORAGE | 170 | Adressage isolé à définir |
Aucun adressage entreprise n'est utilisé. VLAN et identifiants sont fictifs. L'interconnexion n'autorise que les flux validés. [Matrice de flux indicative](flow-matrix.csv) ; elle ne constitue pas une ACL complète AD, DNS, stockage, sauvegarde ou cloud. Valider chaque port sur la version réelle des produits, y compris RPC/LDAP et dépendances non recensées.
| Domaine | Paramètres à spécifier avant BUILD | Recette |
|---|---|---|
| Réseau | MTU, routes, HA pare-feu, DNS, NTP, règles | Test de connectivité et refus hors matrice |
| Cluster | Compatibilités, CPU/RAM, admission control, HA | Panne hôte en labo et métriques |
| Stockage | Capacité utile, multipathing, latence, réplication | Perte d'un chemin, restauration |
| IAM | Identités source/ancrage, groupes, CA, PIM | Pilote et accès de secours |
| Sauvegarde | Politiques par service, isolation, clés, rétention | Restauration application-cohérente |
| Azure | Régions, IPAM, souscriptions, RBAC, budgets | Revue policy et tests de flux |
Cette LLD de cadrage doit être complétée par versions, références, mesures et paramètres réellement approuvés ; ne pas la déployer en l'état.

---

**Redha Ferdi | pinkred**
