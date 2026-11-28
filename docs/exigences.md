# Exigences — version 2

Sources : la demande initiale (P1 à P12, voir `tp/TP1-cadrage.md`) et les réponses du client (R1 à R14, `responses.md`).

## Exigences fonctionnelles
- **REQ-F-01a** — Le système doit permettre à un arbitre de saisir le score d'un match qu'il a arbitré. *(modifiée — R2, R11)*
- **REQ-F-01b** — Le système doit permettre à un arbitre de saisir les joueurs alignés d'un match qu'il a arbitré. *(nouvelle — R2)*
- **REQ-F-01c** — Le système doit permettre à un arbitre de saisir les cartons d'un match qu'il a arbitré. *(nouvelle — R2)*
- **REQ-F-02** — Le système doit calculer automatiquement le classement de chaque poule. *(modifiée — R2, R4, R9, R12)*
- **REQ-F-03** — Le système doit permettre à un supporter de consulter le classement de chaque poule. *(modifiée — R13)*
- **REQ-F-04** — Le système doit permettre à un capitaine de consulter les suspensions de ses joueurs. *(modifiée — R10, R11)*
- **REQ-F-05a** — Le système doit permettre au responsable du tournoi d'inscrire une équipe et ses joueurs. *(modifiée — R6, remplace « gérer les équipes »)*
- **REQ-F-05b** — Le système doit permettre au responsable du tournoi de retirer un joueur d'une équipe. *(modifiée — R6, remplace « gérer les équipes »)*
- **REQ-F-06** — Le système doit permettre au responsable du tournoi de programmer un match (date, heure, terrain). *(modifiée — R6, remplace « gérer le calendrier »)*
- **REQ-F-07** — Le système doit permettre au responsable du tournoi de reporter un match. *(modifiée — R6, remplace « gérer le calendrier »)*
- **REQ-F-08** — Le système doit permettre au responsable du tournoi de corriger un résultat déjà saisi, avec un motif. *(nouvelle — R3, R11)*
- **REQ-F-09** — Le système doit permettre au responsable du tournoi de corriger un carton déjà saisi, avec un motif. *(nouvelle — R3, R11)*
- **REQ-F-10** — Le système doit permettre au responsable du tournoi d'annuler un carton donné par erreur, avec un motif. *(nouvelle — R11)*
- **REQ-F-11** — Le système doit permettre au responsable du tournoi d'enregistrer le forfait d'une équipe absente. *(modifiée — R4, R11, remplace « sanctionner les équipes qui ne viennent pas »)*
- **REQ-F-12** — Le système doit déclarer perdu sur tapis vert un match où une équipe a aligné un joueur suspendu. *(modifiée — R9, R10, remplace « sanctionner les joueurs violents » en partie)*
- **REQ-F-13** — Le système doit exclure une équipe au deuxième forfait. *(nouvelle — R5)*
- **REQ-F-14** — Le système doit suspendre un joueur exclu ou deux fois averti dans des matchs différents. *(modifiée — R10, remplace « sanctionner les joueurs violents » en partie)*
- **REQ-F-15** — Le système doit permettre au responsable du tournoi de consulter la moyenne de buts par match, le nombre de forfaits et les points de discipline de chaque équipe. *(nouvelle — R13)*

## Règles métier
- **RM-01** — Les joueurs d'une équipe sont des étudiants de sa faculté. *(nouvelle — R1)*
- **RM-02** — Les 12 équipes sont réparties en 3 poules de 4. *(nouvelle — R2)*
- **RM-03** — Dans sa poule, chaque équipe rencontre une fois chacune des 3 autres. *(nouvelle — R2)*
- **RM-04** — Une victoire rapporte 3 points, un nul 1 point, une défaite 0 point. *(nouvelle — R4)*
- **RM-05** — Une équipe absente perd par forfait 0–3, et ce score compte dans les buts des deux équipes. *(nouvelle — R4)*
- **RM-06** — Au deuxième forfait, une équipe est exclue. *(nouvelle — R5)*
- **RM-07** — Les matchs déjà joués d'une équipe exclue gardent leur score. *(nouvelle — R5)*
- **RM-08** — Les matchs restants d'une équipe exclue sont aussitôt comptés perdus 0–3, même s'ils ne sont pas encore joués ; ce ne sont pas des forfaits. *(nouvelle — R5)*
- **RM-09** — Une équipe exclue est classée dernière de sa poule. *(nouvelle — R5)*
- **RM-10** — Une équipe inscrit de 12 à 18 joueurs. *(nouvelle — R5)*
- **RM-11** — Une équipe ne joue jamais deux matchs le même jour. *(nouvelle — R5)*
- **RM-12** — Un match reporté ou pas encore joué ne compte pas dans le classement. *(nouvelle — R6)*
- **RM-13** — Un match joué n'est jamais déprogrammé. *(nouvelle — R6)*
- **RM-14** — Un match perdu sur tapis vert parce qu'une équipe a aligné un joueur suspendu est compté 3–0 pour l'adversaire. *(nouvelle — R9)*
- **RM-15** — Exception à RM-14 : si l'adversaire avait gagné sur le terrain par plus de 3 buts d'écart, le score du terrain est gardé (6–2 reste 6–2 ; 5–2 devient 3–0). *(nouvelle — R9)*
- **RM-16** — Si les deux équipes alignent un joueur suspendu, le match est perdu 0–3 pour chacune. *(nouvelle — R9)*
- **RM-17** — Un match perdu sur tapis vert n'est pas un forfait. *(nouvelle — R10)*
- **RM-18** — Un joueur exclu (carton rouge) est suspendu pour le match suivant de son équipe. *(nouvelle — R10)*
- **RM-19** — Un joueur averti (carton jaune) dans 2 matchs différents est suspendu pour le match suivant de son équipe ; ses avertissements repartent alors à zéro. *(nouvelle — R10)*
- **RM-20** — Le match suivant est le prochain match que l'équipe joue réellement, même si un match a été reporté. *(nouvelle — R10)*
- **RM-21** — Un arbitre saisit seulement le match qu'il a arbitré, le jour même. *(nouvelle — R11)*
- **RM-22** — Seul le responsable du tournoi enregistre un forfait, corrige un résultat ou un carton, ou annule un carton donné par erreur, toujours avec un motif. *(nouvelle — R3, R11)*
- **RM-23** — Rien n'est jamais supprimé : une correction garde l'ancienne valeur dans l'historique. *(nouvelle — R3)*
- **RM-24** — Le responsable ne lève jamais une suspension autrement que par l'annulation d'un carton donné par erreur. *(nouvelle — R11)*
- **RM-25** — Après toute correction, le classement est recalculé. *(nouvelle — R3)*
- **RM-26** — À égalité de points, le départage se fait d'abord par la différence de buts, puis par le nombre de buts marqués, puis par le résultat du match entre les deux équipes. *(nouvelle — R12)*
- **RM-27** — Si deux équipes restent à égalité après RM-26, elles sont départagées par tirage au sort. *(nouvelle — R12)*
- **RM-28** — La moyenne de buts par match = buts ÷ matchs joués sur le terrain, sans les forfaits ni les tapis verts. *(nouvelle — R13)*
- **RM-29** — Les points de discipline d'une équipe sont de 1 par carton jaune et 3 par carton rouge. *(nouvelle — R13)*
- **RM-30** — Le classement est public ; la moyenne de buts, le nombre de forfaits et les points de discipline sont réservés au responsable. *(nouvelle — R13)*
- **RM-31** — Le capitaine voit les suspensions de ses joueurs ; le supporter consulte seulement. *(nouvelle — R11)*

## Exigences non fonctionnelles
- **REQ-NF-01** — Le système doit afficher un classement à jour. *(inchangée — voir Questions ouvertes : « en direct » ou « après chaque journée » ?)*
- **REQ-NF-02** — Le système doit être simple à utiliser. *(inchangée — indicateur à valider)*

## Hors périmètre v1
- Tournoi du personnel — R1
- Statistiques individuelles, comme le classement des buteurs — R14 (gardées au backlog en Won't, voir US-15)

## Questions ouvertes
Chaque question a l'hypothèse retenue en attendant la réponse du client.
- **Phase finale à élimination directe après les poules** — R7 (le client n'a pas décidé). Hypothèse : pas dans la première version.
- **Trois équipes ou plus à égalité** après la différence de buts et les buts marqués : R12 ne parle du « match entre les deux équipes » et du tirage au sort que pour deux équipes. Hypothèse : tirage au sort entre ces équipes.
- **« En direct » ou « après chaque journée » ?** La demande dit « en direct » (P6), R13 parle de « chaque journée ». Hypothèse : le classement est recalculé à chaque saisie ou correction.
- **Qu'est-ce qu'une « journée » ?** (R13)
- **Moyenne de buts :** un match perdu sur tapis vert dont le score du terrain est gardé (RM-15) compte-t-il dans la moyenne ? Hypothèse : non (« sans tapis verts »). Les buts des deux équipes sont-ils additionnés ? Hypothèse : oui.
- **Suspension purgée :** un joueur suspendu qui est quand même aligné purge-t-il sa suspension par ce match ? Hypothèse : oui, ce match est son « match suivant ».
- **Cartons :** que se passe-t-il pour deux jaunes dans le même match, et pour les jaunes d'un joueur qui reçoit un rouge ? Combien de points de discipline pour un rouge après deux jaunes ? Hypothèse : cas non géré tant que le client n'a pas répondu.
- **Annulation d'un carton après coup :** si le carton annulé avait entraîné un tapis vert déjà appliqué, tout est-il recalculé ? Hypothèse : oui (RM-25).
- **Deux équipes absentes au même match :** que vaut le match ? Hypothèse : forfait des deux équipes, 0–3 pour chacune, comme RM-16.
- **Rôle de l'arbitre principal** dans le système. Hypothèse : mêmes droits qu'un arbitre.
- **Désignation de l'arbitre d'un match** : la programmation d'un match (R6) ne cite pas d'arbitre, alors que l'arbitre ne saisit que « son » match (RM-21). Hypothèse : le responsable désigne l'arbitre en programmant le match.
- **Connexion des utilisateurs** (arbitres, capitaines, responsable). Hypothèse : un compte pour chacun, aucun pour le supporter.
- **Composition des poules** : qui répartit les équipes entre les 3 poules ? Hypothèse : le responsable, à l'inscription ou à l'import.
- **Retrait d'un joueur sous 12 joueurs** : est-ce autorisé ? Hypothèse : refusé (RM-10).
- **Import initial** des équipes et des joueurs depuis les fiches d'inscription (R8) : qui l'effectue, et est-il dans l'application ? Hypothèse : fait une fois au démarrage, avant la saisie des matchs.
- **Joueurs alignés :** combien au minimum, et doivent-ils être inscrits dans l'équipe ? Hypothèse : seuls des joueurs inscrits dans l'équipe peuvent être alignés.
