# 📡 TP01 — Analyse des pertes réseau

> **Programmation Python — Analyse, validation et gestion des relevés réseau**

## 📌 Présentation du projet

Ce TP consiste à développer un programme Python permettant d'analyser les pertes de paquets dans un réseau à partir d'une liste de relevés.

Chaque relevé contient quatre informations :
- **Identifiant** : code permettant d'identifier le relevé.
- **Zone** : code de la zone concernée.
- **Paquets envoyés** : nombre total de paquets envoyés.
- **Paquets perdus** : nombre de paquets qui n'ont pas été reçus.

L'objectif est de vérifier les données, calculer les taux de perte, analyser les différentes zones et proposer un petit menu interactif pour utiliser le programme.

---

## 🎯 Objectifs du TP

À travers ce travail, nous avons appliqué plusieurs notions de Python :

- Les fonctions et les paramètres.
- Les conditions (`if`, `elif`, `else`).
- Les boucles (`for`, `while`).
- Les listes et les tuples.
- Les dictionnaires et les ensembles (`set`).
- La validation des données.
- Les tests avec `assert`.
- L'organisation du programme en plusieurs fichiers.

---

## ⚙️ Travail réalisé

### 1. Calcul et classification du taux de perte

Nous avons créé deux fonctions :

- `calculer_taux(envoyes, perdus)` : calcule le taux de perte en pourcentage.

- `classer_taux(taux)` : classe le résultat selon trois états :

| Taux de perte | État |
|:--|:--|
| Inférieur à 5 % | 🟢 Stable |
| De 5 % à moins de 15 % | 🟠 Dégradé |
| Supérieur ou égal à 15 % | 🔴 Critique |

### 2. Validation et filtrage des relevés

Avant de réaliser les analyses, chaque relevé est vérifié à l'aide de la fonction `motif_rejet()`.

Les principales vérifications sont :

- L'identifiant ne doit pas être vide.
- La zone doit exister.
- Le nombre de paquets envoyés doit être positif.
- Le nombre de paquets perdus doit être compris entre 0 et le nombre de paquets envoyés.
- Un identifiant déjà accepté ne peut pas être utilisé une deuxième fois.

La fonction `filtrer_releves()` sépare ensuite les relevés en deux listes :
- `valides` : les relevés acceptés.
- `rejets` : les relevés refusés avec leur motif de rejet.

### 3. Analyse globale du réseau

La fonction `analyser()` permet de calculer :

- Le nombre de relevés valides.
- Le nombre total de paquets envoyés.
- Le nombre total de paquets perdus.
- Le taux global de perte.
- Le nombre de relevés dans chaque état : stable, dégradé et critique.

Une liste vide est également prise en compte afin d'éviter les erreurs lors du calcul du taux global.

### 4. Analyse par zone

La fonction `analyser_zones()` regroupe les relevés valides selon leur zone, puis calcule un bilan pour chacune d'elles.

Ensuite, la fonction `zone_prioritaire()` identifie la zone qui présente le taux de perte le plus élevé.

En cas d'égalité, le code de zone le plus petit dans l'ordre alphabétique est choisi.

### 5. Menu interactif

Nous avons ajouté un menu principal qui permet à l'utilisateur de choisir entre quatre opérations :

| Choix | Fonctionnalité |
|:--:|:--|
| 1 | Afficher le bilan global du réseau et la zone prioritaire. |
| 2 | Afficher le bilan d'une zone précise. |
| 3 | Ajouter un nouveau relevé après vérification. |
| 4 | Quitter le programme. |

Le menu utilise une boucle `while` pour permettre plusieurs opérations sans relancer le programme.

---

## 📊 Résultats obtenus

Après le filtrage des données de test, le programme obtient :

| Indicateur | Résultat |
|:--|--:|
| Relevés acceptés | 6 |
| Relevés rejetés | 5 |
| Paquets envoyés | 230 |
| Paquets perdus | 15 |
| Taux global de perte | 6,52 % |

**Répartition des relevés :**

| État | Nombre |
|:--|--:|
| Stable | 2 |
| Dégradé | 2 |
| Critique | 2 |

**Zone prioritaire :** CAS (Casablanca), avec un taux de perte de 18 %.

---

## 📁 Organisation des fichiers

Le projet est organisé en deux fichiers Python :

```text
TP01/
│
├── tp_reseau.py   # Données, fonctions d'analyse et tests
│
├── menu.py        # Menu principal et interaction avec l'utilisateur
│
└── README.md      # Présentation et documentation du TP
```

- `tp_reseau.py` contient les données de test, les fonctions de calcul, de validation et d'analyse, ainsi que la fonction d'affichage du bilan.
- `menu.py` importe les fonctions du premier fichier et permet à l'utilisateur d'interagir avec le programme.

---

## ▶️ Exécution du programme

**Prérequis :**
- Python 3 installé sur la machine.
- Les deux fichiers Python placés dans le même dossier.

**Lancer le programme :**

Ouvrir un terminal dans le dossier du projet et exécuter :

```bash
python menu.py
```

Le menu principal s'affiche et l'utilisateur peut choisir l'opération souhaitée.

**Exécuter les tests :**

```bash
python tp_reseau.py
```

Les tests utilisent des assertions (`assert`) pour vérifier les résultats des fonctions et certains cas particuliers.

---

## 🧪 Tests effectués

Plusieurs tests ont été réalisés pour vérifier le bon fonctionnement du programme :

- Les limites de classification des taux (4,99 %, 5 %, 14,99 % et 15 %).
- La détection des relevés invalides et des identifiants dupliqués.
- Le calcul du bilan global.
- Le traitement d'une liste vide.
- Le calcul des bilans par zone.
- La détermination de la zone prioritaire.
- Le cas d'égalité entre deux taux de perte.

---

## 🏁 Conclusion

Ce TP nous a permis de mettre en pratique les principales structures de données et les instructions de base du langage Python à travers un cas concret d'analyse des pertes réseau.

Le programme réalisé permet de passer de simples relevés à des informations organisées et exploitables, tout en assurant une première vérification de la validité des données.