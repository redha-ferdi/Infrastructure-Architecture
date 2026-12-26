# Hébergement multisite et reprise après sinistre

```mermaid
flowchart LR
  subgraph P[Site primaire]
    AP[Services applicatifs] --> DB[(Données)]
    DB --> B1[Sauvegarde locale]
  end
  subgraph R[Site de reprise]
    AR[Services de secours] --> DR[(Données répliquées)]
  end
  DB -. réplication asynchrone .-> DR
  B1 --> B2[Copie isolée et hors site]
  B2 -. restauration contrôlée .-> DR
  U[Accès métier] --> AP
  U -. bascule après décision .-> AR
```

| Approche | Atout | Limite |
|---|---|---|
| Réplication asynchrone | Distance et latence moins contraignantes | Perte possible des dernières écritures |
| Réplication synchrone | RPO potentiellement nul pour écritures confirmées | Latence, quorum et distance à valider |
| Restauration sauvegarde | Indépendance vis-à-vis du stockage primaire | RTO dépend du volume et du débit |

Le choix dépend de l'analyse d'impact métier, de la cohérence applicative, du coût et du risque de propagation d'une corruption. Une réplication ne remplace pas une sauvegarde indépendante. Prévoir prévention du split-brain et mécanisme de fencing, contrôles d'intégrité et décision de bascule explicite.
