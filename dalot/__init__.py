"""Outil local de pré-dimensionnement d'une dalle de dalot."""

from .calculator import Resultat, calculer_epaisseur
from .validation import ErreurSaisie, lire_portee

__all__ = ["Resultat", "calculer_epaisseur", "ErreurSaisie", "lire_portee"]
