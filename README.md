# Structura

Application de bureau locale (Python/Tkinter) pour estimer la plage d'épaisseur d'une dalle de dalot à partir de la portée entre les appuis.

## Installation

Prérequis : Python 3 avec Tkinter et `pip`. Tkinter dépend de bibliothèques système qui ne sont pas installées par `pip` :

- **Arch Linux** : `sudo pacman -Syu tk` (fournit `libtk8.6.so` et `libtcl8.6.so`).
- **Debian/Ubuntu** : installer le paquet système `python3-tk` correspondant à la version de Python utilisée.

Pour vérifier Tkinter : `python -c "import tkinter; print('Tkinter OK')"`.

```bash
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/python -m dalot
```

Sous Windows, remplacer `venv/bin/python` par `venv\Scripts\python.exe`. L'application fonctionne ensuite sans connexion Internet.

Depuis le dossier `dalot/`, la commande `python __main__.py` fonctionne également si les dépendances ont été installées dans l'environnement actif.

## Utilisation

1. Saisir la portée **L** entre les appuis en **mètres** (virgule ou point décimal accepté).
2. Cliquer sur **Calculer** ou appuyer sur **Entrée**. Les épaisseurs minimale et maximale apparaissent en centimètres, avec leur équivalent en mètres.
3. Cliquer sur **Exporter en PDF** pour enregistrer un rapport daté contenant les données, les résultats et les limites du calcul.
4. **Réinitialiser** efface les données et les résultats. Modifier la portée invalide immédiatement les résultats précédents et désactive l'export jusqu'au prochain calcul.

**Exemple :** pour une portée de `1 m`, l'épaisseur estimée est comprise entre **2,86 cm** et **3,33 cm**. L'affichage est arrondi à deux décimales en cm et quatre en m dans le rapport PDF ; les calculs sont effectués avant arrondi.

Seule l'estimation indicative décrite dans le cahier des charges actuel est disponible. Les autres paramètres, méthodes, domaines d'application et règles d'arrondi techniques restent à faire valider. Cette estimation **ne constitue ni une justification structurelle ni une validation de sécurité** ; elle doit être vérifiée par un professionnel compétent selon les règles applicables.

## Tests

```bash
venv/bin/python -m unittest discover -s tests -v
```

L'interface nécessite un environnement graphique et une installation fonctionnelle de Tkinter ; les tests de calcul et d'export peuvent s'exécuter sans écran.
