"""Le Dépôt : lit et enregistre les données. Aucune règle métier ici (ADR-001).

Version en mémoire : suffisante pour le TP4, et chaque test repart d'un dépôt neuf.
Une version SQLite pourra remplacer cette classe sans toucher au Service.
"""
from app.modeles import Forfait, Match, Resultat


class DepotMemoire:
    def __init__(self):
        self._poules: dict[int, list[str]] = {}
        self._matchs: dict[str, Match] = {}
        self._resultats: dict[str, Resultat] = {}
        self._forfaits: list[Forfait] = []

    # --- écriture -------------------------------------------------------
    def ajouter_poule(self, numero: int, equipes: list[str]) -> None:
        self._poules[numero] = list(equipes)

    def ajouter_match(self, match: Match) -> None:
        self._matchs[match.id] = match

    def enregistrer_resultat(self, resultat: Resultat) -> Resultat:
        self._resultats[resultat.match] = resultat
        self._matchs[resultat.match].statut = "joué"
        return resultat

    def enregistrer_forfait(self, forfait: Forfait) -> Forfait:
        self._forfaits.append(forfait)
        return forfait

    # --- lecture --------------------------------------------------------
    def equipes_de(self, poule: int) -> list[str]:
        return list(self._poules[poule])

    def matchs_de(self, poule: int) -> list[Match]:
        return [m for m in self._matchs.values() if m.poule == poule]

    def lire_match(self, match_id: str) -> Match | None:
        return self._matchs.get(match_id)

    def lire_resultat(self, match_id: str) -> Resultat | None:
        return self._resultats.get(match_id)

    def forfaits_de(self, poule: int) -> list[Forfait]:
        ids = {m.id for m in self.matchs_de(poule)}
        return [f for f in self._forfaits if f.match in ids]
