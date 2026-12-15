"""Les objets métier (voir docs/modeles/domaine.drawio.png)."""
from dataclasses import dataclass
from datetime import date


@dataclass
class Match:
    id: str            # ex. "P1-A-B"
    poule: int
    equipe1: str
    equipe2: str
    date: date
    arbitre: str
    statut: str = "programmé"   # programmé, reporté, joué


@dataclass
class Resultat:
    match: str
    buts_equipe1: int
    buts_equipe2: int
    arbitre: str
    date: date


@dataclass
class Forfait:
    match: str
    equipe: str        # l'équipe absente
    motif: str


@dataclass
class DemandeResultat:
    match: str
    arbitre: str
    buts_equipe1: int
    buts_equipe2: int
