"""Génération locale d'un rapport PDF sur le calcul affiché."""

from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

from .calculator import Resultat
from .presentation import AVERTISSEMENT, nombre


def _paragraph(c: canvas.Canvas, texte: str, x: float, y: float, largeur: float) -> float:
    mots = texte.split()
    ligne = ""
    for mot in mots:
        essai = f"{ligne} {mot}".strip()
        if ligne and stringWidth(essai, "Helvetica", 10) > largeur:
            c.drawString(x, y, ligne)
            y -= 16
            ligne = mot
        else:
            ligne = essai
    if ligne:
        c.drawString(x, y, ligne)
        y -= 16
    return y


def exporter_pdf(resultat: Resultat, destination: str | Path) -> None:
    chemin = Path(destination)
    c = canvas.Canvas(str(chemin), pagesize=A4, pageCompression=0)
    c.setTitle("Structura — rapport de calcul")
    c.setAuthor("Structura")
    largeur, hauteur = A4
    x, y = 55, hauteur - 65

    c.setFillColor(colors.HexColor("#17324a"))
    c.setFont("Helvetica-Bold", 17)
    c.drawString(x, y, "Structura")
    y -= 25
    c.setFont("Helvetica", 10)
    c.setFillColor(colors.HexColor("#536779"))
    c.drawString(x, y, "Pré-dimensionnement d'une dalle de dalot")
    y -= 20
    c.drawString(x, y, f"Date du calcul : {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    y -= 36

    c.setFillColor(colors.HexColor("#17324a"))
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "Paramètre saisi")
    y -= 24
    c.setFont("Helvetica", 11)
    c.drawString(x, y, f"Portée entre les appuis (L) : {str(resultat.portee_m).replace('.', ',')} m")
    y -= 42

    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, "Résultats")
    y -= 26
    c.setFont("Helvetica", 11)
    c.drawString(x, y, f"Épaisseur minimale : {nombre(resultat.epaisseur_min_cm, 2)} cm "
                    f"({nombre(resultat.epaisseur_min_m, 4)} m)")
    y -= 22
    c.drawString(x, y, f"Épaisseur maximale : {nombre(resultat.epaisseur_max_cm, 2)} cm "
                    f"({nombre(resultat.epaisseur_max_m, 4)} m)")
    y -= 42

    c.setFillColor(colors.HexColor("#965021"))
    c.setFont("Helvetica-Bold", 11)
    c.drawString(x, y, "Limites du calcul")
    y -= 21
    c.setFont("Helvetica", 10)
    _paragraph(c, AVERTISSEMENT, x, y, largeur - 2 * x)
    c.save()
