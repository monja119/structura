import unittest
from decimal import Decimal

from dalot.calculator import calculer_epaisseur
from dalot.validation import ErreurSaisie, lire_portee


class TestCalcul(unittest.TestCase):
    def test_exemple_du_cahier_des_charges(self):
        resultat = calculer_epaisseur(lire_portee("1"))
        self.assertAlmostEqual(float(resultat.epaisseur_min_cm), 2.857142857, places=7)
        self.assertAlmostEqual(float(resultat.epaisseur_max_cm), 3.333333333, places=7)

    def test_autre_portee_et_virgule_decimale(self):
        resultat = calculer_epaisseur(lire_portee(" 3,5 "))
        self.assertEqual(resultat.portee_m, Decimal("3.5"))
        self.assertEqual(resultat.epaisseur_min_cm, Decimal("10.0"))
        self.assertAlmostEqual(float(resultat.epaisseur_max_cm), 11.666666667, places=7)

    def test_saisie_invalide(self):
        for texte in ("", " ", "abc", "1,2,3", "0", "-1", "NaN", "Infinity"):
            with self.subTest(texte=texte), self.assertRaises(ErreurSaisie):
                lire_portee(texte)

    def test_calcul_refuse_valeur_invalide_meme_sans_interface(self):
        for portee in (Decimal("0"), Decimal("-3"), Decimal("NaN"), Decimal("Infinity")):
            with self.subTest(portee=portee), self.assertRaises(ValueError):
                calculer_epaisseur(portee)


if __name__ == "__main__":
    unittest.main()
