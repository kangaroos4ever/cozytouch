# Travail dans le fork Cozytouch de Yann

## Lisibilité du code et débogage — 2 décembre 2026

Décision confirmée de Yann pour tous les projets actuels et futurs, sur toutes les branches de développement et de livraison. Toute personne qui relit le code doit pouvoir suivre son déroulement et isoler une erreur à partir du fichier et du numéro de ligne. La règle couvre le code maintenu par le projet, y compris les scripts, les vues et les tests.

- Présenter les instructions exécutables sur des lignes distinctes. Indenter les conditions, boucles et branches d’erreur. Déplier les expressions enchaînées ou imbriquées lorsqu’elles masquent les étapes. Utiliser des noms explicites, notamment pour les valeurs intermédiaires et les opérations métier. Rendre chaque assertion repérable dans les tests.
- Viser **120 caractères par ligne**. Au-delà de **160 caractères**, relire et découper à un endroit qui rend la logique plus claire. Une URL, un littéral ou une valeur dont la découpe réduirait la lisibilité ou modifierait le sens peut rester entier. La règle porte sur les sources maintenues. Les fichiers générés, minifiés pour la livraison ou fournis par des tiers suivent leur propre format.
- Séparer en particulier les opérations qui peuvent échouer indépendamment, par exemple lire, valider, transformer puis enregistrer une donnée. Une erreur ou un point d’arrêt doit permettre de retrouver l’étape concernée. Décomposer une méthode dense autour d’étapes cohérentes lorsque cela améliore la compréhension.
- Vérifier les lignes ajoutées ou modifiées avant commit, avec le contrôle du projet lorsqu’il existe. Reprendre progressivement le code historique par parcours. Séparer les commits de mise en forme, de réorganisation du code et de changement fonctionnel. Pour une reprise de code existant, préserver le comportement et vérifier le parcours touché avant et après.

Source : demande de Yann du 2 décembre 2026 dans « Gestion global des developpements », à partir de la reprise du service ProductFinishing et de ses tests dans PhotoPilot. Reprendre cette règle à la création de chaque nouveau projet.

### Contrôle automatique des lignes modifiées — 2 décembre 2026

Le contrôle partagé de lisibilité, issu de PhotoPilot, signale les lignes de code
ajoutées ou modifiées qui dépassent **160 caractères**. La cible de rédaction
reste **120 caractères**. Les lignes intactes, dépendances tierces et fichiers
minifiés sont hors du contrôle. Une exception justifiée reste possible.

- `python3 bin/check-readability.py --staged` examine l’index du prochain commit.
  Sur une branche de tâche, `python3 bin/check-readability.py --base origin/beta`
  examine le diff des commits depuis la base commune.
- Le hook versionné lance ce contrôle automatiquement avant le commit. Les
  dépassements donnent un avertissement avec le fichier et le numéro de ligne.
  Ajouter `--strict` quand une vérification doit renvoyer un échec au-delà de 160.
- Activer le hook une fois **par clone**, depuis la racine du projet. Avec les
  hooks Git par défaut et sans hook existant à cet emplacement, copier
  `Developpement/Hooks/pre-commit` vers `git rev-parse --git-path hooks/pre-commit`
  et lui donner le droit d’exécution. Par exemple :

  ```sh
  hook="$(git rev-parse --path-format=absolute --git-path hooks/pre-commit)"
  if [ ! -e "$hook" ] && [ ! -L "$hook" ]; then
      cp -n Developpement/Hooks/pre-commit "$hook" && chmod +x "$hook"
  fi
  ```

  Avec un hook existant ou un `core.hooksPath` personnalisé, préserver son
  fonctionnement et y intégrer l’appel au contrôle. Les worktrees d’un clone
  standard partagent ce hook. Python 3.9 ou plus récent sert au contrôle local.
- Reprendre ce contrôle et sa procédure d’activation dans les futurs projets.

Source : demande de Yann du 2 décembre 2026, généralisation du contrôle PhotoPilot.

## Travail simultané avec Claude Code et Codex — 30 novembre 2026

Décision confirmée de Yann pour les projets actuels et futurs, sur Mac Studio et MacBook Pro. `AGENTS.md` est la référence commune. À l’initialisation d’un nouveau projet, reprendre cette règle dans `AGENTS.md` et prévoir un `CLAUDE.md` qui importe `@AGENTS.md`.

- **`main` et `beta` restent les branches partagées** : `main` pour la stable après validation de Yann, `beta` pour intégrer les tâches terminées. Conserver les dossiers permanents des deux branches. Les mentions plus anciennes du travail direct dans le dossier `-Beta` s’appliquent au travail exclusif, avec les règles du projet.
- **Tâches parallèles** : après vérification du dépôt et `git fetch origin --tags`, chaque tâche qui écrit dans le dépôt, y compris pour un rapport ou une note de mémoire, part de la dernière `origin/beta` sur une branche distincte, par exemple `travail/claude-galerie-20261130` ou `travail/codex-export-20261130`. Utiliser un nom disponible localement et à distance, avec un suffixe si besoin. Sur un même Mac, donner à chaque tâche son propre worktree. Sur deux Mac, un dossier local propre peut être temporairement affecté à la branche de tâche s’il est réservé à cette tâche. Ne jamais utiliser à deux le même dossier de travail ni écrire simultanément sur la même branche.
- **Démarrage** : depuis le dépôt, `git worktree add -b <branche-tâche> <dossier-local> origin/beta`, puis travailler dans ce dossier. Pour reprendre une branche de tâche existante, récupérer sa référence distante et reprendre son worktree ou le créer depuis la branche correspondante. Le dossier est local. Pousser les commits de la tâche immédiatement sur le dépôt d’origine du projet. Au premier envoi : `git push --set-upstream origin <branche-tâche>`. Vérifier la ref distante. Préserver les changements locaux et les worktrees des autres tâches. Aucun push forcé.
- **Vérification et mémoire** : une demande strictement en lecture seule se termine dans la conversation avec le commit vérifié. Si le rapport ou une décision doit être partagé dans Git, l’écrire sur la branche de tâche, de préférence dans une note dédiée au chantier. Intégrer ensuite les éléments durables dans la mémoire commune du projet, avec leur statut et leur source, sans doublon.
- **Intégration automatique par l’assistant de la tâche** — précision de Yann du 30 novembre 2026 : Yann n’a pas à désigner d’intégrateur ni à demander l’intégration ; elle fait partie de la tâche, quel que soit l’assistant (Claude Code ou Codex). Une fois la tâche vérifiée et poussée sur sa branche, son assistant récupère la dernière `origin/beta`, y intègre sa branche sans réécrire l’historique publié (fusion ou avance rapide), vérifie le résultat combiné dans le périmètre touché, puis pousse sur `beta` et contrôle la ref distante. Si le serveur refuse l’envoi parce que `beta` a avancé, recommencer depuis la nouvelle base et revérifier : ce refus garantit qu’un seul intégrateur agit à la fois. Les conflits de documentation (`ETAT_PROJET.md`, `MEMOIRE_PARTAGEE.md`, notes de version, rapports) se résolvent en conservant les deux contributions, sans doublon. Les éléments durables de la note de chantier rejoignent la mémoire commune à ce moment.
- **Arrêt et question à Yann** au lieu d’intégrer : conflit sur du code ou des migrations, vérification de la tâche ou du résultat combiné en échec, ou deux versions concurrentes d’un même besoin (comparatif). Conserver alors la branche poussée, expliquer précisément le blocage et attendre sa décision. L’intégration dans `beta` n’autorise jamais la promotion vers `main`, la publication d’une bêta, un déploiement ni une intervention sur un NAS : ces décisions restent à Yann. Après intégration réussie, retirer le worktree temporaire s’il est propre ; la suppression de la branche distante reste une action distincte.

Pour Cozytouch, pousser uniquement vers le fork `origin` de Yann. Les contributions vers `upstream` suivent les autorisations et règles spécifiques du projet. Le `CLAUDE.md` contient le guide technique amont.

Les conventions communes du dossier Développements logiciels s'appliquent.
Lire aussi `CLAUDE.md`, `MEMORY.md`, `ETAT_PROJET.md` et `MEMOIRE_PARTAGEE.md`.

- `origin` : https://github.com/kangaroos4ever/cozytouch.git (fork de Yann).
- `upstream` : https://github.com/gduteil/cozytouch.git (projet d'origine).
- Développement dans `cozytouch-Beta`, branche `beta` ; `cozytouch` reste sur
  `main`. Préserver les changements locaux, récupérer origin avant travail,
  avancer uniquement par fast-forward, pousser chaque commit immédiatement.
- Yann a autorisé le 12 novembre 2026 la proposition des corrections à
  upstream : Pull Request https://github.com/gduteil/cozytouch/pull/213,
  depuis origin/fix-cloud-recovery vers gduteil/main. Cette autorisation
  remplace la suspension antérieure. Ne pas fusionner, promouvoir main ni
  proposer d’autres changements sans autorisation correspondante.
- Ne rien installer sur le Mac sans nouvelle autorisation. Les dépendances
  nécessaires aux tests peuvent être installées dans les runners GitHub Actions.
- Ne pas lire le jeton GitHub ni l'inscrire dans les fichiers ou commandes.
- Ne pas tester avec un compte Cozytouch réel. Utiliser les réponses simulées.
- Avant push, lancer `scripts/check.sh` si son environnement existe. En son
  absence, signaler la limite, vérifier ce qui est possible sans installation
  et suivre la CI du fork. Ne pas annoncer de validation Home Assistant réelle.
- Conserver les règles du projet d'origine pour les contributions futures ;
  ne pas déclencher de release, de tag ou de déploiement.

## Charte graphique du projet

Consulter la charte du logiciel [`CHARTE_GRAPHIQUE.md`](<CHARTE_GRAPHIQUE.md>) avant de
créer ou de modifier un écran. Appliquer les règles documentées aux éléments touchés et
mettre à jour la charte dans le même chantier lorsqu’une évolution visuelle est validée.

Lorsqu’un logiciel possède un back-office, documenter explicitement dans sa charte
les écrans d’administration et, lorsqu’il existe, le front-office. Indiquer ce qui est
commun et préciser par espace la hiérarchie des textes, les espacements, la navigation,
les commandes et leurs états. Cette règle vaut aussi pour une administration native.
Regrouper les petites variations autour de valeurs de référence par usage.
