#  Projet Info-Stat 



---

##  Objectif

Ce projet a pour objectif d’analyser les facteurs influençant la pollution atmosphérique en Occitanie.

Nous étudions notamment l’impact de :

 la densité de population
 le niveau de vie
 les caractéristiques géographiques
 le type de polluant

---

##  Structure du projet

```
projet/
├── rapport.Rmd
├── rapport.html
├── creation_bdd.py
├── pollution_occitanie.db
├── table_analyse.csv
├── pollution_moy_dep_annee.csv
├── pollution_moy_commune_annee.csv
├── diag_dactf.svg
```

---

##  Technologies utilisées

 Python (SQLite, CSV)
 SQLite (base de données)
 R (analyses statistiques)
 R Markdown (rapport)

---

##  Base de données

La base de données est construite à partir de trois sources :

 données socio-économiques
 données géographiques et climatiques
 données de pollution

Tables principales :

 socio
 geo_climat
 pollution

Tables analytiques :

 pollution_moy_commune_annee
 pollution_moy_dep_annee
 table_analyse

---

##  Analyses réalisées

 distribution de la pollution
 comparaison selon le polluant
 effet de la densité
 effet du niveau de vie
 corrélation
 régression linéaire
 régression multiple

---

##  Utilisation

### 1. Créer la base de données

```bash
python creation_bdd.py
```

### 2. Lancer le rapport

Ouvrir `rapport.Rmd` dans RStudio puis cliquer sur **Knit**.

---

##  Résultats principaux

 la densité influence positivement la pollution (effet modéré)
 le niveau de vie n’est pas significatif
 la pollution varie selon le polluant
 le modèle explique une faible partie de la pollution

 La pollution est un phénomène multifactoriel.

---

##  Limites

 variables manquantes (trafic, industrie)
 forte dispersion des données
 pouvoir explicatif limité

---


