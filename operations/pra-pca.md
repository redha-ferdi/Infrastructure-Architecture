# PRA/PCA — scénario d'exercice fictif

## Analyse d'impact (exemples à faire valider par les métiers)
| Service | RTO cible | RPO cible | Précondition |
|---|---:|---:|---|
| Identité / DNS | 1 h | 1 h | Accès d'administration de secours |
| Base métier | 2 h | 15 min | Réplication ou restauration cohérente |
| Application | 4 h | 15 min* | Base, identité, réseau |
| Interfaces | 4 h | 30 min | Réconciliation des messages |

* RPO lié aux données persistées, pas au code applicatif. Les objectifs sont fictifs et non contractualisés. RTO mesuré de l'interruption à la validation métier ; RPO mesuré par rapport au dernier état cohérent restauré.

## Exercice sur environnement isolé
1. Déclenchement : qualifier indisponibilité, impact, suspicion de compromission et périmètre ; nommer le pilote de crise.
2. Décision documentée : comparer durée de réparation estimée au RTO, état du site cible, sécurité et fraîcheur des données.
3. Isoler l'ancien primaire ; vérifier mécanisme de quorum/fencing avant activation du secours.
4. Rétablir réseau, identité, DNS, temps, stockage et bases ; vérifier cohérence.
5. Relancer services applicatifs, interfaces et traitements dépendants.
6. Valider transactions synthétiques non sensibles et réconciliation des messages avec responsables métiers.
7. Mesurer RTO/RPO réalisés, ouvrir les écarts et approuver la reprise.
8. Préparer le retour au primaire par synchronisation contrôlée et nouvelle décision formelle.

## Fiche de compte rendu
| Mesure | Cible | Observé | Action / responsable |
|---|---|---|---|
| RTO application | 4 h | À mesurer | — |
| RPO base | 15 min | À mesurer | — |
| Intégrité données | Contrôles réussis | À tester | — |
| Mode dégradé | Procédure disponible | À vérifier | — |

PCA : prévoir les procédures métier dégradées, les canaux de communication de crise et l'organisation des équipes. PRA : rétablir les services IT dans les objectifs validés. Tester périodiquement et après les changements majeurs.
