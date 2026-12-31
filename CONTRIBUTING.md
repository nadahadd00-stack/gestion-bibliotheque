\# Guide de contribution



Merci de contribuer à ce projet ! Voici les règles à suivre.



\## Workflow

1\. Choisissez ou créez une issue et assignez-la-vous.

2\. Créez une branche à partir de `main` : `feature/nom-court`,

&#x20;  `fix/nom-court` ou `docs/nom-court`.

3. Faites des commits atomiques, avec des messages au format
   `type: résumé` (`feat`, `fix`, `docs`, `build`, `chore`, `test`).

4\. Poussez votre branche et ouvrez une pull request vers `main`.

5\. Attendez la revue d'au moins une personne. Corrigez ses remarques

&#x20;  par de nouveaux commits.

6\. Une fois approuvée, la pull request est fusionnée par son auteur.



## Règles

- Tous les tests doivent passer avant toute demande de revue : `make test`.
- Toute nouvelle fonctionnalité ou correction de bug s'accompagne d'un test.
- La couverture ne doit pas descendre sous 80 % : `make check`.
- Les commandes du projet passent par le `Makefile` (`make` affiche l'aide) ; ne les copiez pas à la main dans un autre outil, appelez les cibles.
- Avant de proposer une version : `make dist-check` doit réussir.
- Le numéro de version ne se modifie qu'à un seul endroit (`bibliotheque/__init__.py`) et suit le versionnement sémantique ; chaque version est marquée par un tag annoté `vX.Y.Z`.


\## Signaler un problème

Ouvrez une issue en décrivant le comportement attendu, le comportement

observé et les étapes pour le reproduire.

## Intégration continue

La pull request n'est fusionnée que si les vérifications de l'intégration continue sont vertes.
Un échec se reproduit en local avec `make check`.
