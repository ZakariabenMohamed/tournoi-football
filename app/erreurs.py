"""Les deux sortes de refus du Service (ADR-001 : l'API les traduit en codes HTTP)."""


class RegleNonRespectee(Exception):
    """La demande elle-même est refusée par une règle métier -> HTTP 400."""


class Conflit(Exception):
    """La demande est correcte, mais l'état actuel l'empêche -> HTTP 409."""
