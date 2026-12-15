"""L'API : reçoit les requêtes HTTP, renvoie code + message. Aucune règle métier (ADR-001)."""
from dataclasses import asdict

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

from app.erreurs import Conflit, RegleNonRespectee
from app.modeles import DemandeResultat


class DemandeResultatHTTP(BaseModel):
    match: str
    arbitre: str
    buts_equipe1: int      # pas de ge=0 ici : « buts valides ? » est une règle du Service
    buts_equipe2: int


def creer_app(service) -> FastAPI:
    app = FastAPI(title="Tournoi de football inter-facultés")

    @app.exception_handler(RegleNonRespectee)
    def regle(_, erreur):
        return JSONResponse(status_code=400, content={"message": str(erreur)})

    @app.exception_handler(Conflit)
    def conflit(_, erreur):
        return JSONResponse(status_code=409, content={"message": str(erreur)})

    @app.get("/poules/{poule}/classement")
    def classement(poule: int):
        return service.classement(poule)

    @app.post("/resultats", status_code=201)
    def saisir_resultat(demande: DemandeResultatHTTP):
        resultat = service.saisir_resultat(DemandeResultat(**demande.model_dump()))
        match = service.depot.lire_match(resultat.match)
        corps = asdict(resultat)
        corps["equipe1"], corps["equipe2"] = match.equipe1, match.equipe2
        corps["date"] = resultat.date.isoformat()
        return corps

    return app
