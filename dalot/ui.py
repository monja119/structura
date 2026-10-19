"""Fenêtre de saisie et de restitution Tkinter."""

import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, ttk

from .calculator import Resultat, calculer_epaisseur
from .presentation import AVERTISSEMENT, nombre
from .rapport import exporter_pdf
from .validation import ErreurSaisie, lire_portee


class Application(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Structura")
        self.geometry("820x650")
        self.minsize(680, 590)
        self.configure(bg="#f3f6f9")
        self.resultat: Resultat | None = None
        self.portee = tk.StringVar()
        self.erreur = tk.StringVar()
        self.valeur_min = tk.StringVar(value="—")
        self.valeur_max = tk.StringVar(value="—")
        self._styles()
        self._construire()
        self.portee.trace_add("write", self._saisie_modifiee)
        self.entree.focus_set()

    def _styles(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Fond.TFrame", background="#f3f6f9")
        style.configure("Carte.TFrame", background="#ffffff")
        style.configure("Titre.TLabel", background="#f3f6f9", foreground="#17324a",
                        font=("Arial", 21, "bold"))
        style.configure("SousTitre.TLabel", background="#f3f6f9", foreground="#566b7e",
                        font=("Arial", 10))
        style.configure("Section.TLabel", background="#ffffff", foreground="#17324a",
                        font=("Arial", 12, "bold"))
        style.configure("Texte.TLabel", background="#ffffff", foreground="#354d61",
                        font=("Arial", 10))
        style.configure("Unite.TLabel", background="#ffffff", foreground="#536779",
                        font=("Arial", 11))
        style.configure("Aide.TLabel", background="#ffffff", foreground="#697d8e",
                        font=("Arial", 9))
        style.configure("Erreur.TLabel", background="#ffffff", foreground="#b03636",
                        font=("Arial", 9))
        style.configure("Valeur.TLabel", background="#ffffff", foreground="#126b74",
                        font=("Arial", 21, "bold"))
        style.configure("Primaire.TButton", font=("Arial", 10, "bold"), padding=(18, 10),
                        foreground="#ffffff", background="#126b74")
        style.map("Primaire.TButton", background=[("active", "#0d5057")])
        style.configure("Secondaire.TButton", font=("Arial", 10), padding=(14, 10))
        style.configure("Saisie.TEntry", padding=8, font=("Arial", 11))

    def _construire(self) -> None:
        conteneur = ttk.Frame(self, style="Fond.TFrame", padding=(28, 23))
        conteneur.pack(fill="both", expand=True)
        conteneur.columnconfigure(0, weight=1)
        ttk.Label(conteneur, text="Structura",
                  style="Titre.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(conteneur, text="Pré-dimensionnement d'une dalle de dalot · Estimation indicative de l'épaisseur.",
                  style="SousTitre.TLabel").grid(row=1, column=0, sticky="w", pady=(4, 20))

        saisie = ttk.Frame(conteneur, style="Carte.TFrame", padding=20)
        saisie.grid(row=2, column=0, sticky="ew")
        saisie.columnconfigure(0, weight=1)
        ttk.Label(saisie, text="01  Paramètre", style="Section.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(saisie, text="Portée entre les appuis (L) *", style="Texte.TLabel").grid(
            row=1, column=0, sticky="w", pady=(16, 5))
        ligne = ttk.Frame(saisie, style="Carte.TFrame")
        ligne.grid(row=2, column=0, sticky="ew")
        ligne.columnconfigure(0, weight=1)
        self.entree = ttk.Entry(ligne, textvariable=self.portee, style="Saisie.TEntry")
        self.entree.grid(row=0, column=0, sticky="ew")
        ttk.Label(ligne, text="m", style="Unite.TLabel").grid(row=0, column=1, padx=(12, 3))
        ttk.Label(saisie, text="Saisissez un nombre strictement positif, par exemple 1 ou 2,50.",
                  style="Aide.TLabel").grid(row=3, column=0, sticky="w", pady=(7, 0))
        ttk.Label(saisie, textvariable=self.erreur, style="Erreur.TLabel", wraplength=590).grid(
            row=4, column=0, sticky="w", pady=(6, 0))

        actions = ttk.Frame(conteneur, style="Fond.TFrame")
        actions.grid(row=3, column=0, sticky="w", pady=(16, 19))
        ttk.Button(actions, text="Calculer", style="Primaire.TButton",
                   command=self.calculer).pack(side="left", padx=(0, 10))
        ttk.Button(actions, text="Réinitialiser", style="Secondaire.TButton",
                   command=self.reinitialiser).pack(side="left", padx=(0, 10))
        self.bouton_pdf = ttk.Button(actions, text="Exporter en PDF", style="Secondaire.TButton",
                                     command=self.exporter, state="disabled")
        self.bouton_pdf.pack(side="left")

        resultats = ttk.Frame(conteneur, style="Carte.TFrame", padding=20)
        resultats.grid(row=4, column=0, sticky="ew")
        resultats.columnconfigure(0, weight=1)
        resultats.columnconfigure(1, weight=1)
        ttk.Label(resultats, text="02  Résultats estimés", style="Section.TLabel").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 17))
        self._bloc_resultat(resultats, 0, "Épaisseur minimale", self.valeur_min)
        self._bloc_resultat(resultats, 1, "Épaisseur maximale", self.valeur_max)
        self.bind("<Return>", lambda _event: self.calculer())

    def _bloc_resultat(self, parent: ttk.Frame, colonne: int, titre: str,
                       valeur: tk.StringVar) -> None:
        bloc = ttk.Frame(parent, style="Carte.TFrame")
        bloc.grid(row=1, column=colonne, sticky="ew", padx=(0, 16) if colonne == 0 else (16, 0))
        ttk.Label(bloc, text=titre, style="Texte.TLabel").pack(anchor="w")
        ttk.Label(bloc, textvariable=valeur, style="Valeur.TLabel").pack(anchor="w", pady=(7, 3))

    def _saisie_modifiee(self, *_args: object) -> None:
        self.resultat = None
        self.bouton_pdf.configure(state="disabled")
        self.valeur_min.set("—")
        self.valeur_max.set("—")
        self.erreur.set("")

    def calculer(self) -> None:
        try:
            resultat = calculer_epaisseur(lire_portee(self.portee.get()))
        except (ErreurSaisie, ValueError) as exc:
            self._saisie_modifiee()
            self.erreur.set(str(exc))
            self.entree.focus_set()
            return
        self.resultat = resultat
        self.erreur.set("")
        self.valeur_min.set(f"{nombre(resultat.epaisseur_min_cm, 2)} cm")
        self.valeur_max.set(f"{nombre(resultat.epaisseur_max_cm, 2)} cm")
        self.bouton_pdf.configure(state="normal")

    def reinitialiser(self) -> None:
        self.portee.set("")
        self._saisie_modifiee()
        self.entree.focus_set()

    def exporter(self) -> None:
        if self.resultat is None:
            return
        destination = filedialog.asksaveasfilename(
            parent=self, title="Enregistrer le rapport", defaultextension=".pdf",
            filetypes=[("Document PDF", "*.pdf")], initialfile="rapport_dalle_dalot.pdf",
        )
        if not destination:
            return
        try:
            exporter_pdf(self.resultat, Path(destination))
        except (OSError, ValueError) as exc:
            messagebox.showerror("Export impossible", f"Le rapport n'a pas pu être enregistré :\n{exc}", parent=self)
            return
        messagebox.showinfo("Rapport enregistré", f"Rapport PDF enregistré :\n{destination}", parent=self)


def lancer() -> None:
    Application().mainloop()
