# Cahier des charges
## Application de pré-dimensionnement d’une dalle de dalot

**Version :** 1.0  
**Date :** 18 octobre 2026  
**Type de solution :** application de bureau Python avec interface Tkinter  
**Statut :** spécifications initiales à confirmer après réception et validation des documents techniques

---

## 1. Présentation du projet

### 1.1 Contexte

Le projet consiste à développer une application de bureau simple permettant d’automatiser certains calculs de pré-dimensionnement d’une dalle de dalot. Les formules et les règles de calcul seront fournies par la commanditaire dans un document technique.

L’application devra remplacer les calculs manuels répétitifs par une interface dans laquelle l’utilisateur saisit les paramètres nécessaires, lance le calcul et consulte les résultats.

### 1.2 Objectif principal

Développer un outil local, simple et fiable, qui applique les formules techniques validées et affiche les résultats de manière claire.

### 1.3 Objectifs spécifiques

- Permettre la saisie des paramètres nécessaires aux calculs.
- Automatiser les formules communiquées et validées par la commanditaire.
- Afficher les résultats et, lorsque cela est utile, les étapes de calcul.
- Vérifier la validité des données saisies et la cohérence des unités.
- Permettre, si cette option est confirmée, l’exportation des résultats dans un rapport PDF.
- Fonctionner sans connexion Internet et sans serveur distant.

---

## 2. Périmètre du projet

### 2.1 Inclus dans la première version

- Une application de bureau à fenêtre unique.
- Une interface graphique développée avec Tkinter.
- Des champs de saisie adaptés aux paramètres techniques retenus.
- Un bouton pour lancer les calculs.
- L’affichage des résultats calculés.
- La gestion des erreurs de saisie.
- Des tests sur les formules et les cas de calcul validés.
- Une documentation succincte d’installation et d’utilisation.

### 2.2 Fonctionnalités optionnelles, à confirmer

- Export des résultats en PDF.
- Impression du rapport.
- Conservation de l’historique des calculs.
- Choix entre plusieurs configurations de dalot.
- Création d’un exécutable ou d’un paquet installable pour faciliter le lancement.

### 2.3 Hors périmètre initial

Sauf demande complémentaire, la première version ne comprendra pas :

- Une application web ou mobile.
- Un compte utilisateur ou un système d’authentification.
- Une base de données ou un serveur distant.
- Une modélisation 3D ou un logiciel de dessin technique.
- Une validation automatique de la conformité réglementaire complète.
- Le remplacement de la vérification d’un ingénieur en génie civil.

Toute extension du périmètre devra faire l’objet d’un accord préalable.

---

## 3. Utilisateurs concernés

L’application est destinée principalement à la personne qui réalise les calculs de pré-dimensionnement.

L’utilisateur est supposé connaître les paramètres techniques à renseigner et les conventions de calcul retenues. L’interface devra rester compréhensible et afficher les unités attendues pour chaque champ.

---

## 4. Besoins fonctionnels

### BF-01 — Saisie des paramètres

L’application devra permettre de saisir les données nécessaires à chaque calcul. La liste exacte des champs sera définie à partir du document technique fourni.

Pour chaque champ, il faudra préciser :
- son nom et sa signification ;
- son unité ;
- son caractère obligatoire ou facultatif ;
- ses valeurs admissibles et contrôles éventuels.

### BF-02 — Exécution des calculs

L’application devra appliquer les formules définies dans les documents techniques validés. Les calculs devront être séparés de l’interface graphique afin de faciliter leur test et leur maintenance.

Aucune formule non validée ne devra être ajoutée arbitrairement.

### BF-03 — Affichage des résultats

Après calcul, l’application devra afficher :
- les paramètres saisis ;
- les résultats calculés avec leurs unités ;
- les bornes minimales et maximales, lorsqu’elles s’appliquent ;
- les éventuelles étapes de calcul, si elles sont utiles à la vérification ;
- un message clair en cas de donnée invalide ou de calcul impossible.

### BF-04 — Réinitialisation

L’utilisateur devra pouvoir effacer les champs et résultats pour commencer un nouveau calcul.

### BF-05 — Export PDF (optionnel)

Si cette fonction est retenue, l’utilisateur pourra générer un rapport contenant :
- le titre du calcul ;
- la date du calcul ;
- les paramètres saisis et leurs unités ;
- les formules appliquées ;
- les résultats obtenus ;
- les avertissements ou limites utiles.

### BF-06 — Historique (optionnel)

Si un historique est demandé, les calculs pourront être conservés localement. Le format de stockage et les règles de conservation seront définis avant le développement de cette fonction.

---

## 5. Règle de calcul déjà communiquée

Le document manuscrit fourni présente une formule indicative de pré-dimensionnement de l’épaisseur de la dalle :

\[
\frac{L}{35} \leq e \leq \frac{L}{30}
\]

Où :
- **L** représente la portée entre les appuis ;
- **e** représente l’épaisseur estimée de la dalle ;
- les deux grandeurs doivent être exprimées dans la même unité.

### Exemple illustratif

Pour une portée \(L = 1\,m\) :

- épaisseur minimale : \(1/35\,m \approx 0,0286\,m\), soit environ **2,86 cm** ;
- épaisseur maximale : \(1/30\,m \approx 0,0333\,m\), soit environ **3,33 cm**.

L’application pourra afficher cette plage lorsque la portée est renseignée. Cet exemple sert uniquement à illustrer l’automatisation de la formule communiquée. La formule, son domaine d’application, les unités et les éventuelles règles d’arrondi devront être confirmés par la commanditaire ou un professionnel compétent.

**Important :** ce calcul de pré-dimensionnement ne constitue pas à lui seul une justification structurelle ni une validation de sécurité de la dalle ou du dalot.

---

## 6. Exigences non fonctionnelles

### ENF-01 — Simplicité

L’interface devra être claire, sobre et utilisable sans formation informatique particulière.

### ENF-02 — Fonctionnement local

L’application devra fonctionner sur l’ordinateur cible sans nécessiter de connexion Internet.

### ENF-03 — Fiabilité des calculs

Les formules devront être centralisées dans des fonctions testables. Les résultats devront être vérifiés avec des cas de référence validés.

### ENF-04 — Gestion des erreurs

L’application devra refuser les entrées non numériques, les valeurs manquantes et les valeurs hors domaine lorsqu’un domaine valide aura été défini.

### ENF-05 — Maintenabilité

Le code devra être organisé de manière à séparer :
- l’interface graphique ;
- les fonctions de calcul ;
- les validations ;
- les tests.

### ENF-06 — Compatibilité

La version cible du système d’exploitation et la méthode de distribution (script Python ou application empaquetée) devront être convenues avant la livraison.

---

## 7. Interface envisagée

La fenêtre principale pourra comporter :

1. **Titre :** « Pré-dimensionnement d’une dalle de dalot ».
2. **Zone des paramètres :** champs de saisie avec unités visibles.
3. **Bouton « Calculer » :** lance les calculs.
4. **Zone des résultats :** affiche les valeurs calculées et leurs unités.
5. **Bouton « Réinitialiser » :** efface les données et résultats.
6. **Bouton « Exporter en PDF » :** uniquement si cette option est retenue.
7. **Zone d’avertissement :** rappelle que les résultats doivent être vérifiés selon les règles de calcul applicables.

La disposition définitive sera établie à partir du nombre de paramètres et de résultats à présenter.

---

## 8. Technologies envisagées

- **Langage :** Python 3.
- **Interface graphique :** Tkinter et `ttk`.
- **Calculs :** fonctions Python standard.
- **Tests :** `unittest` ou `pytest`.
- **Export PDF (optionnel) :** ReportLab.
- **Distribution (optionnelle) :** PyInstaller ou une solution adaptée au système cible.

Une base de données n’est pas nécessaire pour le périmètre initial.

---

## 9. Livrables attendus

1. Le code source Python.
2. L’application exécutable ou le script de lancement, selon la solution retenue.
3. Un fichier `README.md` expliquant l’installation et l’utilisation.
4. Les tests des formules implémentées.
5. Un exemple de calcul permettant de vérifier les résultats.
6. Le rapport PDF, si l’export est inclus.
7. Une courte séance de prise en main ou un guide d’utilisation, selon accord.

---

## 10. Critères de validation et de recette

Le projet sera considéré comme conforme lorsque les points applicables suivants seront vérifiés :

- [ ] L’application démarre sur le système cible.
- [ ] Les champs correspondent aux paramètres validés.
- [ ] Les unités sont indiquées clairement.
- [ ] Les calculs correspondent aux formules approuvées.
- [ ] Les résultats concordent avec des exemples de référence calculés ou validés indépendamment.
- [ ] Les saisies invalides produisent un message compréhensible.
- [ ] La réinitialisation fonctionne.
- [ ] L’export PDF fonctionne, s’il est inclus.
- [ ] La documentation permet de lancer et d’utiliser l’application.
- [ ] Les limites du pré-dimensionnement et la nécessité d’une validation technique sont clairement indiquées.

La recette technique devra être effectuée sur des cas de test fournis ou validés par la commanditaire.

---

## 11. Planning prévisionnel

Le délai annoncé est d’environ deux semaines. Le planning ci-dessous est indicatif et dépend de la disponibilité des formules et des données techniques.

| Étape | Activités | Durée indicative |
|---|---|---:|
| 1 | Réception et clarification des documents techniques | 1 à 2 jours |
| 2 | Définition des entrées, sorties et formules | 1 à 2 jours |
| 3 | Développement de l’interface et des calculs | 2 à 4 jours |
| 4 | Tests, corrections et validation des résultats | 2 à 3 jours |
| 5 | Documentation et livraison | 1 jour |

Le planning sera confirmé après analyse des documents complets. Les délais de validation technique par la commanditaire ne sont pas inclus s’ils entraînent une attente supplémentaire.

---

## 12. Éléments à confirmer avant le développement

Les points suivants restent ouverts et devront être clarifiés :

- [ ] Le document complet contenant toutes les formules.
- [ ] Les paramètres à saisir et leurs unités.
- [ ] Les types de calculs à automatiser.
- [ ] Les normes ou méthodes de calcul applicables.
- [ ] Les règles d’arrondi et de présentation des résultats.
- [ ] Le système d’exploitation cible.
- [ ] Le besoin ou non d’un export PDF.
- [ ] Le besoin ou non d’un historique.
- [ ] La personne chargée de valider les formules et les résultats.
- [ ] Le format final de livraison.

---

## 13. Conclusion

La solution proposée est une application de bureau légère développée en Python avec Tkinter. Elle vise à automatiser les calculs de pré-dimensionnement d’une dalle de dalot à partir des formules et paramètres fournis par la commanditaire.

La priorité avant le développement est de recevoir et de valider l’ensemble des données techniques. Le programme devra reproduire fidèlement les méthodes approuvées, contrôler les saisies et présenter les résultats clairement, sans se substituer à une vérification structurelle réalisée selon les normes applicables.

**Le présent cahier des charges constitue une base initiale. Il devra être complété et validé par la commanditaire avant le démarrage définitif du développement.**
