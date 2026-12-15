"""Lancer le serveur : uvicorn app.main:app --reload"""
from datetime import date, timedelta
from itertools import combinations

from app.api import creer_app
from app.depot import DepotMemoire
from app.modeles import Match
from app.service import Service


def depot_de_demonstration() -> DepotMemoire:
    """3 poules de 4 équipes ; chaque équipe rencontre les 3 autres (RM-02, RM-03)."""
    depot = DepotMemoire()
    noms = "ABCDEFGHIJKL"
    for poule in (1, 2, 3):
        equipes = list(noms[(poule - 1) * 4: poule * 4])
        depot.ajouter_poule(poule, equipes)
        for n, (e1, e2) in enumerate(combinations(equipes, 2)):
            depot.ajouter_match(Match(f"P{poule}-{e1}-{e2}", poule, e1, e2,
                                      date.today() + timedelta(days=n), f"Arbitre {n % 6 + 1}"))
    return depot


app = creer_app(Service(depot_de_demonstration()))
