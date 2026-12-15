"""Fonctions d'aide pour construire la situation de départ des tests."""
from datetime import date

from app.depot import DepotMemoire
from app.modeles import Forfait, Match, Resultat

AUJOURDHUI = date(2026, 12, 5)   # « le jour même » de tous les tests


def poule_1(arbitre="Arbitre 1", jour=AUJOURDHUI) -> DepotMemoire:
    """Poule 1 : A, B, C, D, aucun match joué. Chaque match : id « P1-X-Y »."""
    depot = DepotMemoire()
    depot.ajouter_poule(1, ["A", "B", "C", "D"])
    for e1, e2 in [("A", "B"), ("A", "C"), ("A", "D"), ("B", "C"), ("B", "D"), ("C", "D")]:
        depot.ajouter_match(Match(f"P1-{e1}-{e2}", 1, e1, e2, jour, arbitre))
    return depot


def jouer(depot, e1, e2, buts1, buts2):
    """Saisit directement un résultat dans le dépôt (sans passer par US-02)."""
    depot.enregistrer_resultat(Resultat(f"P1-{e1}-{e2}", buts1, buts2, "Arbitre 1", AUJOURDHUI))


def forfait(depot, match, equipe):
    depot.enregistrer_forfait(Forfait(match, equipe, "Équipe absente au coup d'envoi"))


def ligne(classement, equipe):
    return next(l for l in classement if l["equipe"] == equipe)
