"""Présentation commune aux résultats à l'écran et dans le rapport."""

from decimal import Decimal


def nombre(valeur: Decimal, decimales: int) -> str:
    return f"{valeur:,.{decimales}f}".replace(",", " ").replace(".", ",")


AVERTISSEMENT = (
    "Estimation indicative uniquement : ce résultat ne constitue ni une justification "
    "structurelle ni une validation de la sécurité de la dalle. À faire vérifier "
    "par un professionnel compétent selon les règles applicables."
)
