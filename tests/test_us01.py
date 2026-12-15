"""US-01 — Consulter le classement d'une poule : exemples de docs/stories/US-01-*.md
(numéros = lignes du tableau). Ce fichier protège ce qui marche déjà.
Les exemples 6–9, 14, 16 (tapis vert, tirage au sort) dépendent de US-03, US-04, RM-27 : pas encore codés."""
from tests.outils import forfait, jouer, ligne


def test_exemple_1_victoire(service, depot):
    jouer(depot, "A", "B", 2, 1)
    c = service.classement(1)
    assert (ligne(c, "A")["points"], ligne(c, "A")["difference"]) == (3, 1)
    assert (ligne(c, "B")["points"], ligne(c, "B")["difference"]) == (0, -1)


def test_exemple_2_nul(service, depot):
    jouer(depot, "A", "B", 1, 1)
    c = service.classement(1)
    assert ligne(c, "A")["points"] == ligne(c, "B")["points"] == 1


def test_exemple_3_forfait(service, depot):
    forfait(depot, "P1-A-B", "B")
    c = service.classement(1)
    assert (ligne(c, "A")["points"], ligne(c, "A")["buts_pour"], ligne(c, "A")["buts_contre"]) == (3, 3, 0)
    assert (ligne(c, "B")["points"], ligne(c, "B")["buts_pour"], ligne(c, "B")["buts_contre"]) == (0, 0, 3)
    assert ligne(c, "B")["forfaits"] == 1


def test_exemple_4_deuxieme_forfait_exclusion(service, depot):
    forfait(depot, "P1-A-B", "B")
    forfait(depot, "P1-B-C", "B")          # B–D pas encore joué
    c = service.classement(1)
    assert ligne(c, "B")["exclue"] and ligne(c, "B")["rang"] == 4
    assert (ligne(c, "D")["points"], ligne(c, "D")["difference"]) == (3, 3)
    assert ligne(c, "B")["forfaits"] == 2   # B–D compté 0–3 mais ce n'est pas un forfait


def test_exemple_5_exclue_garde_ses_matchs_joues(service, depot):
    jouer(depot, "B", "D", 4, 1)
    forfait(depot, "P1-A-B", "B")
    forfait(depot, "P1-B-C", "B")
    c = service.classement(1)
    assert ligne(c, "B")["rang"] == 4 and ligne(c, "D")["rang"] == 3
    assert ligne(c, "D")["points"] == 0


def test_exemple_10_match_reporte_ne_compte_pas(service, depot):
    jouer(depot, "A", "C", 1, 0)           # A–B jamais joué
    c = service.classement(1)
    assert (ligne(c, "A")["points"], ligne(c, "A")["joues"]) == (3, 1)
    assert (ligne(c, "B")["points"], ligne(c, "B")["joues"]) == (0, 0)


def test_exemple_11_forfait_compte_dans_la_difference(service, depot):
    forfait(depot, "P1-A-B", "B")
    jouer(depot, "C", "D", 1, 0)
    c = service.classement(1)
    assert [l["equipe"] for l in c] == ["A", "C", "D", "B"]


def test_exemple_12_buts_marques(service, depot):
    jouer(depot, "A", "C", 2, 0)
    jouer(depot, "B", "D", 3, 1)
    assert [l["equipe"] for l in service.classement(1)] == ["B", "A", "D", "C"]


def test_exemple_13_match_entre_les_deux_equipes(service, depot):
    jouer(depot, "A", "B", 1, 0)
    jouer(depot, "A", "C", 0, 1)
    jouer(depot, "B", "D", 1, 0)
    assert [l["equipe"] for l in service.classement(1)] == ["C", "A", "B", "D"]


def test_exemple_18_poule_inexistante_regle(service):
    from app.erreurs import RegleNonRespectee
    import pytest
    with pytest.raises(RegleNonRespectee, match="3 poules"):
        service.classement(4)


def test_exemple_18_poule_inexistante_contrat(client):
    reponse = client.get("/poules/4/classement")
    assert reponse.status_code == 400
    assert "3 poules" in reponse.json()["message"]


def test_exemple_1_contrat(client, depot):
    jouer(depot, "A", "B", 2, 1)
    reponse = client.get("/poules/1/classement")
    assert reponse.status_code == 200
    assert reponse.json()[0]["equipe"] == "A"
