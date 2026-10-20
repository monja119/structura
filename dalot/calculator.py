"""Formule indicative du cahier des charges, indépendante de l'interface."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass(frozen=True)
class Resultat:
    portee_m: Decimal
    epaisseur_min_m: Decimal
    epaisseur_max_m: Decimal

    @property
    def epaisseur_min_cm(self) -> Decimal:
        return self.epaisseur_min_m * 1000

    @property
    def epaisseur_max_cm(self) -> Decimal:
        return self.epaisseur_max_m * 1000


def calculer_epaisseur(portee_m: Decimal) -> Resultat:
    if not portee_m.is_finite() or portee_m <= 0:
        raise ValueError("La portée doit être finie et strictement positive.")
    return Resultat(portee_m, portee_m / Decimal(35), portee_m / Decimal(30))
