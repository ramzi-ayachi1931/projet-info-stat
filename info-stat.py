import sqlite3  # pour gérer la base de données SQLite
import csv       # pour lire et écrire des fichiers CSV
#Connexion SQLite  
conn = sqlite3.connect("pollution_occitanie.db")

# Création du curseur pour exécuter les requêtes SQL
cursor = conn.cursor()

# Activation des clés étrangères
cursor.execute("PRAGMA foreign_keys = ON;") 

# Fonction export CSV : pour transformer une table sql a un fichier csv 
# pour eviter la repetition de l ecriture du code 
def export_table_to_csv(table_name, csv_name):
    cursor.execute(f"SELECT * FROM {table_name};")
    rows = cursor.fetchall()

    cursor.execute(f"PRAGMA table_info({table_name});")
    #PRAGMA table_info elle sert a :  Elle retourne des informations sur chaque colonne de la table 
    cols = [c[1] for c in cursor.fetchall()]

    with open(csv_name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(rows) 


#          -------------------------------------------
# 1 Création des tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS socio (
    code_insee_com TEXT PRIMARY KEY,
    nom_com TEXT,
    niveau_vie_median_2021 REAL,
    nb_logements_2022 INTEGER,
    Pourcentage_appartements_2022 REAL,
    pourcentage_locataires_dans_residence_principale_2022 REAL,
    evolution_annuelle_moy_de_la_population_entre_2017_et_2023_en_pourcentage REAL,
    population_municipale_2023 INTEGER,
    Taux_activite_tranche_15_64_en_2022 REAL
);
""")



cursor.execute("""
CREATE TABLE IF NOT EXISTS geo_climat (
    code_insee_com TEXT PRIMARY KEY,
    nom_com TEXT,
    reg_code TEXT,
    reg_nom TEXT,
    dep_code TEXT,
    dep_nom TEXT,
    population INTEGER,
    superficie_km2 REAL,
    densite REAL,
    latitude REAL,
    longitude REAL,
    densite_cat TEXT,
    alti_med REAL,
    RR_med REAL,
    NBJRR1_med REAL,
    NBJRR5_med REAL,
    NBJRR10_med REAL,
    Tmin_med REAL,
    Tmax_med REAL,
    Tens_vap_med REAL,
    Force_vent_med REAL,
    Insolation_med REAL,
    Rayonnement_med REAL,
    FOREIGN KEY (code_insee_com)
        REFERENCES socio(code_insee_com)
        ON DELETE CASCADE
);
""")



#on a ajouter l atribue idpollution car on a pas un attribue qui se repete pas
#  unique donc pn peut pas le faire on primary key 
cursor.execute("""
CREATE TABLE IF NOT EXISTS pollution (
    id_pollution INTEGER PRIMARY KEY AUTOINCREMENT, 
    nom_dept TEXT,
    nom_com TEXT,
    code_insee_com TEXT,
    nom_station TEXT,
    code_station TEXT,
    typologie TEXT,
    influence TEXT,
    nom_poll TEXT,
    valeur_poll REAL,
    jour INTEGER,
    mois INTEGER,
    annee INTEGER,
    FOREIGN KEY (code_insee_com)
        REFERENCES socio(code_insee_com)
        ON DELETE CASCADE
);
""")

conn.commit()

 #       -------------------------------------------

#2 Vider les tables pour  évite les  doublons(ordre important )
cursor.execute("DELETE FROM pollution;")
cursor.execute("DELETE FROM geo_climat;")
cursor.execute("DELETE FROM socio;")
conn.commit()

#         -------------------------------------------
# 3 Import CSV-> BDD
with open("donnees_socio_economiques.csv", newline="", encoding="utf-8") as f:
    r  = csv.reader(f, delimiter=",")
    # pour lire le fichier csv(csv.reader)
    #par la methode .redae mieux que .DictReader
    next(r) # pour sauter la premier ligne (on a pas besoin des noms des attrs)
    for row in r:
        cursor.execute("INSERT INTO socio VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", row)
conn.commit()

 # ou on peut faire cette methode  
#with open("donnees_socio_economiques.csv", mode='r') as f:
   # r = csv.DictReader(f)
     #for row in r:
 # cursor.execute("""
# INSERT INTO socio VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
#""", (
# row['code_insee_com'],
#row['nom_com'],
#row['niveau_vie_median_2021'],
 #row['nb_logements_2022'],
#row['Pourcentage_appartements_2022'],
#row['pourcentage_locataires_dans_residence_principale_2022'],
#row['evolution_annuelle_moy_de_la_population_entre_2017_et_2023_en_pourcentage'],
#row['population_municipale_2023'],
#row['Taux_activite_tranche_15_64_en_2022']         ))
#conn.commit()

#  geo_climat
with open("donnees_geo_climatiques.csv", newline="", encoding="utf-8") as f:
    # Python gère les retours à la ligne,Le module csv gère aussi les retours à la ligne,
    #Tu dis à Python : "Ne touche pas aux retours à la ligne. Laisse le module csv gérer ça. avec  newline=""
    r = csv.reader(f, delimiter=",")
    next(r)
    for row in r:
        cursor.execute("""
        INSERT INTO geo_climat VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, row)
conn.commit()

#  pollution (SANS id_pollution)
with open("mesures_occitanie_journaliere_pollution.csv", newline="", encoding="utf-8") as f:
    r = csv.reader(f, delimiter=",")
    next(r)
    for row in r:
        cursor.execute("""
        INSERT INTO pollution (
            nom_dept, nom_com, code_insee_com, nom_station, code_station,
            typologie, influence, nom_poll, valeur_poll, jour, mois, annee
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, row)
conn.commit()

#             -------------------------------------------
# 4 Vérifications
# En SQLite, il existe une table spéciale appelée : sqlite_master 
#c’est une table automatique qui contient la structure de la base : les tables,les index,les vues
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables dans la BDD :", cursor.fetchall())
# ici ca vat nous afficher le nom des tables cree
# donc on est bon 

for table in ["socio", "geo_climat", "pollution"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table};")
    print(f"Nombre de lignes {table} :", cursor.fetchone()[0])

#           ------------------------------------

# 5 EXTRACTION TABLES
# Moyenne de pollution par commune |polluant |année
cursor.execute("DROP TABLE IF EXISTS pollution_moy_commune_annee;")
cursor.execute("""
CREATE TABLE pollution_moy_commune_annee AS
SELECT code_insee_com, nom_poll, annee,
       AVG(valeur_poll) AS moy_valeur_poll
FROM pollution
GROUP BY code_insee_com, nom_poll, annee;
""")

# Table principale d'analyse
#ona utiliser (case whene et else ) c est une nouvelle notion apprit
# exemple :
#création d'une variable catégorielle densite_cat en fonction de la densité
#classification de la densité en catégories (faible, moyenne, forte) dans la colonne densite_cat
cursor.execute("DROP TABLE IF EXISTS table_analyse;")
cursor.execute("""
CREATE TABLE table_analyse AS
SELECT 
    s.code_insee_com, 
    s.nom_com,
    g.dep_nom, 
    g.densite, 
    g.population, 
    g.alti_med,
    s.niveau_vie_median_2021,
    pm.nom_poll, 
    pm.annee, 
    pm.moy_valeur_poll,

    CASE 
        WHEN g.densite < 50 THEN 'faible'
        WHEN g.densite < 200 THEN 'moyenne'
        ELSE 'forte'
    END AS densite_cat,

    CASE 
        WHEN s.niveau_vie_median_2021 < 18000 THEN 'faible'
        WHEN s.niveau_vie_median_2021 < 25000 THEN 'moyen'
        ELSE 'élevé'
    END AS niveau_vie_cat

FROM socio s
LEFT JOIN geo_climat g
    ON g.code_insee_com = s.code_insee_com
LEFT JOIN pollution_moy_commune_annee pm
    ON pm.code_insee_com = s.code_insee_com;
""")


cursor.execute("DROP TABLE IF EXISTS pollution_moy_dep_annee;")
cursor.execute("""
CREATE TABLE pollution_moy_dep_annee AS
SELECT g.dep_nom, pm.nom_poll, pm.annee,
       AVG(pm.moy_valeur_poll) AS moy_dep_poll
FROM pollution_moy_commune_annee pm
LEFT JOIN geo_climat g
    ON g.code_insee_com = pm.code_insee_com
GROUP BY g.dep_nom, pm.nom_poll, pm.annee;
""")

conn.commit()

#         ----------------------------------------------
# 6) Export CSV pour R

# on utilise la fonct cree tout au debut pour
# tranformer les tabs en csv pour ensuite analyser avec r 
export_table_to_csv("table_analyse", "table_analyse.csv")
export_table_to_csv("pollution_moy_dep_annee", "pollution_moy_dep_annee.csv")
export_table_to_csv("pollution_moy_commune_annee", "pollution_moy_commune_annee.csv")

print(" Exports terminés (CSV prêts pour R).")

#        ----------------------------------------------
#7 Fermeture connexion
conn.close()