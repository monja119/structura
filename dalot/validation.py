"""Contrôle des données saisies avant le calcul."""

from decimal import Decimal, InvalidOperation


class ErreurSaisie(ValueError):
    """La portée saisie ne permet pas de réaliser le calcul."""


def lire_portee(texte: str) -> Decimal:
    valeur = texte.strip().replace(",", ".")
    if not valeur:
        raise ErreurSaisie("Saisissez une portée entre les appuis, en mètres.")
    try:
        portee = Decimal(valeur)
    except InvalidOperation as exc:
        raise ErreurSaisie("La portée doit être un nombre (ex. : 1,50).") from exc
    if not portee.is_finite():
        raise ErreurSaisie("La portée doit être un nombre fini.")
    if portee <= 0:
        raise ErreurSaisie("La portée doit être strictement positive.")
    return portee
