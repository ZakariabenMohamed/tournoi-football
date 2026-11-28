# US-01 — Consulter le classement d'une poule

En tant que supporter, je veux consulter le classement d'une poule, calculé automatiquement selon toutes les règles du tournoi
afin de suivre le tournoi sans contestation.

**Exigences liées :** REQ-F-02, REQ-F-03, RM-02, RM-04 à RM-09, RM-12, RM-14 à RM-17, RM-22, RM-23, RM-25 à RM-27

## Exemples
Situation de départ : poule 1 de quatre équipes A, B, C, D, aucun match joué. Chaque exemple part de cette situation, sauf indication contraire.
Un forfait est toujours enregistré par le responsable du tournoi (RM-22).

| #  | Situation et événement | Résultat attendu | Règle | Code HTTP |
|----|------------------------|------------------|-------|-----------|
| 1  | A bat B 2–1 | A : 3 points, différence +1 ; B : 0 point, différence −1 | RM-04 : victoire 3 points, défaite 0 | 200 |
| 2  | A et B font 1–1 | A : 1 point ; B : 1 point | RM-04 : nul 1 point | 200 |
| 3  | B ne se présente pas contre A ; forfait enregistré | Match compté A 3–0 B : A 3 points (3 marqués, 0 encaissé) ; B 0 point (0 marqué, 3 encaissés) ; B a 1 forfait | RM-05 : forfait 0–3, compté dans les buts | 200 |
| 4  | B a déjà 1 forfait (contre A) ; B ne se présente pas contre C (2e forfait) ; B–D pas encore joué | B exclue ; B–C compté 0–3 ; B–D compté aussitôt 0–3 pour D (D : 3 points, +3) sans être un forfait : B garde 2 forfaits ; B classée 4e | RM-06, RM-08, RM-09 : exclusion, matchs restants, dernière | 200 |
| 5  | B a battu D 4–1 sur le terrain, puis fait forfait contre A, puis contre C | B exclue ; B–D reste 4–1 (B garde ses 3 points de ce match) ; B classée 4e, D 3e (D n'a aucun point) | RM-07, RM-09 : score gardé, mais dernière | 200 |
| 6  | A aligne un joueur suspendu et bat B 2–1 sur le terrain | Match compté 3–0 pour B : B 3 points (+3), A 0 point (−3) ; A n'a aucun forfait | RM-14, RM-17 : tapis vert, pas un forfait | 200 |
| 7  | A aligne un joueur suspendu ; B gagne 5–2 (écart de 3 buts) | Match compté 3–0 pour B | RM-14 : l'écart n'est pas supérieur à 3 | 200 |
| 8  | A aligne un joueur suspendu ; B gagne 6–2 (écart de 4 buts) | Le score du terrain est gardé : B 6–2 ; B 3 points (+4), A 0 point (−4) | RM-15 : écart supérieur à 3 | 200 |
| 9  | A et B alignent chacune un joueur suspendu (2–1 pour A sur le terrain) | Match perdu 0–3 par chacune : A 0 point, B 0 point, chacune 0 marqué, 3 encaissés (−3) | RM-16 : les deux équipes fautives | 200 |
| 10 | A–B est programmé puis reporté ; A bat C 1–0 | A–B ne compte pas : A 3 points (1 match compté), B 0 point (0 match compté) | RM-12 : match reporté ne compte pas | 200 |
| 11 | B ne se présente pas contre A (forfait) ; C bat D 1–0 | Classement : A (3 points, +3), C (3 points, +1), D (0 point, −1), B (0 point, −3) | RM-05 + RM-26 : le forfait compte dans la différence de buts | 200 |
| 12 | A bat C 2–0 ; B bat D 3–1 | Classement : B, A, D, C. B devant A (3 points, +2 chacune, 3 buts marqués contre 2) ; D devant C (0 point, −2 chacune, 1 but marqué contre 0) | RM-26 : buts marqués | 200 |
| 13 | A bat B 1–0 ; C bat A 1–0 ; B bat D 1–0 | Classement : C (3 points, +1), A, B, D. A devant B : 3 points, différence 0 et 1 but marqué chacune, A a battu B | RM-26 : résultat du match entre les deux équipes | 200 |
| 14 | Poule complète : A–B 1–1, A–C 2–0, B–C 2–0, A–D 0–0, B–D 0–0, C–D 1–0 | A et B : 5 points, +2, 3 marqués, match entre elles nul : tirage au sort pour les 2 premières places ; puis C (3 points), puis D (2 points) | RM-27 : tirage au sort | 200 |
| 15 | A–B saisi 2–1 ; le responsable corrige en 1–2 avec le motif « score mal saisi » | Classement recalculé : B 3 points, A 0 point ; le score 2–1 reste dans l'historique | RM-22, RM-23, RM-25 : correction, rien supprimé, recalcul | 200 |
| 16 | B a déjà 1 forfait ; B aligne un joueur suspendu contre C et perd sur tapis vert | B n'est pas exclue : elle garde 1 forfait | RM-17 + RM-06 : tapis vert différent d'un forfait | 200 |
| 17 | A bat B 1–0 ; B bat C 1–0 ; C bat A 1–0 | À confirmer : A, B, C ont 3 points, différence 0 et 1 but marqué ; « le match entre les deux équipes » ne s'applique pas à trois équipes | Question ouverte | 200 (hypothèse : tirage au sort) |
| 18 | Consulter le classement de la poule 4 | Refusée : il n'y a que 3 poules | RM-02 : 3 poules de 4 | 400 |

## Critères d'acceptation
- [ ] Étant donné que A a battu B 2–1, quand je consulte le classement de la poule 1, alors A a 3 points avec une différence de +1 et B a 0 point avec une différence de −1.
- [ ] Étant donné que le responsable a enregistré le forfait de B contre A, quand je consulte le classement, alors A a 3 points avec 3 buts marqués et 0 encaissé, et B a 0 point avec 0 but marqué et 3 encaissés.
- [ ] Étant donné que B a déjà un forfait et que le responsable enregistre un deuxième forfait de B contre C, quand je consulte le classement, alors B est classée 4e, le match B–D non joué est compté 0–3 pour D et B a toujours 2 forfaits.
- [ ] Étant donné que A a aligné un joueur suspendu et que B a gagné 5–2, quand je consulte le classement, alors le match est compté 3–0 pour B.
- [ ] Étant donné que A a aligné un joueur suspendu et que B a gagné 6–2, quand je consulte le classement, alors le match est compté 6–2 pour B.
- [ ] Étant donné que A et B ont chacune 3 points avec +2 de différence, 3 buts marqués pour B et 2 pour A, quand je consulte le classement, alors B est classée devant A.
- [ ] Étant donné que A–B est reporté et que A a battu C 1–0, quand je consulte le classement, alors A a 3 points et B a 0 point, sans match compté pour B.
- [ ] Étant donné que A–B a été saisi 2–1 puis corrigé en 1–2 par le responsable avec un motif, quand je consulte le classement, alors B a 3 points et A a 0 point.
- [ ] Étant donné qu'il n'y a que 3 poules, quand je demande le classement de la poule 4, alors la demande est refusée avec un message qui indique que les poules vont de 1 à 3.

## Questions ouvertes
- Ligne 17 : que décider quand trois équipes (ou plus) restent à égalité après la différence de buts et les buts marqués ? Hypothèse en attendant la réponse du client : tirage au sort entre ces équipes.
- « En direct » (demande initiale) ou « après chaque journée » (R13) : quand le classement affiché est-il mis à jour ? Hypothèse : recalcul à chaque saisie ou correction.
- Un match perdu sur tapis vert dont le score du terrain est gardé (ligne 8) compte-t-il dans les buts du classement ? Hypothèse : oui, le score gardé compte comme tout score compté (R9).
