# Capacity planner

<!-- pinkred:identity:start -->
**pinkred Infrastructure Architecture Lab — Redha Ferdi**

*Architecture IT · BUILD & RUN, haute disponibilité et résilience — Outillage technique et validation d’architecture*
<!-- pinkred:identity:end -->

Le script calcule la capacité restant après la perte d'un hôte pour un cluster homogène, et compare la demande projetée (croissance incluse) à un seuil d'utilisation CPU/RAM configurable. Le stockage est estimé sur la capacité utile déclarée (après RAID/réplication) et une réserve configurable.

- CPU : demande en équivalents cœurs physiques (pas somme des vCPU).
- RAM : demande en GiB, overhead et réservations à inclure dans les données d'entrée.
- Stockage : demande et capacité utile en GiB ; inclure snapshots, logs et overhead estimés.
- Seuils : hypothèses de planification et non recommandations constructeur.
- Limites : aucune vérification du débit, des IOPS, de la latence, des règles d'affinité, des licences, des domaines de panne ou du comportement effectif de HA. Une marge positive ne garantit pas la disponibilité.
- Code retour : 0 = seuils respectés, 1 = au moins un seuil dépassé, 2 = entrée invalide.

Lancer depuis la racine : `python tools/capacity.py examples/cluster.json`.

<!-- pinkred:signature:start -->
Projet personnel de démonstration technique, développé dans le cadre de ma veille technologique et de ma démarche d'amélioration continue. Les scénarios sont documentés et validés dans un environnement de laboratoire contrôlé.

La validation porte exclusivement sur les scénarios explicitement testés ; les limites, prérequis et éléments non testés restent indiqués dans la documentation.

**Redha Ferdi | pinkred**
<!-- pinkred:signature:end -->
