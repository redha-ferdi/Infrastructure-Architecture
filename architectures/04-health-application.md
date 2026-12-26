# SI santé : architecture applicative de référence

```mermaid
flowchart LR
  U[Professionnels autorisés] --> UI[Interface web]
  UI --> API[API métier]
  API --> S[Services applicatifs]
  S --> DB[(Base métier)]
  S --> INT[Moteur d'intégration]
  INT <--> HIS[SI hospitalier partenaire]
  INT <--> LAB[Laboratoire]
  INT <--> PACS[Imagerie]
  IAM[Identité et droits] --> UI
  IAM --> API
  S --> J[Journalisation et supervision]
  INT --> J
```

Architecture conceptuelle inspirée de mon expérience de modernisation d'applications métiers et d'intégration dans la santé, notamment d'architectures web, API REST, services de données, SQL/Oracle et échanges HL7/IHE. Elle ne représente pas un produit ni un client réel.

- Interface : contrôle d'accès, sessions sécurisées et accessibilité.
- API : validation des entrées, autorisations côté serveur, versionnement.
- Services : files d'attente et traitement idempotent selon sémantique métier.
- Intégration : HL7 v2, FHIR ou autres profils selon contrats d'interface ; accusés de réception, suivi des erreurs, réconciliation des messages.
- Données : permissions minimales, sauvegarde cohérente, traçabilité, chiffrement selon exigences.
- Exploitation : corrélation des incidents et surveillance de bout en bout sans données sensibles dans les journaux.

La conformité réglementaire et l'hébergement de données de santé font l'objet d'une analyse spécifique ; ce schéma n'est ni une attestation HDS ni un audit de conformité.
