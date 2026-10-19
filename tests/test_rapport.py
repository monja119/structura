import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from dalot.calculator import calculer_epaisseur
from dalot.rapport import exporter_pdf


class TestRapport(unittest.TestCase):
    def test_export_pdf_contient_les_valeurs_sans_formules(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "rapport.pdf"
            exporter_pdf(calculer_epaisseur(Decimal("1")), chemin)
            contenu = chemin.read_bytes()
            self.assertTrue(contenu.startswith(b"%PDF-"))
            self.assertIn(b"2,86 cm", contenu)
            self.assertIn(b"3,33 cm", contenu)
            self.assertNotIn(b"L / 35", contenu)
            self.assertNotIn(b"L / 30", contenu)


if __name__ == "__main__":
    unittest.main()
