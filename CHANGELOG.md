\# Journal des modifications



Format inspiré de Keep a Changelog.

Les versions suivent le versionnement sémantique.





\## \[0.3.0] - 2026-12-10



\### Ajouté

\- Intégration continue avec GitHub Actions : workflow CI (qualité, tests sur Python 3.10 à 3.13, couverture) et workflow Release (construction du paquet, release GitHub sur tag v\*).

\- Cible Make workflows : validation des fichiers .github/.

\- Mises à jour automatiques des dépendances et des actions (Dependabot).





\## \[0.2.0] - 2026-12-30



\### Ajouté

\- Contrôles de qualité : ruff, mypy et bandit.

\- Cibles Make : lint, format, typecheck, security et quality.

\- Méthode Bibliotheque.titre\_de(isbn).

\- Module bibliotheque.sauvegarde avec copie de fichier et empreinte SHA-256.

\- Configuration SonarQube et rapport de couverture XML.



\### Modifié

\- Ajout des annotations de types sur le paquet.

\- Amélioration du formatage et de la sécurité du code.



\## \[0.1.0] - 2026-11-17



\### Ajouté

\- Paquet installable avec pyproject.toml.

\- Commande bibliotheque.

